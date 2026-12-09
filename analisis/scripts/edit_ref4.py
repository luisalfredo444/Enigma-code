#!/usr/bin/env python3
"""Aplica la variante ref4 del estilo "Negocios que..." a un video.

Uso: python3 edit_ref4.py ENTRADA.mp4 SALIDA.mp4 [--workdir DIR] [--no-trim] [--seed N]

Pasos:
 1. Normaliza a 9:16 (recorte centrado), 720x1280, 30 fps.
 2. Transcribe palabra por palabra (faster-whisper).
 3. Recorta silencios: ningún hueco entre palabras mayor de MAX_GAP; la voz empieza en 0.00 s
    y el video termina END_PAD s después de la última palabra.
 4. Subtítulo de una palabra (Bangers, MAYÚSCULAS, colores rotando, contorno + sombra,
    entrada de 0.10 s con desenfoque), centrado al 57 % del alto.
 5. Transición zoom + desenfoque de 0.23 s al terminar la frase gancho.
 6. Audio comprimido y normalizado a -14 LUFS. Exporta H.264 + AAC.
"""
import argparse, json, os, random, subprocess, wave
import numpy as np

# ---------- REGLAS FIJAS (medidas en ref4, 720x1280) ----------
W, H, FPS = 720, 1280, 30
MAX_GAP = 0.35          # s, hueco máximo entre palabras (ref4: 0.40 máx)
WORD_PAD = 0.06         # s, margen alrededor de cada palabra al recortar
END_PAD = 0.90          # s tras la última palabra (ref4: 0.96)
SUB_Y = 0.566           # ancla \pos calibrada: relleno queda en y 713-753 como ref4
FONT_SIZE = 100         # calibrado: mayúsculas de 40 px (ref4: 39 px) a 1280 de alto
SCALE_X = 97            # ancho calibrado (RENTABLES: 204 px vs 205 px en ref4)
OUTLINE_PX = 6          # contorno negro
SHADOW_PX = 3           # sombra abajo-derecha
ENTRY_MS = 100          # animación de entrada (3 fotogramas)
COLORS = [("FFFFFF", 46), ("2EFFE8", 18), ("F5FF36", 16), ("5CFF2B", 12)]  # HEX, peso medido
TRANS_DUR = 0.23        # transición tras el gancho
TARGET_LUFS = -14
FONT = "Bangers"
FONT_DIR = os.path.join(os.path.dirname(__file__), "..", "assets", "fonts")


def run(cmd):
    subprocess.run(cmd, check=True)


def probe_dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))


def transcribe(wav, model="small"):
    from faster_whisper import WhisperModel
    m = WhisperModel(model, device="cpu", compute_type="int8")
    w = wave.open(wav)
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    segs, info = m.transcribe(a, word_timestamps=True)
    words = []
    for s in segs:
        for x in s.words:
            words.append({"w": x.word.strip(), "s": float(x.start), "e": float(x.end)})
    return words, info.language


def keep_ranges(words, dur):
    """Tramos a conservar: palabras con margen, uniendo huecos y limitando los silencios."""
    rs = []
    for x in words:
        s, e = max(0, x["s"] - WORD_PAD), min(dur, x["e"] + WORD_PAD)
        if rs and s - rs[-1][1] <= MAX_GAP:
            rs[-1][1] = max(rs[-1][1], e)
        else:
            rs.append([s, e])
    rs[0][0] = max(0, words[0]["s"] - 0.02)       # voz desde 0.00 s
    rs[-1][1] = min(dur, words[-1]["e"] + END_PAD)  # final con margen
    return rs


def remap(t, rs):
    acc = 0.0
    for s, e in rs:
        if t <= e:
            return acc + max(0.0, t - s)
        acc += e - s
    return acc


def ass_time(t):
    t = max(0, t)
    return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"


def bgr(hexrgb):
    return f"&H00{hexrgb[4:6]}{hexrgb[2:4]}{hexrgb[0:2]}&"


def write_ass(words, path, seed=7):
    rnd = random.Random(seed)
    size = FONT_SIZE
    y = round(H * SUB_Y)
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: W,{FONT},{size},&H00FFFFFF&,&H00FFFFFF&,&H00000000&,&H00000000&,0,0,0,0,{SCALE_X},100,1,0,1,{OUTLINE_PX},{SHADOW_PX},5,20,20,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = []
    palette, weights = zip(*COLORS)
    for i, x in enumerate(words):
        txt = x["w"].upper().strip(".,;:¿?¡!\"'")
        if not txt:
            continue
        start = x["s"]
        end = words[i + 1]["s"] if i + 1 < len(words) else x["e"] + 0.3
        end = min(end, x["e"] + 0.6)  # en silencios largos no se queda colgado
        col = rnd.choices(palette, weights)[0]
        anim = (f"{{\\pos({W//2},{y})\\c{bgr(col)}\\blur6\\fscx{SCALE_X+15}\\fscy96"
                f"\\t(0,{ENTRY_MS},\\blur0\\fscx{SCALE_X}\\fscy100)}}")
        lines.append(f"Dialogue: 0,{ass_time(start)},{ass_time(end)},W,,0,0,0,,{anim}{txt}")
    open(path, "w").write(head + "\n".join(lines) + "\n")


def hook_end(words):
    for x in words:
        if x["w"].endswith((".", "!", "?")):
            return x["e"]
    return words[min(len(words) - 1, 10)]["e"]


