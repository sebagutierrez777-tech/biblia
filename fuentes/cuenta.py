import json,glob,os
K=set(f.rsplit('-',1)[0] for f in os.listdir('/home/claude/site/img/esc')); n=t=ft=0; F=[]
for f in glob.glob('/home/claude/site/estudio/*.json'):
    d=json.load(open(f))
    if isinstance(d,dict) and 'per' in d:
        for i,p in enumerate(d['per']):
            l=p.get('l') or {}; k=l.get('i') or ''; t+=1
            if l.get('f'): ft+=1; continue
            q=k in K and k!='pan' or k=='pan3d'
            n+=q
            if not q: F.append((os.path.basename(f)[:-5],i,p['t']))
print('escenas',len(K),'pasajes 3D',n,'fotos',ft,'total',t,'faltan',len(F)); 
import sys
if len(sys.argv)>1: print(F)
