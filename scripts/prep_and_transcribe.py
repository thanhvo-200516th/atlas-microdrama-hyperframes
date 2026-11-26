#!/usr/bin/env python3
"""
Atlas Micro-Drama Folder Prep & Word-Level Timestamp Extractor.
Usage:
  python3 prep_and_transcribe.py <source_clips_dir> <target_project_dir>
"""
import sys
import os
import re
import shutil
import json
from faster_whisper import WhisperModel

SKILL_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def normalize_clip_filename(fn: str):
    """Map messy filenames like '4 .mp4', '6', 'clip_1.mp4' to '1.mp4'..'6.mp4'."""
    if fn.startswith(".") or fn.endswith("_final.mp4"):
        return None
    m = re.search(r"([1-6])", fn)
    if not m:
        return None
    return f"{m.group(1)}.mp4"

def main():
    if len(sys.argv) < 3:
        print("Usage: prep_and_transcribe.py <source_clips_dir> <target_project_dir>")
        sys.exit(1)

    src_dir = os.path.abspath(sys.argv[1])
    proj_dir = os.path.abspath(sys.argv[2])

    clips_out = os.path.join(proj_dir, "assets", "clips")
    fonts_out = os.path.join(proj_dir, "assets", "fonts")
    audio_out = os.path.join(proj_dir, "assets", "audio")
    os.makedirs(clips_out, exist_ok=True)
    os.makedirs(fonts_out, exist_ok=True)
    os.makedirs(audio_out, exist_ok=True)

    # Copy bundled fonts and audio from skill package
    for fn in os.listdir(os.path.join(SKILL_ROOT, "assets", "fonts")):
        shutil.copy2(os.path.join(SKILL_ROOT, "assets", "fonts", fn), os.path.join(fonts_out, fn))
    for fn in os.listdir(os.path.join(SKILL_ROOT, "assets", "audio")):
        shutil.copy2(os.path.join(SKILL_ROOT, "assets", "audio", fn), os.path.join(audio_out, fn))

    # Normalize & copy 6 video clips
    mapped = {}
    for fn in sorted(os.listdir(src_dir)):
        full_p = os.path.join(src_dir, fn)
        if not os.path.isfile(full_p):
            continue
        norm = normalize_clip_filename(fn)
        if norm:
            dst_p = os.path.join(clips_out, norm)
            shutil.copy2(full_p, dst_p)
            mapped[norm] = dst_p
            print(f"[PREP] Copied '{fn}' -> '{dst_p}'")

    # Transcribe with faster-whisper
    print("[WHISPER] Running word-level transcription (base.en, int8)...")
    model = WhisperModel("base.en", device="cpu", compute_type="int8")
    transcript = {}
    for clip_name in sorted(mapped.keys()):
        clip_path = mapped[clip_name]
        segments, _ = model.transcribe(clip_path, word_timestamps=True)
        words = []
        print(f"=== {clip_name} ===")
        for seg in segments:
            for w in seg.words:
                item = {
                    "word": w.word.strip(),
                    "start": round(w.start, 2),
                    "end": round(w.end, 2),
                }
                words.append(item)
                print(f"  [{item['start']:4.2f} -> {item['end']:4.2f}] {item['word']}")
        transcript[clip_name] = words

    out_json = os.path.join(proj_dir, "word_timestamps.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(transcript, f, indent=2, ensure_ascii=False)
    print(f"[DONE] Saved word timestamps to {out_json}")

if __name__ == "__main__":
    main()
