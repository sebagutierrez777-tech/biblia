# lazo.py: suaviza la vuelta al comienzo: los últimos 12 cuadros se funden hacia los previos al primero
import cv2,sys,subprocess,numpy as np,json
for f in sys.argv[2:]:
    c=cv2.VideoCapture(f); fps=c.get(5); F=[]
    while True:
        o,q=c.read()
        if not o: break
        F.append(q)
    n=len(F); K=14; h,w=F[0].shape[:2]
    out=[x for x in F]
    for i in range(K): a=(i+1)/(K+1); a=a*a*(3-2*a); out[n-K+i]=cv2.addWeighted(F[n-K+i],1-a,F[0],a,0)
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r',str(fps),'-i','-']+sys.argv[1].split()+[f.replace('.mp4','.x.mp4')],stdin=subprocess.PIPE)
    [p.stdin.write(x.tobytes()) for x in out]; p.stdin.close(); print(f,p.wait(),n,fps)
