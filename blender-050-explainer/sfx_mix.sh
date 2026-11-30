#!/bin/bash
# Mix SFX into the GH-stitched 050 explainer MP4 (VO NEVER touched).
# Whooshes (0.6s, centered on each cut) + pops (0.07s, at action beats)
# per SFX_PLAN.md. Output: final/final-blender-050-explainer.mp4 (SFX mix).
# Usage: ./sfx_mix.sh [gh-mp4-path]  (default: final/final-blender-050-explainer-gh.mp4)
set -euo pipefail
cd "$(dirname "$0")"
GH="${1:-final/final-blender-050-explainer-gh.mp4}"
OUT="final/final-blender-050-explainer.mp4"
mkdir -p final sfx
[ -f sfx/whoosh.wav ] && [ -f sfx/pop.wav ] || python3 sfx_make.py

FILTER=$(python3 - <<'EOF'
w_centers = [7.37, 15.07, 24.33, 29.47, 35.87, 44.77]
p_times = [5.07, 7.73, 18.37, 24.37, 30.00, 42.60, 45.13, 54.63]
parts = []
parts.append("[1:a]asplit=%d%s" % (len(w_centers), "".join(f"[W{i}]" for i in range(len(w_centers)))))
parts.append("[2:a]asplit=%d%s" % (len(p_times), "".join(f"[P{i}]" for i in range(len(p_times)))))
labels = ["[0:a]"]
for i, c in enumerate(w_centers):
    ms = int(round((c - 0.30) * 1000))
    parts.append(f"[W{i}]adelay={ms}|{ms}[w{i}]")
    labels.append(f"[w{i}]")
for i, t in enumerate(p_times):
    ms = int(round(t * 1000))
    parts.append(f"[P{i}]adelay={ms}|{ms}[p{i}]")
    labels.append(f"[p{i}]")
n = len(labels)
parts.append("".join(labels) + f"amix=inputs={n}:normalize=0:duration=first[aout]")
print(";".join(parts))
EOF
)
echo "mixing: $GH -> $OUT"
ffmpeg -y -v error -i "$GH" -i sfx/whoosh.wav -i sfx/pop.wav \
  -filter_complex "$FILTER" \
  -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 160k -movflags +faststart "$OUT"
ffprobe -v error -show_entries stream=codec_type,codec_name,duration -show_entries format=duration,size -of default=noprint_wrappers=1 "$OUT"
echo "SFX MIX DONE: $OUT"
