import cv2,numpy as np
def gam(a,night,tgt=None):
    L=a@np.array([.114,.587,.299],np.float32); m=float(np.median(L)*.5+L.mean()*.5); t=tgt or (.24 if night else .47); return np.clip(np.log(t)/np.log(max(m,.02)),.68,1.12)
def grade(src,dst,night,tgt=None,q=86):
    a=cv2.imread(src).astype(np.float32)/255; a=tono(a,gam(a,night,tgt)); a+=np.random.RandomState(1).normal(0,.0055,(*a.shape[:2],1)).astype(np.float32); cv2.imwrite(dst,(np.clip(a,0,1)*255+.5).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,q])
def tono(a,g):
    a=a**g
    b=np.clip(a-.72,0,1)*1.6; s=cv2.resize(b,(300,120),interpolation=cv2.INTER_AREA); s=cv2.GaussianBlur(s,(0,0),7); a=1-(1-a)*(1-cv2.resize(s,(a.shape[1],a.shape[0]))*.55)
    a=a*(1-.16)+.16*(a*a*(3-2*a)); L=(a@np.array([.114,.587,.299],np.float32))[...,None]; a=L+(a-L)*1.13
    u=cv2.GaussianBlur(a,(0,0),1.1); a=a+(a-u)*.45
    h,w=a.shape[:2]; y,x=np.mgrid[0:h,0:w].astype(np.float32); v=1-.20*np.clip(((x/w-.5)*1.7)**2+((y/h-.5)*1.5)**2-.18,0,1); a*=v[...,None]
    return np.clip(a,0,1)
