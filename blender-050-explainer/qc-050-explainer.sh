#!/bin/bash
# QC for final-blender-050-explainer.mp4 (zero-defect gate).
# Checks: frame count 1739, 1080x1920/30fps, audio present + not silent,
# 0 black frames, loudnorm, 1 frame per shot + 1s-apart motion pairs
# (mechanism shots 2/3/4/5/6), plus boundary frames at every shot cut
# (flash-frame audit — the S6a/S6b keyframe collision class from 051).
# Usage: ./qc-050-explainer.sh [mp4-path]  (default: final/final-blender-050-explainer.mp4)
set -u
cd "$(dirname "$0")"
MP4="${1:-final/final-blender-050-explainer.mp4}"
OUTDIR="$(dirname "$MP4")/qc"
mkdir -p "$OUTDIR"
echo "== ffprobe (count_frames) =="
ffprobe -v error -count_frames -show_entries stream=codec_type,width,height,r_frame_rate,nb_read_frames,duration,codec_name -show_entries format=duration,size -of default=noprint_wrappers=1 "$MP4"
echo "== audio: silencedetect (full file) =="
ffmpeg -v info -i "$MP4" -af silencedetect=noise=-50dB:d=0.5 -vn -sn -dn -f null - 2>&1 | grep -E "silence_(start|end|duration)" | head -20
echo "(no silence_* lines above = no gaps >= 0.5s)"
echo "== audio: volumedetect =="
ffmpeg -v info -i "$MP4" -af volumedetect -vn -sn -dn -f null - 2>&1 | grep -E "mean_volume|max_volume"
echo "== audio: loudnorm (single pass) =="
ffmpeg -v error -i "$MP4" -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -vn -sn -dn -f null - 2>&1 | tail -12
echo "== black frames =="
ffmpeg -v info -i "$MP4" -vf blackdetect=d=0.1:pic_th=0.98:pix_th=0.10 -an -f null - 2>&1 | grep -E "black_start|black_end" | head -20
echo "(no black_* lines above = 0 black frames)"
echo "== shot frames + motion pairs + cut boundaries (accurate seek) =="
python3 - "$MP4" "$OUTDIR" <<'EOF'
import json, subprocess, sys
mp4, out = sys.argv[1], sys.argv[2]
shots = json.load(open("timings.json"))["shots"]
def grab(f, name):
    # accurate seek: -ss AFTER -i decodes to the exact frame
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", mp4,
                    "-vf", f"select='eq(n\\,{f-1})'", "-frames:v", "1",
                    f"{out}/{name}.jpg"], check=True)
for i, s in enumerate(shots, 1):
    mid = (s["start"] + s["end"]) // 2
    grab(mid, f"shot{i}_f{mid}")
    if i in (2, 3, 4, 5, 6):
        grab(min(mid + 30, s["end"]), f"shot{i}_f{mid + 30}_plus1s")
# cut-boundary audit: last + first frame of every cut (flash check)
# 050 cuts: 221/222, 452/453, 730/731, 884/885, 1076/1077, 1343/1344
for a, b in [(221,222),(452,453),(730,731),(884,885),(1076,1077),(1343,1344)]:
    grab(a, f"cut_f{a}")
    grab(b, f"cut_f{b}")
print("frames in", out)
EOF
ls "$OUTDIR"
