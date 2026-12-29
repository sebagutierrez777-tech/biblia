import cv2,json,os,numpy as np
from concurrent.futures import ProcessPoolExecutor
K=json.load(open('/tmp/buenas.json'))
def g(p,q):
    c=cv2.VideoCapture(p);c.set(1,int(c.get(7)*q));o,x=c.read();return cv2.GaussianBlur(cv2.resize(x,(390,156)),(0,0),2).astype(int) if o else None
def f(k):
    B='/home/claude/biblia-escenas/public/img/esc/'
    if not os.path.exists(B+k+'-d.mp4'): B='/home/claude/site/img/esc/'
    if not os.path.exists(B+k+'-d.mp4'): return k,-1
    n=g(f'/tmp/n8/{k}-d.mp4',0); 
    return k,round(min(float((np.abs(n-g(B+k+'-d.mp4',q)).max(2)>35).mean()*100) for q in (0,.5)),1)
if __name__=='__main__':
    R=sorted(ProcessPoolExecutor(2).map(f,K),key=lambda x:-x[1]); print(R[:70]); print('sin actual',[k for k,v in R if v<0]); v=[x for _,x in R]; print(np.percentile(v,[50,75,90,95]))
