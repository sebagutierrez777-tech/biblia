import cv2,json,re,numpy as np,os
from PIL import Image,ImageDraw,ImageFont
from concurrent.futures import ProcessPoolExecutor
N='/tmp/n8/'; K=json.load(open('/tmp/buenas.json')); W,H=262,105; R=14; ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',11)
E=json.loads(open('/home/claude/b3/escenas.js').read()[len('window.ESCENAS='):].rstrip().rstrip(';'))
def fr(p,q):
    c=cv2.VideoCapture(p); n=int(c.get(7)); c.set(1,int(q*(n-1))); ok,f=c.read()
    return Image.fromarray(cv2.cvtColor(cv2.resize(f,(W,H),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB))
def h(j):
    im=Image.new('RGB',(6*W+6,R*(H+14)),'white'); d=ImageDraw.Draw(im)
    for i,k in enumerate(K[j*2*R:(j+1)*2*R]):
        x0=(i%2)*(3*W+6); y=i//2*(H+14)
        for x,(m,q) in enumerate((('d',0),('d',.5),('n',.5))): im.paste(fr(f'{N}{k}-{m}.mp4',q),(x0+x*W,y+14))
        t=(re.search('aria-label="([^"]*)"',E.get(k,'')) or [0,'?'])[1]; d.text((x0+2,y),f'{k} | {t[:105]}',fill='#900',font=ft)
    im.save(f'/tmp/hj/h{j:02}.jpg',quality=88)
if __name__=='__main__': n=-(-len(K)//(2*R)); list(ProcessPoolExecutor(2).map(h,range(n))); print(n,len(K))
