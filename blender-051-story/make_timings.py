#!/usr/bin/env python3
"""make_timings.py — build timings.json for scene_story.py from the final VO.
Transcribes voiceover.wav with faster-whisper (word timestamps), splits words
into the 7 script sentences, and emits shot boundaries (1 shot per sentence)
plus the word list for lip-sync. Run AFTER the final VO exists.
Usage: .venv/bin/python make_timings.py
"""
import json, math, os, re, subprocess, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".venv", "lib", "python3.12", "site-packages"))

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
    txt = open(os.path.join(HERE, "script-50s.md")).read()
    m = re.search(r"## Full script \(\d+ words\)\n\n(.*?)## VO chunks", txt, re.S)
    sents = [re.sub(r"^\d+\. ", "", l) for l in m.group(1).strip().split("\n")]
    sent_words = [[norm(w) for w in s.split()] for s in sents]
    print(f"{len(sents)} sentences")

    model = WhisperModel("tiny", device="cpu", compute_type="int8")
    segs, _ = model.transcribe(load_16k(os.path.join(HERE, "voiceover.wav")),
                               word_timestamps=True, language="en")
    words = [(norm(w.word), float(w.start), float(w.end))
             for s in segs for w in s.words if norm(w.word)]
    # Whisper normalizations that break sequential sentence matching:
    # "Two" -> "2", "can not" -> "cannot". Expand them back.
    _digits = {"0": "zero", "1": "one", "2": "two", "3": "three", "4": "four",
               "5": "five", "6": "six", "7": "seven", "8": "eight", "9": "nine",
               "10": "ten"}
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
    print(f"heard {len(words)} words")

    # sequential match: for each sentence, find its first word then walk
    # Anchor-word matching: each sentence ends on a distinctive word
    # (clogged / thinks / air / water / swap / clears / yourself). The
    # earlier greedy sequential walk derailed on a single misheard word
    # (it skipped ahead into later sentences), so match anchors instead:
    # sentence start = first occurrence of its first word after the previous
    # sentence's end; sentence end = first occurrence of its last word after
    # that. Falls back to earlier words of the sentence if the anchor is missing.
    total_dur = float(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", os.path.join(HERE, "voiceover.wav")],
        capture_output=True, text=True).stdout.strip())
    total_frames = int(math.ceil(total_dur * 30))
    print(f"VO {total_dur:.2f}s -> {total_frames} frames")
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
            for j in range(start_i, min(len(words), start_i + 60)):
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
    # make shots contiguous and cover 1..total
    shots[0]["start"] = 1
    for i in range(1, len(shots)):
        shots[i]["start"] = shots[i - 1]["end"] + 1
    shots[-1]["end"] = total_frames
    out = {"total_frames": total_frames, "duration": round(total_dur, 2),
           "shots": shots,
           "words": [[w, round(s, 3), round(e, 3)] for w, s, e in words]}
    json.dump(out, open(os.path.join(HERE, "timings.json"), "w"), indent=2)
    print("wrote timings.json")

if __name__ == "__main__":
    main()
