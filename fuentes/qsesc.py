# lista candidatos de escena para ¿Quién soy?
import json,glob,unicodedata,re
S='/home/claude/site/'
nm=lambda s:unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode()
esc={}   # k -> (libro,cap,t,dl)
for f in glob.glob(S+'estudio/*.json'):
    d=json.load(open(f))
    for p in d.get('per',[]):
        l=p.get('l') or {}
        c0=p['d'][0]
        if l.get('i'): esc.setdefault(l['i'],(d['libro'],c0,l.get('t') or p.get('t',''),str(l.get('dl',''))))
        for c,x in (l.get('c') or {}).items(): 
            if x.get('i'): esc.setdefault(x['i'],(d['libro'],int(c),x.get('t',''),str(x.get('dl',''))))
        for x in l.get('v') or []: esc.setdefault(x[3]['i'],(d['libro'],x[0],x[3].get('t',''),str(x[3].get('dl',''))))
if __name__=='__main__':
    _j=json.load(open(S+'fichas.json')); F=[f for f in (_j if isinstance(_j,list) else next(v for v in _j.values() if isinstance(v,list) and len(v)>90)) if f['t']=='p' and f.get('d') and len(f['d'])>60]
    print(len(esc),list(esc.items())[:3])
    for f in F:
        n=nm(f['n'].split(',')[0]); L=[]
        for k,(b,c,t,dl) in esc.items():
            if re.search(r'\b'+re.escape(n)+r'\b',nm(t+' '+dl)): L.append((0 if any(r[0]==b and r[1]==c for r in f['r']) else 1 if any(r[0]==b for r in f['r']) else 2,k,t))
        L.sort()
        ref=[k for k,(b,c,t,dl) in esc.items() if any(r[0]==b and r[1]==c for r in f['r'])]
        print(f['n'],'::',' | '.join(f'{k}~{t[:34]}' for _,k,t in L[:6]) or ('REF '+' | '.join(f'{k}~{esc[k][2][:34]}' for k in ref[:5])))
