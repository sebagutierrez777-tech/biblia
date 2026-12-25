# arma capas y globos de las escenas del kit a partir de un módulo de datos (META, PAS, DLG)
import re,math,json,sys
from t43 import *
import re,math,json,sys,mapa
NAR=r'(?:le|les|lo|dijo|respondió|contestó|preguntó|exclamó|insistió|añadió|replicó|siguió|agregó)'
C2=lambda k,p,s=1.4:''.join(smoke(p,c[0],max(c[1],10),5,s) for c in J(k,'d')['columna'] if 0<c[0]<600)
br=lambda s:motes(20,60,560,20,130,s,'#ffae5a',(.5,1.0),(-30,40),(-60,-24),(3,6))
def corta(t):
    t=re.sub(r'[,;:…\s]+$','',t); m=re.search(r'[,;:](?=[^,;:]*$)',t); q=t[m.start()+1:] if m else ''
    if m and m.start()>=34 and (len(q)<=24 or re.search(r'(^|\s)(no|ni|nunca|nadie|ningún|ninguno|sin)(\s|$)',q,re.I)): t=t[:m.start()]
    return t+'…'
def dltxt(t,nth=1,ent=0):
    t=re.sub(r'\s+',' ',re.sub(r'^\(\d+(?:-\d+)?\)\s*','',t or '')).strip()
    if not ent:
        ms=list(re.finditer(r'«|“|"|—|–|--|\s-(?=[¿¡A-ZÁÉÍÓÚÑ])|:\s',t)); 
        if ms: t=t[ms[min(nth,len(ms))-1].end():]
        t=re.sub(r'^[\s«“"\'—–\-]+','',t)
    elif nth>1: ps=re.split(r'(?<=[.?!])\s+',t); t=' '.join(ps[nth-1:]) if len(ps)>=nth else t
    t=re.sub(r'["”»“«\']','',t); t=re.sub(r'[,;:]+$','',t).strip(); f=next((m.start() for m in re.finditer(r'[.?!](?=\s|$)',t) if m.start()>=10),-1)
    if 0<f<=92: return t[:f+1]
    if len(t)>78: c=t.rfind(' ',0,75); return corta(t[:c if c>30 else 74])
    return t
def globo(k,txt,quien=None):
    """busca dónde poner el globo sin tapar caras"""
    H=[]; 
    for m in 'dn':
        j=J(k,m); H+=[(a[0],a[1],a[2],1) for a in j.get('cab',[]) if -10<a[0]<610]+[(v[0][0],v[0][1]-a_*0,v[0][2],3.5) for n,v in j.items() for a_ in (1,) if n not in('cab','fh','fuego','humo','columna','agua','agua2','nube','columnafuego','llama','antorcha')]
    if quien: H=[(a[0],a[1],a[2],1) for m in 'dn' for a in J(k,m).get('cab',[]) if -10<a[0]<610]+[(v[0][0],v[0][1],v[0][2],60 if n in quien else 4 if int(n[1:])<40 else 1.2) for m in 'dn' for n,v in J(k,m).items() if re.fullmatch(r'p\d+',n)]
    B=None
    for w in (82,76,70,64,58,52,50,49,48,47,46,40):
        cpl=w*.60; n=math.ceil(len(txt)*1.05/cpl)
        if n>3 or w<46 and n>3: continue
        W=min(w,len(txt)/.58+6) if n==1 else w; bot=(13.5+9.7*n)*2.4
        for x in (range(1,int(99-W)+2) if quien else range(1,int(99-W)+1,3)):
            c=.25*n+abs(x-8)*.004+(82-w)*.002
            for a,b,s,p in H:
                if x*6-6<a<(x+W)*6+6 and b-s*.10<bot: c+=p*min(1.4,s/70)*min(1,(bot-b+s*.10)/12)
            if B is None or c<B[0]: B=(c,x,w)
    return 'l',f'left:{B[1]}%;top:1%;max-width:{B[2]}%',round(B[0],1)
