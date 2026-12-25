# recorta y comprime los sprites de los juegos nuevos a la app
from PIL import Image,ImageEnhance
import numpy as np
O='/tmp/pv/s/'; D='/home/claude/site/img/jg/'
def rec(n,h,out=None,f=None):
    m=Image.open(O+n+'.png').convert('RGBA'); m=m.crop(m.getchannel('A').point(lambda v:255 if v>10 else 0).getbbox()); m=f(m) if f else m
    if m.height>h: m=m.resize((round(m.width*h/m.height),h),3)
    m.save(D+(out or n)+'.webp',quality=86,method=6); return m.size
def cod(m):
    a=np.asarray(m).astype(float); l=a[...,:3].mean(2,keepdims=True)/255; r=np.random.RandomState(1); y=np.linspace(0,1,a.shape[0])[:,None,None]; mot=(np.sin(np.arange(a.shape[1])[None,:,None]*.55+np.arange(a.shape[0])[:,None,None]*.9)>.55)*.22
    a[...,:3]=np.clip(l**1.1*np.array([176,124,74])*(1.25-mot),0,255); return Image.fromarray(a.astype('uint8'),'RGBA')
for n,h in (('mana',96),('manam',100),('canasto0',220),('canasto1',220),('canasto2',220),('redp',250),('barcaf0',330),('barcaf1',330),('boc0',130),('boc1',130),('boc2',130),('boc3',130)): print(n,rec(n,h))
print(rec('codorniz',110,None,cod))
for c in 'ab':
    F=[Image.open(O+f'co_{c}{i}.png').convert('RGBA') for i in range(5)]; W=Image.new('RGBA',(5*230,220))
    for i,m in enumerate(F): W.paste(m.resize((230,220),3),(230*i,0))
    W.save(D+f'corre_{c}.webp',quality=86,method=6)
m=Image.open(O+'estadio.png').convert('RGB'); m=m.resize((1200,512),3); m.save(D+'f_estadio.webp',quality=80,method=6)
