# ligero.py claves…: aliviana los videos ya bajados (crf 32) y quita el filo negro de los bordes; marca fin/<k>.<m>.l
import sys,os,cv2,numpy as np,subprocess
from concurrent.futures import ThreadPoolExecutor
W='web/img/esc/'
def filo(k,m):
    c=cv2.VideoCapture(f'{W}{k}-{m}.mp4'); p=cv2.imread(f'out/{k}_{m}.png'); p=cv2.resize(p,(1200,480),interpolation=3).max(2).astype(int); n=0
    for t in (5,150):
        c.set(1,t); r,a=c.read()
        if not r: continue
        a=a.max(2).astype(int); d=(a<16)&(p-a>32)
        for q in (d[:,:3],d[:,-3:],d[-4:],d[:2]): n=max(n,int(q.sum()))
    return n>14
def uno(q):
    k,m=q; f=f'{W}{k}-{m}.mp4'; F=f'fin/{k}.{m}.l'
    if os.path.exists(F) and os.path.getmtime(F)>=os.path.getmtime(f): return ''
    if os.path.getsize(f)<20000: os.path.exists(f'fin/{k}.{m}.a') and os.remove(f'fin/{k}.{m}.a'); return 'VACIO:'+k+'-'+m
    b=filo(k,m); t=f'/tmp/lgz/{k}_{m}.mp4'; vf=['-vf','crop=1180:472:10:2,scale=1200:480:flags=lanczos'] if b else []
    r=subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,*vf,'-c:v','libx264','-preset','slow','-tune','animation','-crf','32','-pix_fmt','yuv420p','-movflags','+faststart','-an',t])
    if r.returncode or not os.path.exists(t) or os.path.getsize(t)<20000: return 'ERROR:'+k+'-'+m
    if b or os.path.getsize(t)<.85*os.path.getsize(f): os.replace(t,f)
    else: os.remove(t)
    w=f'{W}{k}-{m}.webp'
    if b and os.path.exists(w): a=cv2.imread(w); h,x=a.shape[:2]; a=cv2.resize(a[int(h*2/480):int(h*474/480),int(x*10/1200):int(x*1190/1200)],(x,h),interpolation=cv2.INTER_CUBIC); cv2.imwrite(w,a,[cv2.IMWRITE_WEBP_QUALITY,84])
    open(F,'w'); return f'{k}-{m}' if b else ''
L=[(k,m) for k in dict.fromkeys(sys.argv[1:]) for m in 'dn' if os.path.exists(f'fin/{k}.{m}.a')]
with ThreadPoolExecutor(2) as e: B=[b for b in e.map(uno,L) if b]
print('listos',len(L),'con filo',len(B),B[:12])
