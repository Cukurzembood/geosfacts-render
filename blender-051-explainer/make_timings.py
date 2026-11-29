#!/usr/bin/env python3
"""make_timings.py — timings.json for the 051 EXPLAINER build.
Reuses the ORIGINAL explainer VO (voiceover.wav, 59.205s, Arlo, Gemini PASS).
Transcribes with faster-whisper (tiny) + word timestamps, splits into the
7 original script sentences, emits shot boundaries + lip-sync words.
Shot = one script sentence; total forced to 1777 frames (59.23s).
"""
import json, math, os, re, subprocess, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
VENV = "/home/hatch/workspace/github-skills-test/gh-render-work/blender-051-story/.venv"
sys.path.insert(0, os.path.join(VENV, "lib", "python3.12", "site-packages"))

SENTS = [
    "Wait, you breathe fine, then you hit the pillow and your nose clogs up, so what changed?",
    "Inside your nose sit the turbinates, spongy ridges full of blood vessels that warm and filter the air you breathe.",
    "Stand up and gravity helps blood drain down from your head, so those sponges stay slim and air flows free.",
    "Lie flat and blood flows back up into them, they swell like a sponge soaking up water, and the airway narrows.",
    "Your nostrils take turns all day, one swelling up while the other stays open, then they swap every few hours.",
    "Roll onto one side and the lower nostril clogs more, roll over and the blockage follows you, like your nose is playing favorites.",
    "So no cold is sneaking up on you, it is gravity and blood flow teaming up when you lie down. Does your nose do this too? Tell us below, then watch why you can not tickle yourself, and follow.",
]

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
    sent_words = [[norm(w) for w in s.split()] for s in SENTS]
    print(f"{len(SENTS)} sentences, {[len(s) for s in sent_words]} words/sent")
    model = WhisperModel("tiny", device="cpu", compute_type="int8")
    segs, _ = model.transcribe(load_16k(os.path.join(HERE, "voiceover.wav")),
                               word_timestamps=True, language="en")
    words = [(norm(w.word), float(w.start), float(w.end))
             for s in segs for w in s.words if norm(w.word)]
    _digits = {"0": "zero", "1": "one", "2": "two", "3": "three", "4": "four",
               "5": "five", "6": "six", "7": "seven", "8": "eight", "9": "nine", "10": "ten"}
    expanded = []
    for w, s, e in words:
        if w == "cannot":
            mid = (s + e) / 2
            expanded.append(("can", s, mid))
            expanded.append(("not", mid, e))
        elif w in _digits:
            expanded.append((_digits[w], s, e))
        else:
            expanded.append((w, s, e))
    words = expanded
    # Known tiny-model mishearings of THIS VO (deliverable.md: "Lie"->"Life"):
    # the script contains no "life"/"spungy"/"teeming", so map back safely.
    _fix = {"life": "lie", "spungy": "spongy", "teeming": "teaming"}
    words = [(_fix.get(w, w), s, e) for w, s, e in words]
    print(f"heard {len(words)} words (script 160)")
    missing = [w for s in sent_words for w in s if w not in [x[0] for x in words]]
    print("script words never heard:", sorted(set(missing)))
    total_dur = float(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", os.path.join(HERE, "voiceover.wav")],
        capture_output=True, text=True).stdout.strip())
    print(f"VO {total_dur:.3f}s")
    shots = []
    prev_end_i = -1
    prev_end_f = 1
    for si, sw in enumerate(sent_words):
        start_i = None
        for j in range(prev_end_i + 1, len(words)):
            if words[j][0] == sw[0]:
                start_i = j
                break
        assert start_i is not None, f"sentence {si+1} first word {sw[0]!r} not found"
        end_i = None
        for anchor in (sw[-1], sw[-2], sw[-3]):
            for j in range(start_i, min(len(words), start_i + 80)):
                if words[j][0] == anchor:
                    end_i = j
                    break
            if end_i is not None:
                break
        assert end_i is not None, f"sentence {si+1} end anchor not found"
        s_f = 1 if si == 0 else max(prev_end_f, int(words[start_i][1] * 30) + 1)
        e_f = int(words[end_i][2] * 30) + 1
        shots.append({"start": s_f, "end": e_f})
        print(f"shot {si+1}: frames {s_f}-{e_f} ({words[start_i][1]:.2f}-{words[end_i][2]:.2f}s) "
              f"first={words[start_i][0]!r} last={words[end_i][0]!r}")
        prev_end_i = end_i
        prev_end_f = e_f + 1
    shots[0]["start"] = 1
    for i in range(1, len(shots)):
        shots[i]["start"] = shots[i - 1]["end"] + 1
    shots[-1]["end"] = 1777
    out = {"total_frames": 1777, "duration": round(total_dur, 3),
           "shots": shots,
           "words": [[w, round(s, 3), round(e, 3)] for w, s, e in words]}
    json.dump(out, open(os.path.join(HERE, "timings.json"), "w"), indent=2)
    print("wrote timings.json")

if __name__ == "__main__":
    main()
