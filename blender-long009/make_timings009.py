#!/usr/bin/env python3
"""make_timings009.py — timings.json for the long-009 Blender explainer build.
Reuses the EXISTING long-009 VO (voiceover.wav, 560.690s, Arlo, Gemini PASS).
Re-runs faster-whisper (tiny) for word timestamps ONLY (lip-sync) — no new TTS.
Chapter boundaries from chapters.md (15 chapters). 1 shot != 1 sentence here:
shots are defined per chapter by the chapter scene modules (3 shots/chapter);
this file emits chapters + words; the merged shot list comes from the modules.
"""
import json, os, re, subprocess, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
VENV = "/home/hatch/workspace/github-skills-test/gh-render-work/blender-051-story/.venv"
sys.path.insert(0, os.path.join(VENV, "lib", "python3.12", "site-packages"))

# Chapter starts (seconds) from chapters.md; end = VO duration.
CH_STARTS = [0.3333, 37.1444, 81.5889, 126.4667, 161.7333, 205.2889, 242.0333,
             280.5556, 320.9222, 362.7889, 397.3, 435.7222, 478.0889, 513.5667,
             548.6778]
CH_TITLES = [
    "They would pay to avoid a shock. Then they pressed it.",
    "The word boredom is younger than you think",
    "Wanting, but unable, to engage",
    "The MAC model: attention plus meaning",
    "Why boredom stretches time",
    "The bored mink",
    "Boredom makes you eat more",
    "Anything new, even disgusting",
    "Boredom reaches backward",
    "The payoff: boredom makes you creative",
    "The phone book study",
    "Some brains slide off faster",
    "Two levers: attention and meaning",
    "Let your mind wander on purpose",
    "Your turn: the most boring thing ever",
]
SCRIPT = open(os.path.join("/home/hatch/workspace/geosfacts/long-009",
                           "flowing-script.txt")).read()

def norm(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())

def load_16k(path):
    tmp = path + ".16k.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", path,
                    "-ar", "16000", "-ac", "1", tmp], check=True)
    with wave.open(tmp, "rb") as w:
        data = w.readframes(w.getnframes())
    os.remove(tmp)
    return np.frombuffer(data, dtype=np.int16).astype(np.float32) / 32768.0

def main():
    from faster_whisper import WhisperModel
    total_dur = float(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", os.path.join(HERE, "voiceover.wav")],
        capture_output=True, text=True).stdout.strip())
    total_frames = int(round(total_dur * 30))
    print(f"VO {total_dur:.3f}s -> {total_frames} frames @30fps", flush=True)
    model = WhisperModel("tiny", device="cpu", compute_type="int8")
    segs, _ = model.transcribe(load_16k(os.path.join(HERE, "voiceover.wav")),
                               word_timestamps=True, language="en")
    words = [(norm(w.word), float(w.start), float(w.end))
             for s in segs for w in s.words if norm(w.word)]
    _digits = {"0": "zero", "1": "one", "2": "two", "3": "three", "4": "four",
               "5": "five", "6": "six", "7": "seven", "8": "eight", "9": "nine",
               "10": "ten"}
    expanded = []
    for w, s, e in words:
        if w == "cannot":
            mid = (s + e) / 2
            expanded.append(("can", s, mid))
            expanded.append(("not", mid, e))
        elif w == "youre":
            mid = (s + e) / 2
            expanded.append(("you", s, mid))
            expanded.append(("are", mid, e))
        elif w in _digits:
            expanded.append((_digits[w], s, e))
        else:
            expanded.append((w, s, e))
    words = expanded
    # Known tiny-model mishearings (same class as 050/051/010): normalise back.
    _fix = {"calmed": "calm", "life": "lie", "spungy": "spongy",
            "teeming": "teaming"}
    words = [(_fix.get(w, w), s, e) for w, s, e in words]
    script_words = [norm(w) for w in SCRIPT.split()]
    print(f"heard {len(words)} words (script {len(script_words)})")
    heard = set(w for w, _, _ in words)
    missing = sorted(set(w for w in script_words if w not in heard))
    print("script words never heard:", missing)
    chapters = []
    for i, (ts, title) in enumerate(zip(CH_STARTS, CH_TITLES)):
        te = CH_STARTS[i + 1] if i + 1 < len(CH_STARTS) else total_dur
        fs = int(ts * 30) + 1 if i > 0 else 1
        fe = int(te * 30) if i + 1 < len(CH_STARTS) else total_frames
        chapters.append({"n": i + 1, "title": title,
                         "start_s": ts, "end_s": te,
                         "start": fs, "end": fe})
        print(f"  ch{i+1:02d} f{fs}-{fe} ({ts}s-{te}s) {title}")
    out = {"total_frames": total_frames, "duration": total_dur,
           "chapters": chapters,
           "shots": [{"start": c["start"], "end": c["end"]} for c in chapters],
           "words": [[w, s, e] for w, s, e in words]}
    with open(os.path.join(HERE, "timings.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("WROTE timings.json")

if __name__ == "__main__":
    main()
