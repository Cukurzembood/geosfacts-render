#!/bin/bash
# Re-render S1 frames + missing S7 pair frame from the CURRENT scene
# (post 02:49 nerd1 park-key fix) to verify the rise-in bug is gone.
cd "$(dirname "$0")"
BL=~/blender501/blender-5.0.1-linux-x64/blender
for f in 1 96 170 1556; do
  echo "=== retest f$f $(date +%H:%M:%S) ==="
  timeout 1200 xvfb-run -a "$BL" -b --python scene_explainer.py -- \
    --start $f --end $f --total 1739 --timings timings.json --res 540x960 2>&1 \
    | grep -E "BLENDER_050|Error|Traceback|error" | head -10
  cp -f out/frame_$(printf %04d $f).png retest-f$f.png 2>/dev/null
  ls -la retest-f$f.png 2>/dev/null || echo "RETEST f$f MISSING"
done
echo "RETEST DONE $(date)"
