#!/usr/bin/env bash
# Send one task to the promo runner and wait for its result. Uses only `gh api` (REST).
# Usage:
#   scripts/dispatch.sh send <label> <task.md> [model=sonnet] [budget=3] [target_repo] [target_ref]
#   scripts/dispatch.sh wait <label> [max_minutes=9]     # re-run if it is still going
#   scripts/dispatch.sh result <label>                   # print RESULT.md + summary
#   scripts/dispatch.sh patch <label> <clone_dir>        # git apply the run's changes.patch in a clone
#   scripts/dispatch.sh status                           # credit left
set -euo pipefail
REPO="${PROMO_REPO:-Jsingh-26/promo-runner}"
BRANCH="${PROMO_BRANCH:-main}"
cmd="${1:-}"; shift || true

raw() { gh api -H "Accept: application/vnd.github.raw" "repos/$REPO/contents/$1?ref=$BRANCH"; }

case "$cmd" in
  send)
    label="$1"; file="$2"; model="${3:-sonnet}"; budget="${4:-3}"; trepo="${5:-}"; tref="${6:-}"
    [[ "$label" =~ ^[A-Za-z0-9._-]{1,80}$ ]] || { echo "Bad label"; exit 1; }
    path="tasks/$label.md"
    # The task file goes in by git push (the REST contents write is refused through the session proxy).
    tmp=$(mktemp -d)
    git clone -q --depth 1 --branch "$BRANCH" "https://github.com/$REPO" "$tmp/r"
    cp "$file" "$tmp/r/$path"
    git -C "$tmp/r" add "$path"
    git -C "$tmp/r" -c user.name=promo-dispatch -c user.email=promo-dispatch@users.noreply.github.com commit -qm "task $label"
    git -C "$tmp/r" push -q origin "HEAD:$BRANCH"
    gh api -X POST "repos/$REPO/actions/workflows/promo-run.yml/dispatches" \
      -f ref="$BRANCH" -f "inputs[label]=$label" -f "inputs[task_file]=$path" \
      -f "inputs[model]=$model" -f "inputs[budget_usd]=$budget" \
      -f "inputs[target_repo]=$trepo" -f "inputs[target_ref]=$tref"
    echo "Sent $label ($model, cap \$$budget). Next: scripts/dispatch.sh wait $label"
    ;;
  wait)
    label="$1"; max="${2:-9}"; end=$(( $(date +%s) + max*60 ))
    while :; do
      run=$(gh api "repos/$REPO/actions/workflows/promo-run.yml/runs?per_page=30" \
        --jq ".workflow_runs[] | select(.name==\"$label\") | [.id,.status,(.conclusion//\"\"),.html_url] | @tsv" | head -1)
      if [ -n "$run" ]; then
        IFS=$'\t' read -r id st concl url <<<"$run"
        if [ "$st" = "completed" ]; then echo "Done: $concl  $url"; exec bash "$0" result "$label"; fi
        echo "$(date -u +%H:%M:%S) $st  $url"
      else
        echo "$(date -u +%H:%M:%S) not started yet"
      fi
      [ "$(date +%s)" -ge "$end" ] && { echo "Still running; call wait again."; exit 2; }
      sleep 30
    done
    ;;
  result)
    label="$1"
    raw "runs/$label/RESULT.md" || echo "(no RESULT.md yet)"
    echo; raw "runs/$label/summary.json" || true
    echo; raw "runs/$label/credit-after.txt" || true
    if gh api "repos/$REPO/contents/runs/$label/changes.patch?ref=$BRANCH" --jq .size >/dev/null 2>&1; then
      echo "Patch: runs/$label/changes.patch (apply with: scripts/dispatch.sh patch $label <clone_dir>)"
    fi
    ;;
  patch)
    label="$1"; dir="$2"
    raw "runs/$label/changes.patch" > "/tmp/$label.patch"
    git -C "$dir" apply --index --whitespace=nowarn "/tmp/$label.patch"
    git -C "$dir" status --short | head -50
    ;;
  status)
    raw ledger.csv | tail -n +2 | awk -F, -v g="$(raw credit.json | jq -r .grant_usd)" -v t0="$(raw credit.json | jq -r .as_of)" \
      '$1>=t0 {s+=$4; n++} END {printf "Promo credit: $%.2f at start, spent $%.2f in %d runs, left about $%.2f\n", g, s, n, g-s}'
    ;;
  *) sed -n 2,9p "$0"; exit 1 ;;
esac
