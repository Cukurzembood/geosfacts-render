#!/usr/bin/env python3
"""Download completed long-009 chunk artifacts incrementally (artifacts expire
after 1 day!). Tracks state in dl-state.json so re-runs only fetch missing.
Usage: python3 dl_frames009.py <run_id> [<run_id> ...]
  Each run id is downloaded into dl-frames/run-<id>/chunk-<N>/.
  Split re-runs use their own run id, so no collision with the main run.
"""
import json, os, re, subprocess, sys, zipfile
from datetime import datetime, timezone, timedelta

REPO = "Cukurzembood/geosfacts-render"
DIR = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(DIR, "dl-frames")
STATE = os.path.join(DIR, "dl-state.json")
WIB = timezone(timedelta(hours=7))

def gh_json(*args):
    r = subprocess.run(["gh", "api", *args], capture_output=True, text=True, timeout=600)
    if r.returncode != 0:
        raise RuntimeError(f"gh api failed: {r.stderr[:300]}")
    return json.loads(r.stdout)

def gh_bytes(url, dest):
    r = subprocess.run(["gh", "api", url], capture_output=True, timeout=900)
    if r.returncode != 0:
        raise RuntimeError(f"download failed {url}: {r.stderr[:300]}")
    with open(dest, "wb") as f:
        f.write(r.stdout)
    return len(r.stdout)

def load_state():
    if os.path.exists(STATE):
        return json.load(open(STATE))
    return {}

def save_state(s):
    json.dump(s, open(STATE, "w"), indent=1)

def artifacts_for_run(rid):
    out = []
    page = 1
    while True:
        d = gh_json(f"repos/{REPO}/actions/runs/{rid}/artifacts?per_page=100&page={page}")
        items = d.get("artifacts", [])
        out.extend(items)
        if len(items) < 100:
            break
        page += 1
    return out

def main():
    run_ids = [int(x) for x in sys.argv[1:]]
    if not run_ids:
        print("usage: dl_frames009.py <run_id> [<run_id> ...]")
        sys.exit(2)
    state = load_state()
    os.makedirs(OUT, exist_ok=True)
    now = datetime.now(WIB).strftime("%H:%M:%S")
    for rid in run_ids:
        tag = f"run-{rid}"
        try:
            arts = artifacts_for_run(rid)
        except Exception as e:
            print(f"[{now}] run {rid}: artifact list ERROR {e}", flush=True)
            continue
        print(f"[{now}] run {rid}: {len(arts)} artifacts", flush=True)
        for a in arts:
            name = a["name"]
            m = re.match(r"frames-long009-chunk-(\d+)$", name)
            if not m:
                continue
            chunk = int(m.group(1))
            key = f"{rid}:{a['id']}"
            dest_dir = os.path.join(OUT, tag, f"chunk-{chunk}")
            if state.get(key) == "ok" and os.path.isdir(dest_dir):
                continue
            zip_path = os.path.join(OUT, f".tmp-{rid}-{a['id']}.zip")
            try:
                n = gh_bytes(f"repos/{REPO}/actions/artifacts/{a['id']}/zip", zip_path)
                with zipfile.ZipFile(zip_path) as z:
                    z.extractall(dest_dir)
                os.remove(zip_path)
                cnt = 0
                for root, _, files in os.walk(dest_dir):
                    cnt += sum(1 for f in files if re.match(r"frame_\d+\.jpg$", f))
                state[key] = "ok"
                save_state(state)
                print(f"  chunk {chunk}: {cnt} frames ({n/1e6:.1f} MB zip) expires {a.get('expires_at')}", flush=True)
            except Exception as e:
                print(f"  chunk {chunk}: ERROR {e}", flush=True)
                if os.path.exists(zip_path):
                    os.remove(zip_path)
    print("DONE", flush=True)

if __name__ == "__main__":
    main()
