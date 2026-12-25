# armac.py gu_01salmos.txt … : integra escenas por capítulo (P.l.c) → escenas.js + estudio/*.json + img/esc
import sys,json,re,shutil,os
from auto import *
from auto import dltxt,globo,corta
import grade,mapa
T='/home/claude/b3/tz.json'
def leer(fs):
    o=[]
    for f in fs:
        for l in open(f,encoding='utf-8'):
            a=[q.strip() for q in l.split('|')]
            if len(a)<7: continue
            b,c=a[0].split(); c,_,rg=c.partition(':'); o.append((b,int(c),re.sub(r'\W','',b)[:5]+c+('v'+rg.split('-')[0] if rg else '')+'c',a))
    return o
META=json.load(open('/home/claude/b3/metac.json'))
class D: pass
L=[x for x in leer(sys.argv[1:]) if x[2] in META and all(os.path.exists(f'fin/{x[2]}.{m}.a') for m in 'dn')]; F='/home/claude/b3/numc.json'; NUM=json.load(open(F)) if os.path.exists(F) else {}; S='/home/claude/site/'
fE='/home/claude/b3/escenas.js'; ES=json.loads(open(fE,encoding='utf-8').read()[len('window.ESCENAS='):].rstrip().rstrip(';')); EST={}
CT=[]; FT={l.split('|')[0].strip() for l in open('gu_14fotos.txt') if '|' in l}
for b,c,k,a in L:
    NUM.setdefault(k,2000+len(NUM)); d=D(); tp,alt,o=META[k]; d.META={k:(tp,alt,{**o,'halo':[tuple(q) for q in o['halo']],**({'rayos':[tuple(q) for q in o['rayos']]} if 'rayos' in o else {})})}; d.PAS={}; d.DLG={}
    S3,_=arma(d,NUM[k]); ES[k]=S3[k]
    if b not in EST: EST[b]=json.load(open(f'{S}estudio/{b}.json',encoding='utf-8'))
    P=[p for p in EST[b]['per'] if p['d'][0]<=c<=p['d'][2]]; assert P,(b,c); D_=[]; PC=[p for p in P if a[0] in FT and p['l'].get('f')][:1] or [p for p in P if p['d'][0]<c==p['d'][2]][:1] or [p for p in P if p['d'][0]==c<p['d'][2]][-1:] or P[-1:]  # el pasaje que cruza de capítulo
    for q in a[6].split(';'):
        w,r=q.strip().rsplit(' ',1); m=re.match(r'(\d+):(\d+)(#(\d+))?(@(\d*))?$',r); assert m,r; nt=int(m[4] or m[6] or 1); en=int(bool(m[5])); t=mapa.g(b,int(m[1]),int(m[2])); assert t,(b,r); tx=dltxt(t,nt,en); sd,css,_p=globo(k,tx,[q[0] for q in META[k][2]['halo']]); co=0
        if _p>20 and len(tx)>66:
            t2=corta(tx[:tx.rfind(' ',0,62)]); r2=globo(k,t2,[q[0] for q in META[k][2]['halo']])
            if r2[2]<_p-5: sd,css,_p=r2; co=1
        CT.append((k,_p)); D_.append([w,m[1]+':'+m[2],sd,css]+([nt,en,1] if co else [nt,en] if en else [nt] if nt>1 else []))
    if k=='1samu17c': D_=[[q[0],q[1],q[2],'left:1%;top:1%;max-width:31%',1,0,1] for q in D_]
    FJ={'juan19v31c':'left:1%;top:1%;max-width:33%','juan3v9c':'left:1%;top:1%;max-width:40%','genes2c':'left:43%;top:2%;max-width:52%','1pedr2c':'left:1%;top:2%;max-width:36%'}
    if k in FJ: D_=[[q[0],q[1],'l',FJ[k]]+list(q[4:]) for q in D_]
    if ':' in a[0]:   # escena de un tema dentro del capítulo: l.v=[[cap,desde,hasta,{i,dl}]]
        r0,r1=[int(x) for x in a[0].split(':')[1].split('-')]; PV=[p for p in P if (p['d'][0],p['d'][1])<=(c,r0) and (c,r1)<=(p['d'][2],p['d'][3])]; assert PV,a[0]
        V=PV[0]['l'].setdefault('v',[]); V[:]=sorted([x for x in V if (x[0],x[1])!=(c,r0)]+[[c,r0,r1,dict(i=k,t=a[5],dl=D_)]],key=lambda x:x[:2])
    PL=PC[-1]['l']; e_=dict(i=k,t=a[5],dl=D_)
    if a[0] in FT:   # capítulos que mostraban una foto repetida: la escena nueva va arriba y la que ya tenían queda debajo (s)
        assert PL.get('f'),a[0]; del e_['t']; e_['f']=''
        if 0 and a[0] not in ('marcos 4','lucas 4','juan 18') and os.path.exists(S+f"img/esc/{PL['i']}-d.webp"): e_['s']=dict(i=PL['i'],dl=[q for q in PL.get('dl') or [] if q[1].split(':')[0]==str(c)])
    if ':' not in a[0]: PL.setdefault('c',{})[str(c)]=e_
    for m in 'dn':
        for e in ('mp4','webp'):
            pn,wb=f'out/{k}_{m}.png',f'web/img/esc/{k}-{m}.webp'
            if e=='webp' and os.path.exists(pn) and not (os.path.exists(wb) and os.path.getmtime(wb)>os.path.getmtime(pn)): grade.grade(f'out/{k}_{m}.png',f'web/img/esc/{k}-{m}.webp',m=='n',None)
            shutil.copy(f'web/img/esc/{k}-{m}.{e}',S+'img/esc/')
open(fE,'w',encoding='utf-8').write('window.ESCENAS={\n'+',\n'.join(json.dumps(k)+':'+json.dumps(v,ensure_ascii=False) for k,v in ES.items())+'\n};\n')
for b,d in EST.items():
    fp=f'{S}estudio/{b}.json'; raw=open(fp,encoding='utf-8').read(); open(fp,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,separators=(',',':')) if '\n' not in raw[:400] else json.dumps(d,ensure_ascii=False,indent=1))
json.dump(NUM,open(F,'w')); print('integradas',len(L),'globos sobre el principal',sum(p>20 for _,p in CT),[k for k,p in CT if p>20][:12])
