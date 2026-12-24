import re,sys,mapa
from auto import dltxt
s=open('guion.py').read(); ns={}; exec(s[s.index("ROL={"):s.index("BAJO=")],ns); K=[]; COS=set(re.findall(r"n=='([\wáéíóúñ]+)'",s[s.index('def cosa('):s.index('def pozo_(')]))
for l in open(sys.argv[1]):
    a=[q.strip() for q in l.split('|')]; assert len(a)==7,(a[0],len(a)); b,c=a[0].split(); c,r=c.split(':'); r0,r1=map(int,r.split('-')); K.append(re.sub(r'\W','',b)[:5]+c+'v'+str(r0)+'c')
    if a[1].split()[0] not in 'mar tempestad roca peña monte sinai cerro marsolo cueva calle puerta atrio templo palacio trono casa azotea ciudad ruinas carcel egipto santuario estrellas nubes gloria campo desierto rio trigo flores viña pasto campamento tiendas'.split(): print('!! lugar',a[0],a[1])
    for q in a[2].split():
        ro,_,po=q.rstrip('!').split('@')[0].partition(':')
        if ro not in ns['ROL'] or not (not po or po=='x' or po in ns['POS'] or po in('lanza','escudo')): print('!!',a[0],q)
    for q in a[3].split():
        if q.split('@')[0] not in COS: print('!!',a[0],q)
    if '!' not in a[2]: print('!! sin principal',a[0])
    for q in a[6].split(';'):
        w,x=q.strip().rsplit(' ',1); m=re.match(r'(\d+):(\d+)(#(\d+))?(@(\d*))?$',x); t=mapa.g(b,int(m[1]),int(m[2])); print('' if m[1]==c and r0<=int(m[2])<=r1 else 'FUERA',a[0],w,'→',dltxt(t,int(m[4] or m[6] or 1),int(bool(m[5]))))
open('/tmp/kv','w').write(' '.join(K)); print(len(K),len(set(K)))
