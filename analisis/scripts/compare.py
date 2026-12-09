#!/usr/bin/env python3
"""Pone REF | MÍO lado a lado en los mismos segundos. Uso: compare.py ref.mp4 mio.mp4 out.jpg t1 t2 ..."""
import sys, subprocess, io
from PIL import Image, ImageDraw
ref, mine, out = sys.argv[1:4]; ts = [float(t) for t in sys.argv[4:]]
def grab(v, t):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", v, "-frames:v", "1", "-vf", "scale=360:640", "-f", "image2", "-c:v", "png", "-"], capture_output=True).stdout
    return Image.open(io.BytesIO(b)).convert("RGB")
s = Image.new("RGB", (720 * len(ts) // 2 if len(ts) > 1 else 720, 0))
rows = []
for t in ts:
    r = Image.new("RGB", (730, 660), "white"); r.paste(grab(ref, t), (0, 20)); r.paste(grab(mine, t), (370, 20))
    ImageDraw.Draw(r).text((5, 3), f"t={t}s   REF                                  MIO", fill="black"); rows.append(r)
cols = 3; W = 730 * cols; Hh = 660 * ((len(rows) + cols - 1) // cols)
s = Image.new("RGB", (W, Hh), "white")
for i, r in enumerate(rows): s.paste(r, ((i % cols) * 730, (i // cols) * 660))
s.save(out, quality=88)
