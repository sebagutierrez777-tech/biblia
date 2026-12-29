import cv2,sys,os,numpy as np
from PIL import Image,ImageDraw
K=sys.argv[2:];W,H=500,200;im=Image.new('RGB',(2*W,len(K)*(H+12)),'white');d=ImageDraw.Draw(im)
def f(p):
    if not os.path.exists(p): return None
    c=cv2.VideoCapture(p);c.set(1,int(c.get(7)*.4));o,x=c.read();return Image.fromarray(cv2.cvtColor(cv2.resize(x,(W,H)),4)) if o else None
for i,k in enumerate(K):
    d.text((3,i*(H+12)),k+'   HOY | NUEVA',fill='red')
    for x,D in enumerate(('/home/claude/biblia-escenas/public/img/esc/','/tmp/n8/')):
        a=f(f'{D}{k}-d.mp4') or f(f'/home/claude/biblia-escenas/public/img/esc/{k}-d.mp4')
        if a: im.paste(a,(x*W,i*(H+12)+12))
im.save(sys.argv[1],quality=85)
