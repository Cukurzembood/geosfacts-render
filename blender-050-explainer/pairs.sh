#!/bin/bash
# Camera-motion visual proof: 1s-apart pairs (mid-15 / mid+15) per shot.
# Frames: S1 96/126 | S2 322/352 | S3 576/606 | S4 792/822 | S5 965/995 |
# S6 1195/1225 | S7 1526/1556. Rendered at 540x960 into pairs/.
cd "$(dirname "$0")"
BL=~/blender501/blender-5.0.1-linux-x64/blender
for f in 96 126 322 352 576 606 792 822 965 995 1195 1225 1526 1556; do
  echo "=== pair f$f $(date +%H:%M:%S) ==="
  timeout 1200 xvfb-run -a "$BL" -b --python scene_explainer.py -- \
    --start $f --end $f --total 1739 --timings timings.json --res 540x960 2>&1 \
    | grep -E "BLENDER_050|Error|Traceback|error" | head -5
  cp -f out/frame_$(printf %04d $f).png pairs/f$f.png 2>/dev/null
  ls -la pairs/f$f.png 2>/dev/null || echo "PAIR f$f MISSING"
done
echo "PAIRS DONE $(date)"
