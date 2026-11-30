#!/usr/bin/env python3
"""Regarde des extraits téléchargés : planche de 12 images (.planche.jpg) + transcription whisper (.txt).

    HF_HOME=$S/hf $S/venv/bin/python studio/regarder.py extraits/tiktok/sujet/*.mp4
"""
import sys, subprocess, json, pathlib
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8")
for f in map(pathlib.Path, sys.argv[1:]):
    planche = f.with_suffix(".planche.jpg")
    if not planche.exists():
        d = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(f)]))
        subprocess.run(["ffmpeg","-v","error","-y","-i",str(f),"-vf",f"fps=12/{d:.2f},scale=320:-2,tile=6x2","-frames:v","1",str(planche)])
    t = f.with_suffix(".txt")
    if not t.exists():
        import numpy as np
        a = np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",str(f),"-ac","1","-ar","16000","-f","f32le","-"]), np.float32)
        segs, info = m.transcribe(a, vad_filter=True)
        t.write_text(f"langue={info.language}\n" + "\n".join(f"[{s.start:5.1f}-{s.end:5.1f}] {s.text.strip()}" for s in segs))
    print("==", f.name); print(t.read_text()[:1500])
