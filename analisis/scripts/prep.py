import sys, os, json, subprocess
from scenedetect import detect, ContentDetector, AdaptiveDetector
vid = sys.argv[1]; out = sys.argv[2]
os.makedirs(out+"/frames_1s", exist_ok=True); os.makedirs(out+"/frames_cuts", exist_ok=True)
scenes = detect(vid, AdaptiveDetector(adaptive_threshold=2.5, min_scene_len=4))
cuts = [s[0].get_seconds() for s in scenes[1:]]
dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",vid]))
bounds=[0]+cuts+[dur]; shots=[round(bounds[i+1]-bounds[i],3) for i in range(len(bounds)-1)]
subprocess.run(["ffmpeg","-v","error","-y","-i",vid,"-vf","fps=1","-q:v","3",out+"/frames_1s/s%03d.jpg"])
for c in cuts:
    subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{c+0.05:.3f}","-i",vid,"-frames:v","1","-q:v","3",f"{out}/frames_cuts/cut_{c:07.3f}.jpg"])
subprocess.run(["ffmpeg","-v","error","-y","-i",vid,"-vn","-ac","1","-ar","16000",out+"/audio.wav"])
json.dump({"duration":dur,"cuts":cuts,"shots":shots},open(out+"/cuts.json","w"),indent=1)
print(vid, "cuts:",len(cuts),"avg shot:",round(dur/len(shots),2), "shots:",shots)
