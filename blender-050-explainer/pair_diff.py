#!/usr/bin/env python3
"""Measure 1s-apart camera-pair motion: mean absolute pixel diff (%) between
two frames. Usage: python3 pair_diff.py pairs/f96.png pairs/f126.png [...]
Prints one line per consecutive pair given. Also compares against a
baseline: old pairs had ~3-4% diff (invisible camera move)."""
import sys
import numpy as np
from PIL import Image

def load(p):
    return np.asarray(Image.open(p).convert("L"), dtype=np.float32)

for i in range(0, len(sys.argv) - 1, 2):
    a, b = sys.argv[i + 1], sys.argv[i + 2]
    x, y = load(a), load(b)
    diff = np.abs(x - y).mean() / 255.0 * 100
    print(f"{a} vs {b}: mean-abs-diff {diff:.2f}%")
