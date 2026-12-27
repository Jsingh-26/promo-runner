"""One free test each of Viggle (movement from text) and Hydrilla (3D prop from text). Keys come from repository secrets.
Uses free credits only: Viggle 10 of 100 (once), Hydrilla 45 of 100 (a month). No retries: a failed job is reported, never sent again."""
import json, os, subprocess, sys, time, urllib.error, urllib.request, pathlib
OUT = pathlib.Path("out"); OUT.mkdir(exist_ok=True)
def note(*a):                                                   # details go into the locked result, never into the public log
    with open(OUT / "log.txt", "a") as f: print(time.strftime("%H:%M:%S"), *a, file=f)
MOVE = "a woman walks slowly forward with an upright, graceful back, balancing a tall clay water jar on top of her head, one hand raised to steady the jar, the other arm swinging gently, calm even steps"
PROP = ("A standing donkey for a realistic ancient street scene, grey-brown short coat, pale muzzle and belly, short dark mane, "
        "two plain woven reed baskets hanging on its sides from a simple cloth pad and rope. Natural proportions, four straight legs, "
        "head level, lifelike, no cartoon style, no saddle, no metal, no writing.")
class NoRedirect(urllib.request.HTTPRedirectHandler):            # the key never follows a redirect
    def redirect_request(self, *a): return None
api = urllib.request.build_opener(NoRedirect())
def call(url, key, body=None):
    r = urllib.request.Request(url, data=json.dumps(body).encode() if body is not None else None,
        headers={"Authorization": "Bearer " + key, "Content-Type": "application/json", "Accept": "application/json"})
    with api.open(r, timeout=60) as f: return json.load(f)
def save(url, name):                                            # file hosts get no key
    if not url or not url.startswith("https://"): raise RuntimeError("no usable download for " + name)
    with urllib.request.urlopen(url, timeout=180) as s: (OUT / name).write_bytes(s.read())
    note("saved", name, (OUT / name).stat().st_size, "bytes")
def wait(url, key, done, bad, minutes):
    end = time.time() + minutes * 60; misses = 0
    while time.time() < end:
        time.sleep(10)
        try: d = call(url, key); misses = 0
        except urllib.error.HTTPError as e:
            if e.code != 429 and e.code < 500: raise
            misses += 1
            if misses > 6: raise
            continue
        s = str(d.get("status"))
        if s in done: return d
        if s in bad: raise RuntimeError("job " + s + ": " + json.dumps(d.get("error") or (d.get("glb") or {}).get("error")))
    raise RuntimeError("still running after the time limit; look it up by its id, don't send it again")
def balance(key):
    try: note("viggle credits:", call("https://apis.viggle.ai/v1/credits", key).get("balance"))
    except Exception as e: note("viggle credits: not readable", repr(e))
def viggle(key):
    balance(key)
    b = "https://apis.viggle.ai/v1/motions"
    m = call(b, key, {"text": MOVE, "duration_seconds": 6})["id"]; note("viggle job", m)
    wait(f"{b}/{m}", key, {"ready"}, {"failed"}, 15)
    save(call(f"{b}/{m}/export?download_type=fbx", key).get("mixamo_url"), "jar-on-head-mixamo.fbx")
    balance(key)
def curl(url, key, body=None):                                  # curl, as in Hydrilla's own API page; the key goes in by stdin, never on the command line
    cfg = f'header = "Authorization: Bearer {key}"\nheader = "Content-Type: application/json"\n'
    a = ["curl", "-sS", "--max-time", "60", "-w", "\n%{http_code}", "-K", "-", url] + (["-X", "POST", "-d", json.dumps(body)] if body is not None else [])
    out, _, code = subprocess.run(a, input=cfg, capture_output=True, text=True, check=True).stdout.rpartition("\n")
    if code[:1] != "2": raise RuntimeError(f"HTTP {code} {out[:400]}")
    return json.loads(out)
def hydrilla(key):
    b = "https://backend.hydrilla.ai/v1/3d"
    d = curl(b + "/text-to-3d", key, {"prompt": PROP}); t = d["id"]; note("hydrilla job", t, "credits used:", d.get("credits_used"))
    end = time.time() + 25 * 60; r = {}
    while time.time() < end:
        time.sleep(10)
        try: r = curl(f"{b}/tasks/{t}", key)
        except Exception as e: note("look-up", repr(e)[:200]); continue
        if r.get("status") in ("SUCCEEDED", "FAILED", "CANCELLED"): break
    if r.get("status") != "SUCCEEDED": raise RuntimeError("job " + str(r.get("status")) + " " + json.dumps(r)[:400])
    r = r["result"]; note("result", json.dumps({k: v for k, v in r.items() if "url" not in k})[:600])
    for u, f in ((r.get("mesh_url"), "donkey.glb"), (r.get("preview_image_url"), "donkey-preview.png")):   # file hosts get no key
        if u and u.startswith("https://"): note(f, subprocess.run(["curl", "-sSfL", "--max-time", "180", "-o", str(OUT / f), u], capture_output=True, text=True).stderr or "saved")
    if not (OUT / "donkey.glb").exists(): raise RuntimeError("made, but not downloaded; look it up by its id")
want = pathlib.Path(__file__).with_name("go.txt").read_text().split(); ok = True
for name, fn, sec in (("viggle", viggle, "VIGGLE_API_KEY"), ("hydrilla", hydrilla, "HYDRILLA_API_KEY")):
    key = os.environ.get(sec, "").strip()
    if "check" in want: print(sec, "is there" if key else "is MISSING"); note(sec, "there" if key else "missing"); continue
    if name not in want: continue
    if not key: print(f"{name}: secret {sec} is missing, nothing sent"); note(name, "key missing"); ok = False; continue
    try: fn(key); print(name, "done")
    except urllib.error.HTTPError as e: print(f"{name}: refused, HTTP {e.code}"); note(name, e.code, e.read()[:500]); ok = False
    except Exception as e: print(f"{name}: failed, details are in the locked result"); note(name, repr(e)); ok = False
sys.exit(0 if ok else 1)
