#!/bin/bash
# ROUND 5 re-probe: after camera speed-up + S7 window rebuild + S4 strands
# removal + S5 wind fix. Renders 1s-apart camera pairs (14 frames) and key
# stills (9 frames) from the NEW scene at 540x960.
# Run detached: nohup ./round5.sh > round5.log 2>&1 &
cd "$(dirname "$0")"
BL=~/blender501/blender-5.0.1-linux-x64/blender
render_one() {
  local f=$1 dest=$2
  echo "=== $dest f$f $(date +%H:%M:%S) ==="
  timeout 1200 xvfb-run -a "$BL" -b --python scene_explainer.py -- \
    --start $f --end $f --total 1739 --timings timings.json --res 540x960 2>&1 \
    | grep -E "BLENDER_050|Error|Traceback|error" | head -10
  cp -f out/frame_$(printf %04d $f).png $dest/f$f.png 2>/dev/null
  ls -la $dest/f$f.png 2>/dev/null || echo "MISSING $dest f$f"
}
for f in 96 126 322 352 576 606 792 822 965 995 1195 1225 1526 1556; do
  render_one $f pairs
done
for f in 170 337 650 807 980 1210 1320 1540 1700; do
  render_one $f stills
done
echo "ROUND5 DONE $(date)"
