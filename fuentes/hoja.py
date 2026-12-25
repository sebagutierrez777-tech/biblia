# hoja.py desde n [m] : hoja de contacto de las escenas por capítulo ya bajadas, en orden de guion → /tmp/pg/h.jpg
import glob,re,os,sys
from PIL import Image,ImageDraw
K=[]
for f in sorted(glob.glob('gu_*.txt')):
    for l in open(f):
        if '|' in l: b,c=l.split('|')[0].split(); k=re.sub(r'\W','',b)[:5]+c+'c'; K+=[k] if os.path.exists(f'fin/{k}.d.a') and os.path.exists(f'fin/{k}.n.a') else []
print(len(K)); V='/tmp/vistos.txt'; ya=set(open(V).read().split()) if os.path.exists(V) else set(); K=[k for k in K if k not in ya][:int(sys.argv[1])]; W,H=500,200
im=Image.new('RGB',(W*4,H*((len(K)+3)//4))); d=ImageDraw.Draw(im)
for i,k in enumerate(K):
    a=Image.open(f'out/{k}_{"dn"[i%2]}.png').convert('RGB').resize((W-4,H-4)); im.paste(a,(i%4*W,i//4*H)); d.text((i%4*W+5,i//4*H+4),k,fill=(255,60,60))
im.save('/tmp/pg/h.jpg',quality=86); open(V,'a').write('\n'.join(K)+'\n'); print(len(K))
