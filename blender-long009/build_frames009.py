#!/usr/bin/env python3
"""long-009 final encode — step 0: verify all 16,821 frames exist and build
a flat symlink dir final/frames/f%06d.jpg for ffmpeg image2 input.
Frames are located by walking dl-frames/ (any layout: main/chunk-N/out,
split runs, etc.) and indexing frame_%04d.jpg — so split re-runs need no
hardcoded mapping. Duplicate frame numbers across runs are an error.
"""
import os, re, sys

BASE = os.path.dirname(os.path.abspath(__file__))
DL = os.path.join(BASE, "dl-frames")
OUT = os.path.join(BASE, "final", "frames")
TOTAL = 16821

def main():
    index = {}
    dups = []
    for root, _, files in os.walk(DL):
        for fn in files:
            m = re.match(r"frame_(\d+)\.jpg$", fn)
            if not m:
                continue
            f = int(m.group(1))
            p = os.path.join(root, fn)
            if f in index and index[f] != p:
                dups.append((f, index[f], p))
            index.setdefault(f, p)
    if dups:
        print("DUPLICATE frames:")
        for f, a, b in dups[:20]:
            print(f"  frame {f}: {a} vs {b}")
        sys.exit(1)
    missing = [f for f in range(1, TOTAL + 1) if f not in index]
    os.makedirs(OUT, exist_ok=True)
    for n in os.listdir(OUT):
        p = os.path.join(OUT, n)
        if os.path.islink(p) or os.path.isfile(p):
            os.unlink(p)
    for f in range(1, TOTAL + 1):
        if f in index:
            os.symlink(os.path.abspath(index[f]), os.path.join(OUT, "f%06d.jpg" % f))
    print("linked: %d / %d" % (TOTAL - len(missing), TOTAL))
    if missing:
        print("MISSING %d, first:" % len(missing), missing[:20])
        sys.exit(1)
    print("FRAMES OK")

if __name__ == "__main__":
    main()
