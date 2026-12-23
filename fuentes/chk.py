import cv2,numpy as np,sys
K=sys.argv[1].split(',')
R=[]
for k in K:
    r=[]
    for m,f in (('d',30),('n',72)):
        c=cv2.VideoCapture(f'web/img/esc/{k}-{m}.mp4'); c.set(cv2.CAP_PROP_POS_FRAMES,f); _,a=c.read(); r.append(cv2.resize(a,(1000,400),interpolation=cv2.INTER_AREA))
    R.append(np.hstack(r))
cv2.imwrite('v.png',np.vstack(R))
