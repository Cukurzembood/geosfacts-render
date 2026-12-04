#!/usr/bin/env python3
"""long-009 render monitor: job counts + artifact inventory for given runs.
Usage: python3 monitor_long009.py <run_id> [<run_id> ...]
Writes human summary to stdout and appends to monitor.log in this dir.
"""
import json, subprocess, sys, os
from datetime import datetime, timezone, timedelta

REPO = "Cukurzembood/geosfacts-render"
WIB = timezone(timedelta(hours=7))
DIR = os.path.dirname(os.path.abspath(__file__))

def gh(*args):
    r = subprocess.run(["gh", "api", *args], capture_output=True, text=True, timeout=300)
    if r.returncode != 0:
        raise RuntimeError(f"gh api {' '.join(args)} failed: {r.stderr[:300]}")
    return json.loads(r.stdout)

def paged(path):
    out = []
    page = 1
    while True:
        d = gh(f"{path}?per_page=100&page={page}")
        items = d.get("jobs") or d.get("artifacts") or []
        out.extend(items)
        if len(items) < 100:
            break
        page += 1
    return out

def run_status(run_id):
    d = gh(f"repos/{REPO}/actions/runs/{run_id}")
    return d.get("status"), d.get("conclusion"), d.get("updated_at")

def main():
    run_ids = [int(x) for x in sys.argv[1:]]
    if not run_ids:
        print("usage: monitor_long009.py <run_id> [<run_id> ...]")
        sys.exit(2)
    now = datetime.now(WIB)
    lines = [f"== {now.strftime('%Y-%m-%d %H:%M:%S')} WIB =="]
    total_ok = 0
    for rid in run_ids:
        try:
            status, concl, upd = run_status(rid)
        except Exception as e:
            lines.append(f"[run {rid}]: ERROR {e}")
            continue
        jobs = paged(f"repos/{REPO}/actions/runs/{rid}/jobs")
        counts = {}
        failed = []
        oldest_running = None
        for j in jobs:
            key = j.get("conclusion") or j.get("status") or "?"
            counts[key] = counts.get(key, 0) + 1
            if key in ("failure", "cancelled", "timed_out"):
                failed.append(f"{j.get('name')} ({key})")
            if j.get("status") == "in_progress" and j.get("started_at"):
                if oldest_running is None or j["started_at"] < oldest_running[0]:
                    oldest_running = (j["started_at"], j.get("name"))
        chunk_jobs = [j for j in jobs if j.get("name", "").startswith("render-chunk")]
        chunk_ok = sum(1 for j in chunk_jobs if j.get("conclusion") == "success")
        chunk_fail = [j.get("name") for j in chunk_jobs if j.get("conclusion") in ("failure", "cancelled")]
        total_ok += chunk_ok
        lines.append(f"[run {rid}]: status={status} concl={concl} updated={upd}")
        lines.append(f"  jobs total={len(jobs)} {counts} | chunks ok={chunk_ok}/{len(chunk_jobs)} fail={chunk_fail}")
        if oldest_running:
            lines.append(f"  oldest running: {oldest_running[1]} since {oldest_running[0]}")
        if failed:
            lines.append(f"  FAILED/CANCELLED: {failed}")
        arts = paged(f"repos/{REPO}/actions/runs/{rid}/artifacts")
        exp = [a.get("expires_at") for a in arts if a.get("expires_at")]
        size = sum(a.get("size_in_bytes", 0) for a in arts)
        lines.append(f"  artifacts: {len(arts)} total {size/1e9:.2f} GB, earliest expiry: {min(exp) if exp else '-'}")
    lines.append(f"TOTAL chunks ok: {total_ok} (need 130 for the full render)")
    txt = "\n".join(lines)
    print(txt)
    with open(os.path.join(DIR, "monitor.log"), "a") as f:
        f.write(txt + "\n\n")

if __name__ == "__main__":
    main()
