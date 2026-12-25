# ctx.py archivo: agrega «contexto propio» y referencias a estudios que ya existen. Línea: libro c:v-v | título del contexto | contexto | refs
import sys,collections
N=collections.defaultdict(dict)
for l in open(sys.argv[1],encoding='utf-8'):
    if '|' in l: a=[x.strip() for x in l.split('|')]; b,r=a[0].split(' ',1); N[b][r]=a[1:]
for b,D in N.items():
    f=f'es/{b}.txt'; L=open(f,encoding='utf-8').read().rstrip('\n').split('\n'); u=set()
    for i,l in enumerate(L):
        a=[x.strip() for x in l.split('|')]
        if a[0] in D: L[i]=' | '.join(a[:4]+D[a[0]]); u.add(a[0])
    for r in D:
        if r not in u: print('NO ESTÁ',b,r)
    open(f,'w',encoding='utf-8').write('\n'.join(L)+'\n')
print(' '.join(N))
