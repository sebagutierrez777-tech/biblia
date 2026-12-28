# revisa los 621 sermones: gramática, trato, citas bíblicas sin comillas. --pon escribe
import json,re,glob,sys,unicodedata,collections
S='/home/claude/site/'; T=json.load(open(S+'data/rvr1960.json')); B=[b[0] for b in json.load(open(S+'meta.json'))['books']]
K=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower()) if c.isalnum()); N=lambda s:' '.join(re.findall(r'\w+',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')))
VOS=re.compile(r"\b(vosotros|vuestr[oa]s?|os|sed|haced|id|venid|mirad|orad|velad|buscad|amad|creed|tened|\w+(?:áis|éis|ís|asteis|isteis))\b",re.I); NOV=set('país seis dieciséis veintiséis mies raís maíz anís después'.split())
q=collections.Counter(); L=[]
def cita(x,txt):
    # frases copiadas tal cual del pasaje, con 4 palabras o más, que no llevan comillas
    out=[]
    for i,p in enumerate(re.split('(«[^»]*»)',x)):
        if i%2: out.append(p); continue
        F=re.split(r'(?<=[.!?])(\s+)',p)
        for j in range(0,len(F),2):
            f=F[j]; m=re.match(r'^(\s*)(.*?)([.]?)(\s*)$',f,re.S); w=N(m[2])
            if len(w.split())>=4 and ' '+w+' ' in txt and not re.search(r'[«»]',f): F[j]=m[1]+'«'+m[2]+'»'+m[3]+m[4]; q['cita']+=1
            elif ':' in m[2]:
                a,b=m[2].split(':',1); bb=b.strip(); w=N(bb)
                if len(w.split())>=4 and ' '+w+' ' in txt: F[j]=m[1]+a+': «'+bb+'»'+m[3]+m[4]; q['cita2']+=1
        out.append(''.join(F))
    return ''.join(out)
if __name__=='__main__':
    for bi,b in enumerate(B):
        f=f'{S}estudio/predica/{K(b)}.json'; raw=open(f).read(); D=json.loads(raw); txt=' '+N(' '.join(v for c in T[bi] for v in c))+' '
        for ref,s in D['s'].items():
            for k in ('idea','intro','ilus','apl'): s[k]=cita(s[k],txt)
            for p in s['pts']: p[2]=cita(p[2],txt)
            for o,x in [(k,s[k]) for k in('idea','intro','ilus','apl','llamado')]+[('pt',p[2]) for p in s['pts']]+[('q',y) for y in s['ens'].get('q',[])]+[(k,str(s['ens'].get(k,''))) for k in('obj','ini','act','orar')]:
                y=re.sub('«[^»]*»','«»',x)
                v=[w for w in VOS.findall(y) if w.lower() not in NOV]
                if v: L.append((K(b)[:7]+' '+ref,o,v,y))
        if '--pon' in sys.argv: open(f,'w').write(json.dumps(D,ensure_ascii=False,indent=1) if '\n' in raw[:300] else json.dumps(D,ensure_ascii=False,separators=(',',':')))
    print(dict(q),len(L)); [print(*l[:3],'|',l[3][:230]) for l in L]
