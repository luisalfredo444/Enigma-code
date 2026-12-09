#!/usr/bin/env python3
"""Borra subtítulos quemados (relleno de color + contorno negro) por inpainting.

Uso: python3 remove_burned_subs.py ENTRADA.mp4 SALIDA.mp4 [--band 0.50:0.62] [--dilate 7]

Busca en una franja horizontal (fracción del alto) componentes de color saturado
(amarillo/verde/cian/blanco puro) con forma de letra, los agranda para cubrir el
contorno y los rellena con cv2.inpaint. Conserva el audio.
"""
import argparse, subprocess, cv2, numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("inp"); ap.add_argument("out")
ap.add_argument("--band", default="0.50:0.62")
ap.add_argument("--dilate", type=int, default=7)
ap.add_argument("--colors", default="yellow,green,cyan,white")
ap.add_argument("--rect", type=int, default=0, help="borra el rectángulo de la palabra + N px")
a = ap.parse_args()

cap = cv2.VideoCapture(a.inp)
W, H, fps = int(cap.get(3)), int(cap.get(4)), cap.get(5)
y0, y1 = [int(float(x) * H) for x in a.band.split(":")]
want = set(a.colors.split(","))
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                        "-r", str(fps), "-i", "-", "-i", a.inp, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264",
                        "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "copy", a.out],
                       stdin=subprocess.PIPE)
k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * a.dilate + 1, 2 * a.dilate + 1))
n = 0
while True:
    ok, f = cap.read()
    if not ok:
        break
    roi = f[y0:y1].astype(np.int16)
    b, g, r = roi[..., 0], roi[..., 1], roi[..., 2]
    m = np.zeros(b.shape, bool)
    if "yellow" in want: m |= (r > 190) & (g > 190) & (b < 120)
    if "green" in want:  m |= (g > 170) & (r < 170) & (b < 120) & (g - r > 50)
    if "cyan" in want:   m |= (g > 190) & (b > 190) & (r < 130)
    if "white" in want:  m |= (r > 238) & (g > 238) & (b > 238)
    m = m.astype(np.uint8)
    # el relleno de letra está rodeado de negro: exige contorno oscuro cerca
    dark = ((roi.max(-1) < 60)).astype(np.uint8)
    near_dark = cv2.dilate(dark, np.ones((7, 7), np.uint8))
    m &= near_dark
    nlab, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    keep = np.zeros_like(m)
    for i in range(1, nlab):
        x, y, w, h, area = st[i]
        if 12 <= h <= 70 and w <= 120 and area >= 25:
            keep[lab == i] = 1
    if keep.any():
        # solo la línea de texto: filas con más letras
        rows = keep.sum(1); cy = int(np.argmax(np.convolve(rows, np.ones(40), "same")))
        keep[:max(0, cy - 45)] = 0; keep[cy + 45:] = 0
        if a.rect:
            ys, xs = np.nonzero(keep); mask = np.zeros_like(keep)
            mask[max(0, ys.min()-a.rect):ys.max()+a.rect, max(0, xs.min()-a.rect):xs.max()+a.rect] = 1
        else:
            mask = cv2.dilate(keep, k)
        f[y0:y1] = cv2.inpaint(f[y0:y1], mask * 255, 5, cv2.INPAINT_TELEA)
    enc.stdin.write(f.tobytes()); n += 1
enc.stdin.close(); enc.wait()
print("frames", n)
