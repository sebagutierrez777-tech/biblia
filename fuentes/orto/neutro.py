# pasa los textos propios a español neutro y algo más formal; no toca lo que va entre «»
import re,json,glob
R=[(r'\bmucha plata reciente',r'mucho dinero reciente'),(r'\bsin plata\b','sin dinero'),(r'\bpide plata\b','pide dinero'),(r'\bquiso plata\b','quiso dinero'),(r'\bjuntaban plata\b','reunían dinero'),(r'\bpor plata\b','por dinero'),(r'gente con plata que se juntaba','gente adinerada que se reunía'),(r'\bcon su plata\b','con su dinero'),(r'\bLa plata y el cuerpo','El dinero y el cuerpo'),(r'permiso, plata y autoridad','permiso, dinero y autoridad'),(r'Envidia, plata y','Envidia, dinero y'),
(r'\b([Pp])apás\b',r'\1adres'),(r'\b([Mm])amás\b',r'\1adres'),(r'\b([Mm])amá\b',r'\1adre'),
(r'\bretar\b','reprender'),(r'\bretó a\b','reprendió a'),(r'¿Qué retó Elías\?','¿Qué desafío planteó Elías?'),(r'\b(no|No|se) (lo|los|las|la|le|les) reta\b',r'\1 \2 reprende'),(r'\breta a\b','reprende a'),
(r'hay cosas que botar','hay cosas que desechar'),(r'una zorra iba a botar','una zorra iba a derribar'),(r'\bse botaba\b','se desechaba'),(r'botando el grano','desperdiciando el grano'),(r'la botó el terremoto','la derribó el terremoto'),(r'no botó el barro','no desechó el barro'),(r'la habría botado','la habría desechado'),(r'quien bota un envase','quien tira un envase'),(r'mujer botada','mujer abandonada'),(r'años botados','años derribados'),
(r'\bal tiro\b','de inmediato'),(r'harto que hacer','mucho que hacer'),(r'No era flojera','No era pereza'),(r'\bflojera\b','pereza'),(r'\bcloset\b','armario'),(r'\bchueco\b','torcido'),(r'se trizaba','se rajaba'),(r'\bfrazada\b','manta'),(r'\bargolla de (matrimonio|compromiso)',r'anillo de \1'),(r'\bla anillo','el anillo'),(r'\b([Aa])rrendada\b',r'\1lquilada'),(r'\b([Aa])rrendados\b',r'\1lquilados'),(r'\barrendaban\b','alquilaban'),
(r'servir apurado','servir con prisa'),(r'Vivo apurado','Vivo con prisa'),(r'leerlo apurado','leerlo con prisa'),(r'iba apurado','iba de prisa'),(r'Sacan a José apurados','Sacan a José de prisa'),(r'decisiones apuradas','decisiones apresuradas'),(r'promesa apurada','promesa apresurada'),(r'\bsin apuro\b','sin prisa'),(r'con todo el apuro','con toda la prisa'),(r'se pierden por apuro','se pierden por precipitarse'),(r'\bapurad(o|a|os|as)\b',r'apresurad\1'),
(r'\b([Cc])hicos y grandes\b',r'\1hicos y grandes'),(r'nietos chicos','nietos pequeños'),(r'más chicos\?','más pequeños?'),(r'perros chicos','perros pequeños'),(r'a grandes y a chicos','a grandes y a pequeños'),(r'\bchica\b','pequeña'),(r'\bchicas\b','pequeñas'),(r'\bchico\b','pequeño'),(r'\bpequeño pueblo pequeño','pueblo pequeño'),
(r'el rey tomaba\. ','el rey bebía. '),(r'\blindo\b','hermoso'),(r'\blinda\b','hermosa'),(r'\blindos\b','hermosos'),(r'\blindas\b','hermosas')]
R=[(re.compile(a),b) for a,b in R]; n=0; vis={}
def f(x):
    global n
    P=re.split('(«[^»]*»)',x); abba='abba' in x.lower()
    for i in range(0,len(P),2):
        y=P[i]
        if not abba: y=re.sub(r'\b([Pp])apá\b',r'\1adre',y)
        for a,b in R: y=a.sub(b,y)
        if y!=P[i]: n+=1
        P[i]=y
    return ''.join(P)
def g(x): return f(x) if isinstance(x,str) and ' ' in x else [g(a) for a in x] if isinstance(x,list) else {k:g(v) for k,v in x.items()} if isinstance(x,dict) else x
for p in sorted(glob.glob('es/*.txt')+glob.glob('ne_*.txt')):
    s=open(p).read(); L=[f(l) for l in s.split('\n')]; t='\n'.join(L)
    if t!=s: open(p,'w').write(t)
a=n; S='/home/claude/site/'
for p in sorted(glob.glob(S+'estudio/*.json')+glob.glob(S+'estudio/predica/*.json')+[S+x for x in 'devocionales.json historia.json curiosidades.json intros.json fichas.json genealogias.json diccionario.json resumen.json'.split()]):
    s=open(p).read(); D=json.loads(s); E=g(D)
    if E!=D: open(p,'w').write(json.dumps(E,ensure_ascii=False,indent=1) if '\n' in s[:400] else json.dumps(E,ensure_ascii=False,separators=(',',':')))
print('cambios',a,n-a)