def nearest_cut(video, t, win=1.0):
    from scenedetect import detect, AdaptiveDetector
    cuts = [c[0].seconds for c in detect(video, AdaptiveDetector(adaptive_threshold=2.5, min_scene_len=4))[1:]]
    near = [c for c in cuts if abs(c - t) <= win]
    return min(near, key=lambda c: abs(c - t)) if near else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp"); ap.add_argument("out")
    ap.add_argument("--workdir", default=None)
    ap.add_argument("--no-trim", action="store_true")
    ap.add_argument("--no-transition", action="store_true")
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--model", default="small")
    ap.add_argument("--target-wps", type=float, default=3.1, help="velocidad de voz objetivo (ref4: 3.1); 0 = no acelerar")
    ap.add_argument("--max-speed", type=float, default=1.15)
    a = ap.parse_args()
    wd = a.workdir or os.path.splitext(a.out)[0] + "_work"
    os.makedirs(wd, exist_ok=True)

    # 1. 9:16, 720x1280, 30 fps
    norm = f"{wd}/norm.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-i", a.inp, "-vf",
         f"scale='if(gt(a,{W}/{H}),-2,{W})':'if(gt(a,{W}/{H}),{H},-2)',crop={W}:{H},setsar=1,fps={FPS}",
         "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", norm])
    run(["ffmpeg", "-v", "error", "-y", "-i", norm, "-vn", "-ac", "1", "-ar", "16000", f"{wd}/a.wav"])

    # 2. transcripción
    words, lang = transcribe(f"{wd}/a.wav", a.model)
    dur = probe_dur(norm)

    # 3. recorte de silencios
    if a.no_trim:
        rs = [[0.0, dur]]
    else:
        rs = keep_ranges(words, dur)
    parts = "".join(
        f"[0:v]trim={s:.3f}:{e:.3f},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS[a{i}];"
        for i, (s, e) in enumerate(rs))
    cat = "".join(f"[v{i}][a{i}]" for i in range(len(rs))) + f"concat=n={len(rs)}:v=1:a=1[v][a]"
    cut = f"{wd}/cut.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-i", norm, "-filter_complex", parts + cat, "-map", "[v]", "-map", "[a]",
         "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", "-c:a", "aac", "-b:a", "192k", cut])
    for x in words:
        x["s"], x["e"] = remap(x["s"], rs), remap(x["e"], rs)
    wps = len(words) / max(0.1, words[-1]["e"] - words[0]["s"])
    speed = 1.0
    if a.target_wps and wps < a.target_wps:
        speed = round(min(a.max_speed, a.target_wps / wps), 3)
    if speed > 1.0:
        fast = f"{wd}/fast.mp4"
        run(["ffmpeg", "-v", "error", "-y", "-i", cut, "-filter_complex",
             f"[0:v]setpts=PTS/{speed},fps={FPS}[v];[0:a]atempo={speed}[a]", "-map", "[v]", "-map", "[a]",
             "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", "-c:a", "aac", "-b:a", "192k", fast])
        cut = fast
        for x in words:
            x["s"], x["e"] = x["s"] / speed, x["e"] / speed
    json.dump({"lang": lang, "ranges": rs, "words": words}, open(f"{wd}/words.json", "w"), ensure_ascii=False, indent=0)

    # 4. subtítulos
    ass = f"{wd}/subs.ass"
    write_ass(words, ass, a.seed)

    # 5. transición del gancho + subtítulos, 6. audio
    T = hook_end(words)
    T = nearest_cut(cut, T) or T
    t0, t1 = T - TRANS_DUR / 2, T + TRANS_DUR / 2
    if a.no_transition:
        vf = f"[0:v]null[base];"
    else:
        # zoom que crece de 1.0 a 1.35 con desenfoque de movimiento dentro de la ventana
        # zoom que crece 1.0 -> 1.6 con desenfoque fuerte y estela vertical (ref4: 3.30 s, 7 fotogramas)
        D = TRANS_DUR
        vf = (f"[0:v]split[m][z];"
              f"[z]trim={t0:.3f}:{t1:.3f},setpts=PTS-STARTPTS,"
              f"zoompan=z='1+0.4*sin(PI*(in+0.5)/{round(D*FPS)})':d=1:x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':s={W}x{H}:fps={FPS},"
              f"avgblur=sizeX=4:sizeY=60,tmix=frames=2,"
              f"setpts=PTS+{t0:.3f}/TB[zb];"
              f"[m][zb]overlay=enable='between(t,{t0:.3f},{t1:.3f})':eof_action=pass[base];")
    fontdir = os.path.abspath(FONT_DIR)
    vf += f"[base]ass={ass}:fontsdir={fontdir}[vo]"
    af = f"loudnorm=I={TARGET_LUFS}:TP=-1.0:LRA=4"
    run(["ffmpeg", "-v", "error", "-y", "-i", cut, "-filter_complex", vf, "-map", "[vo]", "-map", "0:a",
         "-af", af, "-r", str(FPS), "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-movflags", "+faststart", a.out])
    print(json.dumps({"out": a.out, "lang": lang, "words": len(words), "kept_ranges": len(rs),
                      "dur_in": round(dur, 2), "dur_out": round(probe_dur(a.out), 2), "hook_end": round(T, 2), "speed": speed}))


if __name__ == "__main__":
    main()
