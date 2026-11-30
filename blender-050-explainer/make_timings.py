#!/usr/bin/env python3
"""make_timings.py — timings.json for the 050 EXPLAINER build.
Reuses the ORIGINAL explainer VO (voiceover.wav, 57.959s, Arlo, Gemini PASS).
Transcribes with faster-whisper (tiny) + word timestamps, splits into the
7 original script sentences, emits shot boundaries + lip-sync words.
Shot = one script sentence; total forced to 1739 frames (57.97s).
"""
import json, math, os, re, subprocess, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
VENV = "/home/hatch/workspace/github-skills-test/gh-render-work/blender-051-story/.venv"
sys.path.insert(0, os.path.join(VENV, "lib", "python3.12", "site-packages"))

SENTS = [
    "Wait, you are about to speak, and your mouth is suddenly bone dry, so what just happened?",
    "Three major saliva gland pairs do most of the work, making around a liter of spit a day.",
    "Your nerves run those glands, and when you get nervous, your fight or flight side cuts the watery flow, leaving thick saliva behind.",
    "It feels thick and sticky, and your tongue feels glued to the roof of your mouth.",
    "Then you breathe through your mouth, fast and shallow, and that air dries out what moisture is left.",
    "Your brain means well, because in a real emergency, running matters more than making spit, but it can not tell an interview from a bear.",
    "So the dry mouth is just your body getting ready to run, and it fades as you calm down. Does it hit you too? Tell us below, then watch why you can not tickle yourself, and follow.",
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
        elif w == "youre":
            mid = (s + e) / 2
            expanded.append(("you", s, mid))
            expanded.append(("are", mid, e))
        elif w in _digits:
            expanded.append((_digits[w], s, e))
        else:
            expanded.append((w, s, e))
    words = expanded
    # Known tiny-model mishearings of THIS VO (deliverable.md / whisper.json):
    # "calm" heard as "calmed" — map back safely (script has no "calmed").
    _fix = {"calmed": "calm"}
    words = [(_fix.get(w, w), s, e) for w, s, e in words]
    print(f"heard {len(words)} words (script 154)")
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
        # Fuzzy first-word window (vo_pipeline lesson): Whisper may DROP
        # a sentence's first word entirely (050 S4: "It" before "feels"
        # never heard). Earliest window matching >=2 of the first 3
        # script words in order wins; start at the first matched word.
        start_i = None
        for j in range(prev_end_i + 1, len(words)):
            w3 = [words[k][0] for k in range(j, min(j + 3, len(words)))]
            if len(w3) >= 2 and w3[0] == sw[0] and w3[1] == sw[1]:
                start_i = j
                break
            if len(w3) >= 3 and w3[0] == sw[1] and w3[1] == sw[2]:
                start_i = j  # first word dropped
                break
            if len(w3) >= 3 and w3[0] == sw[0] and w3[1] == sw[2]:
                start_i = j  # second word dropped
                break
        assert start_i is not None, f"sentence {si+1} first words {sw[:3]!r} not found"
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
    shots[-1]["end"] = 1739
    out = {"total_frames": 1739, "duration": round(total_dur, 3),
           "shots": shots,
           "words": [[w, round(s, 3), round(e, 3)] for w, s, e in words]}
    json.dump(out, open(os.path.join(HERE, "timings.json"), "w"), indent=2)
    print("wrote timings.json")

if __name__ == "__main__":
    main()
