# tapamp4.py claves…: si la portada (webp) no corresponde al primer cuadro del video, la rehace desde el video
import sys,cv2,os,numpy as np
n=[]
for k in dict.fromkeys(sys.argv[1:]):
    for m in 'dn':
        f=f'web/img/esc/{k}-{m}.mp4'; w=f'web/img/esc/{k}-{m}.webp'; r,a=cv2.VideoCapture(f).read()
        if not r: print('sin video',k,m); continue
        b=cv2.imread(w) if os.path.exists(w) else None
        if b is not None: b=cv2.resize(b,(a.shape[1],a.shape[0])); d=cv2.blur(cv2.absdiff(a,b),(25,25)).max()
        if b is None or d>28: cv2.imwrite(w,a,[cv2.IMWRITE_WEBP_QUALITY,84]); n.append(f'{k}-{m}')
print('portadas rehechas',len(n),n[:60])
