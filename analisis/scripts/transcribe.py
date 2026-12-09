import sys, json, wave, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel(sys.argv[2] if len(sys.argv)>2 else "small", device="cpu", compute_type="int8")
for d in sys.argv[1].split(","):
    w_=wave.open(f"{d}/audio.wav"); aud=np.frombuffer(w_.readframes(w_.getnframes()),np.int16).astype(np.float32)/32768
    segs, info = m.transcribe(aud, word_timestamps=True, vad_filter=False)
    words=[]; lines=[]
    for s in segs:
        lines.append(f"[{s.start:6.2f}-{s.end:6.2f}] {s.text.strip()}")
        for w in s.words: words.append({"w":w.word.strip(),"s":round(w.start,2),"e":round(w.end,2),"p":round(w.probability,2)})
    json.dump({"lang":info.language,"words":words},open(f"{d}/words.json","w"),ensure_ascii=False,indent=0)
    open(f"{d}/transcript.txt","w").write("\n".join(lines))
    print(d, info.language, len(words), flush=True)
