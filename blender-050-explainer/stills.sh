#!/bin/bash
# Render storyboard stills at 540x960 (local Blender 5.0.1, Eevee).
# Frames: S1 170 ("?" after "dry") | S2 337 (taps flowing) | S3 650 (switch
# flipped, goo dripping) | S4 807 (tongue glued) | S5 980 (wind + puddle
# shrinking) | S6 1210 (interview vs bear, "!") | S7 1540 (calm + window) |
# S7 CTA 1700 ("+ FOLLOW").
# Run detached: nohup ./stills.sh > stills/batch.log 2>&1 &
cd "$(dirname "$0")"
BL=~/blender501/blender-5.0.1-linux-x64/blender
for f in 337 650 1210 1320 1540 1700; do
  echo "=== still f$f $(date +%H:%M:%S) ==="
  timeout 1200 xvfb-run -a "$BL" -b --python scene_explainer.py -- \
    --start $f --end $f --total 1739 --timings timings.json --res 540x960 2>&1 \
    | grep -E "BLENDER_050|Error|Traceback|error" | head -20
  cp -f out/frame_$(printf %04d $f).png stills/f$f.png 2>/dev/null
  ls -la stills/f$f.png 2>/dev/null || echo "STILL f$f MISSING"
done
echo "STILLS DONE $(date)"
