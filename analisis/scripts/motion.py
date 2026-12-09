import cv2, json, sys, numpy as np
vid=sys.argv[1]; cuts=json.load(open(sys.argv[2]))
cap=cv2.VideoCapture(vid); fps=cap.get(5); n=int(cap.get(7))
b=[0]+cuts["cuts"]+[cuts["duration"]]
orb=cv2.ORB_create(2000); bf=cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True)
def frame(t):
    cap.set(1,min(n-1,int(t*fps))); ok,f=cap.read(); return cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)
out=[]
for i in range(len(b)-1):
    t0,t1=b[i]+0.07,b[i+1]-0.1
    if t1-t0<0.15: out.append((round(b[i],2),round(b[i+1]-b[i],2),"short")); continue
    a,c=frame(t0),frame(t1)
    k1,d1=orb.detectAndCompute(a,None); k2,d2=orb.detectAndCompute(c,None)
    try:
        m=sorted(bf.match(d1,d2),key=lambda x:x.distance)[:300]
        p1=np.float32([k1[x.queryIdx].pt for x in m]); p2=np.float32([k2[x.trainIdx].pt for x in m])
        M,_=cv2.estimateAffinePartial2D(p1,p2,method=cv2.RANSAC)
        s=np.hypot(M[0,0],M[1,0]); out.append((round(b[i],2),round(b[i+1]-b[i],2),f"scale {s:.3f} ({(s-1)/(t1-t0)*100:+.1f}%/s) dx {M[0,2]:.0f} dy {M[1,2]:.0f}"))
    except Exception as e: out.append((round(b[i],2),round(b[i+1]-b[i],2),"n/a"))
for o in out: print(*o)
