# mete.py archivo : reemplaza en es/libro.txt los estudios largos por los nuevos («libro c:v-v | …»)
import sys,re,collections
R=lambda s:(lambda m:(int(m[1]),int(m[2]),int(m[3] or m[1]),int(m[4])))(re.match(r'(\d+):(\d+)-(?:(\d+):)?(\d+)$',s))
N=collections.defaultdict(list)
for l in open(sys.argv[1],encoding='utf-8'):
    if '|' in l: b,_,r=l.partition(' '); N[b].append(r.strip())
import os
for b,ns in N.items():
    f=f'es/{b}.txt'; old=[l.rstrip('\n') for l in open(f,encoding='utf-8')] if os.path.exists(f) else []; ran=[R(n.split('|')[0].strip()) for n in ns]; o=[]
    for l in old:
        if '|' in l:
            a=R(l.split('|')[0].strip())
            if any((n[0],n[1])<=(a[2],a[3]) and (a[0],a[1])<=(n[2],n[3]) for n in ran): print('sale',b,l.split('|')[0]); continue
            o.append(l)
    o+=ns; o.sort(key=lambda l:R(l.split('|')[0].strip())[:2]); open(f,'w',encoding='utf-8').write('\n'.join(o)+'\n')
print(' '.join(N))
