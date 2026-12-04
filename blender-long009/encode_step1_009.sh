#!/bin/bash
# Step 1: stitch 16,821 frames @30fps + VO (untouched, AAC re-encode) -> intermediate MP4.
# Step 2 (sfx_mix_long009.sh) mixes the SFX bed on top with -c:v copy.
set -euo pipefail
cd "$(dirname "$0")"
ffmpeg -y -v info -framerate 30 -i final/frames/f%06d.jpg \
  -i /home/hatch/workspace/geosfacts/long-009/voiceover.mp3 \
  -map 0:v -map 1:a -t 560.7 \
  -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p \
  -c:a aac -b:a 160k -movflags +faststart \
  final/long009-final-novo.mp4
echo "STEP1 DONE"
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,duration -show_entries format=duration,size -of default=noprint_wrappers=1 final/long009-final-novo.mp4
