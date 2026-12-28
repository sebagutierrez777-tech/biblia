import cv2,os,json,re,numpy as np
from PIL import Image,ImageDraw,ImageFont
from concurrent.futures import ProcessPoolExecutor
N='/tmp/nsc/'; V='/home/claude/site/img/esc/'; K=[r['k'] for r in json.load(open('/tmp/qa.json'))]; W,H=310,124; ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',12); R=13
E=json.loads(open('/home/claude/b3/escenas.js').read()[len('window.ESCENAS='):].rstrip().rstrip(';'))
def fr(p,qs):
    c=cv2.VideoCapture(p); n=int(c.get(7)); o=[]
    for q in qs: c.set(1,min(n-1,int(q*(n-1)))); ok,f=c.read(); o.append(cv2.cvtColor(cv2.resize(f,(W,H),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB) if ok else np.zeros((H,W,3),np.uint8))
    return o
def h(j):
    im=Image.new('RGB',(5*W,R*(H+15)),'white'); d=ImageDraw.Draw(im)
    for i,k in enumerate(K[j*R:(j+1)*R]):
        y=i*(H+15); a=cv2.imread(V+k+'-d.webp'); a=np.zeros((H,W,3),np.uint8) if a is None else cv2.cvtColor(cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB)
        for x,f in enumerate([a]+fr(N+k+'-d.mp4',(0,.5,1))+fr(N+k+'-n.mp4',(.5,))): im.paste(Image.fromarray(f),(x*W,y+15))
        t=(re.search('aria-label="([^"]*)"',E.get(k,'')) or [0,'?'])[1]; d.text((3,y),f'{j*R+i} {k} | {t[:150]}',fill='#900',font=ft)
    im.save(f'/tmp/hj/h{j:02}.jpg',quality=80)
if __name__=='__main__': n=-(-len(K)//R); list(ProcessPoolExecutor(2).map(h,range(n))); print(n)
