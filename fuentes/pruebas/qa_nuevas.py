import cv2,os,sys,json,numpy as np
from concurrent.futures import ProcessPoolExecutor
N='/tmp/nsc/'; V='/home/claude/site/img/esc/'
def med(p):
    c=cv2.VideoCapture(p); fps=c.get(5); F=[]
    while True:
        o,f=c.read()
        if not o: break
        F.append(cv2.cvtColor(cv2.resize(f,(320,int(320*f.shape[0]/f.shape[1])),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)); wh=(f.shape[1],f.shape[0])
    if len(F)<2: return None
    d=[float(cv2.absdiff(a,b).mean()) for a,b in zip(F,F[1:])]; L=[float(f.mean()) for f in F]
    s=np.zeros_like(F[0]); [np.maximum(s,cv2.absdiff(f,F[0]),out=s) for f in F[::4]]
    return dict(n=len(F),fps=round(fps,1),wh=wh,mov=round(float(np.mean(d)),3),pico=round(max(d)/(np.median(d)+.05),1),costura=round(float(cv2.absdiff(F[-1],F[0]).mean())/(np.median(d)+.05),1),luz=round(np.mean(L),1),varluz=round(max(L)-min(L),1),area=round(float((s>18).mean())*100,1),kb=os.path.getsize(p)//1024)
def f(k):
    r=dict(k=k)
    for m in 'dn':
        r[m]=med(N+f'{k}-{m}.mp4'); q=V+f'{k}-{m}.mp4'; r['v'+m]=med(q) if os.path.exists(q) else None
        a=cv2.imread(N+f'{k}-{m}.webp'); b=cv2.imread(V+f'{k}-{m}.webp') if os.path.exists(V+f'{k}-{m}.webp') else None
        r['w'+m]=None if a is None else (a.shape[1],a.shape[0]); r['dif'+m]=None if a is None or b is None else round(float(cv2.absdiff(cv2.resize(a,(320,128)),cv2.resize(b,(320,128))).mean()),1)
    return r
if __name__=='__main__':
    cv2.setNumThreads(1); K=sorted({x.rsplit('-',1)[0] for x in os.listdir(N)}); R=list(ProcessPoolExecutor(os.cpu_count()).map(f,K,chunksize=4)); json.dump(R,open('/tmp/qa.json','w')); print(len(R))
