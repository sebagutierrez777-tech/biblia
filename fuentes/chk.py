# chk.py gu_X.txt … : valida nombres, capítulos y citas sin abrir Blender
import re,sys,json; sys.path.insert(0,'/home/claude/b3'); import mapa
s=open('guion.py').read(); ns={}
exec(s[s.index("ROL={"):s.index("BAJO=")],ns); COS=set(re.findall(r"n=='([\wáéíóúñ]+)'",s[s.index('def cosa('):s.index('def pozo_(')])); SETS={'sinai','cerro','gloria'}|set(re.findall(r"n=='([\wáéíóúñ]+)'",s[s.index('def SET('):s.index('# ---------------- utilería')])); MB=json.load(open('../site/meta.json'))['books']; e=0
for f in [q for q in sys.argv[1:] if q!='-v']:
    C={}
    for l in open(f):
        if not l.strip(): continue
        a=[q.strip() for q in l.split('|')]; b,c=a[0].split()
        def mal(x):
            global e; e+=1; print('!!',a[0],x)
        if len(a)!=7: mal('campos %d'%len(a)); continue
        C.setdefault(b,[]).append(int(c))
        if a[1].split()[0] not in SETS: mal('set '+a[1])
        for q in a[2].split():
            r,_,p=q.rstrip('!').split('@')[0].partition(':')
            if r not in ns['ROL']: mal('rol '+r)
            elif p and p not in ns['POS'] and p not in('x','lanza','escudo','baston'): mal('pose '+p)
        if '!' not in a[2]: mal('sin principal')
        for q in a[3].split():
            if q.split('@')[0] not in COS: mal('cosa '+q)
        for q in a[6].split(';'):
            w,r=q.strip().rsplit(' ',1); m=re.match(r'(\d+):(\d+)',r)
            if not m or int(m[1])!=int(c) or not mapa.g(b,int(m[1]),int(m[2])): mal('cita '+q)
            elif len(sys.argv)<9: print(w,r,mapa.g(b,int(m[1]),int(m[2])).replace('\n',' ')[:70]) if '-v' in sys.argv else None
    for b,L in C.items():
        j=json.load(open(f'../site/estudio/{b}.json')); N=len(MB[j['libro']][1]); ini={p['d'][0] for p in j['per']}; print(f,b,len(L),'falta',[c for c in range(1,N+1) if c not in ini and c not in L],'sobra',[c for c in L if c in ini or L.count(c)>1])
print('errores',e)