def arma(d,s0):
    S3={}; MAP={}
    for n,(k,(tp,alt,o)) in enumerate(d.META.items()):
        p='u%x'%(s0+n); s=s0+n; dia=noc=''; df=''; g=lambda q,i=0:J(k,'d')[q][i]
        if tp=='ext': r,df=sol_(p,o.get('sx',(110,240,330,480)[n%4]),4,*o.get('ang',(58,104))); dia=(r if not o.get('sinsol') else '')+B8(s); noc=N8(s,o.get('ys',40))
        elif tp=='int': dia=mo(s,'#f6e4c0',14); noc=mo(s,'#ffcf86',14)+''.join(stars(6,a,b,22,78,5+i) for i,(a,b) in enumerate(o.get('ven',((28,112),(488,572)))))
        elif tp=='mar': r,df=sol_(p,o.get('sx',300),4); dia=r+B8(s); noc=N8(s,50)
        for q,rr in o.get('halo',()): x,y,_=g(q); h=halo(p,x,y,rr); dia+=h; noc+=h
        for q,rr in o.get('rayos',()): x,y,_=g(q); h=rays(p,x,y,rr,14,0,360,s,.022); dia+=h; noc+=h; df=df or rgrad(p+'r',x,y,rr,'#fff1c8',.34)
        if o.get('cielo'): x,y,_=g(o['cielo']); h=rays(p,x-6,-50,320,9,70,110,4,.05)+motes(14,x-50,x+50,30,170,s,'#fff2cf',(.5,1.1),(-10,10),(10,34)); dia+=h; noc+=h; df=rgrad(p+'r',x-6,-50,320,'#fff1c8',.40)
        for a in o.get('agua',()): dia+=shimmer(20,*a,4,'#f4ffff',(10,30)); noc+=shimmer(20,*a,4,'#cfe0ff',(10,30))
        for x,y in o.get('polvo',()): dia+=polvo(x,y,5,'#e0cca8'); noc+=polvo(x,y,5,'#a89070')
        if o.get('humo'): h=C2(k,p,o['humo']) if J(k,'d').get('columna') else ''.join(smoke(p,c[0],c[1],5,1.1) for c in J(k,'d').get('humo',[])); dia+=h; noc+=h
        if o.get('brasas'): noc+=br(s)
        if o.get('lluvia'): L=lluv(26,'#e6e2ea',.3,8); dia+=L; noc+=L
        esc(S3,k,p,dia,noc,alt,o.get('o','50% 60%'),df,o.get('fh',1.0),o.get('skip',()))
    for (b,i),k in d.PAS.items():
        per=json.load(open(mapa.S+b+'.json'))['per'][i]; c0=per['d'][0]; D=[]
        if (b,i) in d.DLG: L=[]; [L.append(q.strip().rsplit(' ',1)) for q in d.DLG[(b,i)].split(';') if q.strip()]; E=[(w,r.split('#')[0].split('@')[0],int(r.split('#')[1]) if '#' in r else int((r.split('@')+[''])[1] or 1) if '@' in r else 1,int('@' in r)) for w,r in L]
        else: E=[(x[0],x[1],(x[4] or 1) if len(x)>4 else 1,x[5] if len(x)>5 else 0) for x in per['l'].get('dl') or []]
        for w,r,nt,en in E:
            cv=r.split(':'); c,v=(int(cv[0]),int(cv[1])) if len(cv)>1 else (c0,int(cv[0])); t=mapa.g(b,c,v); assert t,(b,r); tx=dltxt(t,nt,en); sd,css,pt_=globo(k,tx); D.append([w,r,sd,css]+([nt,en] if en else [nt] if nt>1 else []))
            if pt_>25 or '-v' in sys.argv: print(k,b,r,w,'|',tx[:70],css,pt_)
        MAP[(b,i)]=(k,D)
    return S3,MAP
