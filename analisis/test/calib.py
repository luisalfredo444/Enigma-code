import sys, subprocess, numpy as np
from PIL import Image
sys.path.insert(0,"scripts"); import edit_ref4 as E
size=float(sys.argv[1]); fax=sys.argv[2]; bord=sys.argv[3]
open("test/cal.ass","w").write(f"""[Script Info]
PlayResX: 720
PlayResY: 1280
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: W,Bangers,{size},&H0036FFF5&,&H00FFFFFF&,&H00000000&,&H00000000&,0,0,0,0,100,100,1,0,1,{bord},3,5,20,20,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.00,0:00:05.00,W,,0,0,0,,{{\\pos(360,725)\\fscx97\\fax{fax}}}RENTABLES
""")
subprocess.run(["ffmpeg","-v","error","-y","-f","lavfi","-i","color=c=0x404040:s=720x1280","-vf","ass=test/cal.ass:fontsdir=assets/fonts","-frames:v","1","test/cal.png"],check=True)
def box(p):
    a=np.asarray(Image.open(p).convert("RGB")).astype(int)[600:880]
    m=(a[...,0]>200)&(a[...,1]>215)&(a[...,2]<120)
    r=np.where(m.sum(1)>2)[0]; c=np.where(m.sum(0)>2)[0]
    return (r.min()+600,r.max()+600,r.max()-r.min(),c.min(),c.max(),c.max()-c.min())
print("ref ",box("out/ref4/frames_1s/s002.jpg")); print("mine",box("test/cal.png"))
