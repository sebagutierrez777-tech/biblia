# reubica.py: la escena principal de los pasajes de varios capítulos se mostraba en el primer capítulo aunque no fuera suyo.
# Propone su lugar verdadero (unidad de estudio que contiene su versículo) y lista los estudios que se quedan sin escena propia.
import json,re,unicodedata,collections,sys
S='/home/claude/site/'; T=json.load(open(S+'data/rvr1960.json')); MB=[b[0] for b in json.load(open(S+'meta.json'))['books']]
k=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower()) if c.isalnum())
E=json.loads(open('escenas.js').read()[len('window.ESCENAS='):].rstrip().rstrip(';')); lab=lambda x:(re.search('aria-label="([^"]*)"',E.get(x,'')) or [0,''])[1]
tok=lambda s:{''.join(c for c in unicodedata.normalize('NFD',w) if c.isalnum())[:5] for w in s.lower().split() if len(w)>3}
FORZ=json.load(open('hogar.json')) if __import__('os').path.exists('hogar.json') else {}
prop=[];need=[]
for bi,b in enumerate(MB):
    B=T[bi]; n=k(b); d=json.load(open(S+'estudio/'+n+'.json'))
    for q in d['per']:
        l=q['l']; a,v1,c2,v2=q['d']; M=l['i']; ex=q.get('e') or [[a,v1,c2,v2,q['t'],q['c'],'']]
        cv=[(c,v) for c in range(a,c2+1) for v in range(v1 if c==a else 1,(v2 if c==c2 else len(B[c-1]))+1)]
        sc={}
        for x in cv:
            z=[t for t in l.get('v') or [] if t[0]==x[0] and t[1]<=x[1]<=t[2]]
            sc[x]=z[0][3]['i'] if z else (l.get('c') or {}).get(str(x[0]),{}).get('i')
        rf=[tuple(map(int,m.groups())) for g in l.get('dl') or [] for m in [re.match(r'(\d+):(\d+)',str(g[1]))] if m]
        rf=[r for r in rf if r in sc]; usa=[x for x in cv if sc[x] is None or sc[x]==M]; usc={x[0] for x in usa}
        un=lambda x:[e for e in ex if (e[0],e[1])<=x<=(e[2],e[3])][0]
        hog=None
        if a!=c2:
            if M in FORZ: hog='X' if FORZ[M]=='X' else tuple(FORZ[M]) if FORZ[M] else None
            elif not rf: hog='SINREF'
            else:
                t=tok(lab(M)); r=max(rf,key=lambda r:(len(t&tok(un(r)[4]+' '+un(r)[5]))+.01*sum(x==r for x in rf))); hog=(r[0],r[1],r[1]) if not(usc=={r[0]}) else 'BIEN'
        if hog=='X':
            for x in cv:
                if sc[x]==M: sc[x]=None
            prop.append((n,q['d'],M,lab(M)[:60],'QUITAR','')); hog='FIN'
        if hog and hog not in ('BIEN','SINREF','FIN'):
            if len(hog)==3 and hog[1]==hog[2] and M not in FORZ:
                e=un((hog[0],hog[1])); lo=e[1] if e[0]==hog[0] else 1; hi=e[3] if e[2]==hog[0] else len(B[hog[0]-1])
                occ=[(t[1],t[2]) for t in l.get('v') or [] if t[0]==hog[0]]
                for p,s in occ:
                    if s<hog[1]: lo=max(lo,s+1)
                    elif p>hog[1]: hi=min(hi,p-1)
                    else: lo=hi=0
                tot=len(B[hog[0]-1]); 
                if lo and (hi-lo+1)>tot-5 and sc.get((hog[0],hog[1])) not in (None,M): # deja sitio a la del capítulo
                    if hog[1]-lo>=(hi-hog[1]): lo=max(lo,min(hog[1]-1,(lo+hi)//2+1))
                    else: hi=min(hi,max(hog[1]+1,(lo+hi)//2))
                hog=(hog[0],lo,hi)
            for x in cv:
                if sc[x]==M: sc[x]=None
            for v in range(hog[1],hog[2]+1): sc[(hog[0],v)]=M
            prop.append((n,q['d'],M,lab(M)[:60],hog,f'{usa[0][0]}:{usa[0][1]}-{usa[-1][0]}:{usa[-1][1]}' if usa else '-'))
        elif hog=='SINREF': prop.append((n,q['d'],M,lab(M)[:60],'?',f'{usa[0][0]}:{usa[0][1]}-{usa[-1][0]}:{usa[-1][1]}' if usa else '-'))
        if hog in (None,'BIEN','SINREF'):
            for x in cv: sc[x]=sc[x] or M
        # quién se queda sin escena propia
        due={}
        for e in ex:
            r=[x for x in cv if (e[0],e[1])<=x<=(e[2],e[3])]; C=collections.Counter(sc[x] for x in r); due[tuple(e[:4])]=(r,C)
        tom={}
        for u,(r,C) in sorted(due.items(),key=lambda z:-max(z[1][1].values())/len(z[1][0])):
            o=[s for s,_ in C.most_common() if s and s not in tom]
            if o: tom[o[0]]=u
            hue=[x for x in r if sc[x] is None]
            if not o: need.append((n,u,[e[4] for e in ex if tuple(e[:4])==u][0],'sin propia',[s for s in C if s]))
            elif len(hue)>=1:
                h=f'{hue[0][0]}:{hue[0][1]}-{hue[-1][0]}:{hue[-1][1]}'; need.append((n,u,[e[4] for e in ex if tuple(e[:4])==u][0],'hueco '+h,[s for s in C if s]))
if __name__=='__main__':
    print(len(prop),'reubicar;',len(need),'faltan'); 
    if 'p' in sys.argv: [print(*x,sep=' | ') for x in prop]
    if 'n' in sys.argv: [print(x[0],f'{x[1][0]}:{x[1][1]}-{x[1][2]}:{x[1][3]}',x[2],x[3],','.join(x[4]),sep=' | ') for x in need]
    json.dump({'prop':prop,'need':need},open('/tmp/reub.json','w'),ensure_ascii=False)
