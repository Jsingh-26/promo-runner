# promo-runner (public)

Runs Claude Code tasks headless on GitHub Actions, billed to the owner's Console **promotional API credit**
instead of his Claude plan's weekly allowance.

**This repo is PUBLIC** (private-repo Actions minutes are blocked on the account). Every task, log and result here
can be read by anyone. Send only public channel work (Glow Films, other channel video work). Never send work-account
material, personal details, other people's data or anything private: those go to `claude-sdk` on the laptop.

- Key: repo secret `ANTHROPIC_API_KEY_PROMO`, added by him on the repo's Actions secrets page. Never printed, never copied anywhere else.
- Work account credit is never used here.

## Send a task (from any Claude session with `gh`)
```
scripts/dispatch.sh send <label> <task.md> [sonnet|opus|haiku] [budget_usd] [public owner/repo] [branch]
scripts/dispatch.sh wait <label>      # polls up to 9 min; call again if still running
scripts/dispatch.sh result <label>    # RESULT.md, cost, credit left
scripts/dispatch.sh patch <label> <clone_dir>   # apply the run's file changes in a clone, review, commit, push yourself
scripts/dispatch.sh status            # credit left
```
Model rule (his): Fable only for planning, and planning stays in the chat; `sonnet` for mechanical steps (default),
`opus` for the rest. Default cap $3 a run.

Extra inputs of the workflow (gh api dispatch only, not in dispatch.sh): `effort` (low to max, passed as `--effort`),
`cli_version` (pin it when runs are compared), `blender` (installs bpy 5.3.1). Model can also be the full id `claude-opus-5-6`.

## What comes back
`runs/<label>/`: `RESULT.md` (Claude's summary), `summary.json` (cost, turns, error), `task.md`, `changes.patch`
(file changes when a target repo was given, or new files otherwise), `credit-after.txt`. Nothing is ever pushed to
the target repo by the run; the dispatching session reviews the patch and pushes it.

## What it can't do
No claude.ai connectors (Gmail, Drive, YouTube via Composio, vidIQ), no browser, no artifacts, no renders, no
uploads, no private target repos (only public ones are cloned; pass private files in the task). Those stay in the
chat or its threads, on the plan.

## Credit tracking
`credit.json` holds the figure from his Console page; `ledger.csv` adds each run's `total_cost_usd` (an estimate).
When the Console shows a different figure: `node scripts/ledger.js set-left <USD>` and commit.
Runs refuse to start under $0.50 left and are capped at what is left.
