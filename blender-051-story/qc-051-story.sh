#!/bin/bash
# QC for final-blender-051-story.mp4 (run after downloading the artifact).
# Checks: frame count 1777, 1080x1920/30fps, audio present + not silent,
# 0 black frames, loudnorm, 1 frame per shot + 1s-apart motion pairs.
# Usage: ./qc-051-story.sh [mp4-path]   (default: final-blender-051-story.mp4)
set -u
MP4="${1:-final-blender-051-story.mp4}"
OUTDIR="$(dirname "$MP4")/qc"
mkdir -p "$OUTDIR"
echo "== ffprobe =="
ffprobe -v error -count_frames -show_entries stream=codec_type,width,height,r_frame_rate,nb_read_frames,duration,codec_name -show_entries format=duration,size -of default=noprint_wrappers=1 "$MP4"
echo "== audio: silencedetect (full file) =="
ffmpeg -v info -i "$MP4" -af silencedetect=noise=-50dB:d=0.5 -vn -sn -dn -f null - 2>&1 | grep -E "silence_(start|end|duration)" | head -20
echo "== audio: loudnorm (single pass) =="
ffmpeg -v error -i "$MP4" -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -vn -sn -dn -f null - 2>&1 | tail -12
echo "== black frames =="
ffmpeg -v info -i "$MP4" -vf blackdetect=d=0.1:pic_th=0.98:pix_th=0.10 -an -f null - 2>&1 | grep -E "black_start|black_end" | head -20
echo "(no black_* lines above = 0 black frames)"
echo "== shot frames + motion pairs =="
python3 - "$MP4" "$OUTDIR" <<'EOF'
import json, subprocess, sys
mp4, out = sys.argv[1], sys.argv[2]
shots = json.load(open("timings.json"))["shots"]
def grab(f, name):
    t = (f - 1) / 30.0
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(t), "-i", mp4,
                    "-frames:v", "1", f"{out}/{name}.jpg"], check=True)
for i, s in enumerate(shots, 1):
    mid = (s["start"] + s["end"]) // 2
    grab(mid, f"shot{i}_f{mid}")
    # motion pair: mid and mid+30 (1 s later) for the mechanism shots 3/4/5/6
    if i in (3, 4, 5, 6):
        grab(min(mid + 30, s["end"]), f"shot{i}_f{mid + 30}_plus1s")
print("frames in", out)
EOF
ls "$OUTDIR"
