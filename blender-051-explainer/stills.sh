#!/bin/bash
# Render storyboard stills at 540x960 (local Blender 5.0.1, Eevee).
# Frames: S1 96 | S2 320 | S3 565 | S4 800 + 900 (swell late) | S5 1030 + 1080
# (swap) | S6a 1200 (roll) | S6b 1330 | S7 1580 + 1760 (CTA).
# Run detached: nohup ./stills.sh > stills/batch.log 2>&1 &
cd "$(dirname "$0")"
BL=~/blender501/blender-5.0.1-linux-x64/blender
for f in 96 320 565 800 900 1030 1080 1200 1330 1580 1760; do
  echo "=== still f$f $(date +%H:%M:%S) ==="
  timeout 1200 xvfb-run -a "$BL" -b --python scene_explainer.py -- \
    --start $f --end $f --total 1777 --timings timings.json --res 540x960 2>&1 \
    | grep -E "BLENDER_051|Error|Traceback|error" | head -20
  cp -f out/frame_$(printf %04d $f).png stills/f$f.png 2>/dev/null
  ls -la stills/f$f.png 2>/dev/null || echo "STILL f$f MISSING"
done
echo "STILLS DONE $(date)"
