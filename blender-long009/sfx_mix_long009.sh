#!/bin/bash
# Step 2: mix the SFX bed (sfx/sfx-bed-long009.wav: 44 whooshes + 45 pops,
# peak -12 dBFS, built by make_sfx_bed009.py) on top of the step-1 MP4.
# VO is NEVER touched: video stream copied, audio mixed then AAC re-encoded.
# Usage: ./sfx_mix_long009.sh
set -euo pipefail
cd "$(dirname "$0")"
IN="final/long009-final-novo.mp4"
BED="sfx/sfx-bed-long009.wav"
OUT="final/long009-final.mp4"
[ -f "$IN" ] || { echo "missing $IN — run encode_step1_009.sh first"; exit 1; }
[ -f "$BED" ] || { echo "missing $BED — run make_sfx_bed009.py first"; exit 1; }
ffmpeg -y -v error -i "$IN" -i "$BED" \
  -filter_complex "[0:a][1:a]amix=inputs=2:normalize=0:duration=first[aout]" \
  -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 160k -movflags +faststart "$OUT"
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,duration -show_entries format=duration,size -of default=noprint_wrappers=1 "$OUT"
echo "SFX MIX DONE: $OUT"
