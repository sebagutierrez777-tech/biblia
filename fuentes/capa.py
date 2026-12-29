# capa.py k k...: rehace la capa de luces, llamas y globos de escenas cuyo decorado cambió (usa out/k_d.json y out/k_n.json). Después: pub.sh
import sys,json,glob,re
sys.argv,KS=sys.argv[:1],sys.argv[1:]
import guion as G,mapa
from auto import arma,globo,J
S='/home/claude/site/'; fE='/home/claude/b3/escenas.js'; ES=json.loads(open(fE,encoding='utf-8').read()[len('window.ESCENAS='):].rstrip().rstrip(';')); NUM=json.load(open('/home/claude/b3/numc.json')); M=json.load(open('/home/claude/b3/metac.json'))
class D: pass
H={}
for k in KS:
    tp,alt,o=G.meta(k); alt=(re.search('aria-label="([^"]*)"',ES[k]) or [0,alt])[1]; M[k]=[tp,alt,o]; d=D(); d.META={k:(tp,alt,o)}; d.PAS={}; d.DLG={}; S3,_=arma(d,NUM.get(k,2900)); ES[k]=S3[k]; H[k]=[q[0] for q in o['halo']]
def busca(x,f):
    n=0
    if isinstance(x,dict):
        if x.get('i') in H and isinstance(x.get('dl'),list):
            for q in x['dl']:
                t=dl(f,x['i'],q)
                if t: q[2],q[3]=t; n+=1
        for v in x.values(): n+=busca(v,f)
    elif isinstance(x,list):
        for v in x: n+=busca(v,f)
    return n
def dl(b,k,q):
    from auto import dltxt
    c,v=[int(a) for a in q[1].split(':')]; t=mapa.g(b,c,v)
    if not t: return
    sd,css,p=globo(k,dltxt(t,q[4] if len(q)>4 else 1,q[5] if len(q)>5 else 0),H[k]); print(k,q[0],q[1],q[3],'->',css,p); return sd,css
for f in glob.glob(S+'estudio/*.json'):
    raw=open(f,encoding='utf-8').read()
    if not any(f'"{k}"' in raw for k in KS): continue
    d=json.loads(raw); n=busca(d,f.split('/')[-1][:-5])
    if n: open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,separators=(',',':')) if '\n' not in raw[:400] else json.dumps(d,ensure_ascii=False,indent=1))
open(fE,'w',encoding='utf-8').write('window.ESCENAS={\n'+',\n'.join(json.dumps(k)+':'+json.dumps(v,ensure_ascii=False) for k,v in ES.items())+'\n};\n'); json.dump(M,open('/home/claude/b3/metac.json','w'),ensure_ascii=False)
