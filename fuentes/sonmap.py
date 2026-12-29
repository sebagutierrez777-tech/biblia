# sonmap.py → qué suena en cada escena (día/noche). l=lluvia t=truenos m=mar a=arroyo f=fuego v=viento p=pájaros g=grillos r=rebaño
import re,glob,json
S='/home/claude/site/'
src={}; 
for f in sorted(glob.glob('sc*.py'),key=lambda f:int(re.sub(r'\D','',f) or 0)):
    t=open(f).read()
    for m in re.finditer(r'^def (\w+)\(.*?(?=^def |\Z)',t,re.S|re.M): src[m[1]]=m[0]
E=json.loads(open('/home/claude/b3/escenas.js',encoding='utf-8').read()[len('window.ESCENAS='):].rstrip().rstrip(';'))
GU={}
for g in glob.glob('gu_*.txt'):
    for l in open(g):
        a=[q.strip() for q in l.split('|')]
        if len(a)==7: b,c=a[0].split(); q=re.match(r'(\d+)(?::(\d+))?',c); GU[re.sub(r'\W','',b)[:5]+q[1]+('v'+q[2] if q[2] else '')+'c']=(a[1].split()[0],a[3],a[4],'solo' in a[1].split())
def cuerpo(k,n=0):
    t=src.get(k,'')
    if n<1:
        for q in set(re.findall(r'\b(\w+)\(',t)):
            if q in src and q!=k and q not in ('altar',): t+='\n#@'+q+'\n'+(src[q] if q in ('galilea','coast','gabriel','campamento','templogrande','ruinas','patio_','egipto_','persia_','santuario_','puerta_','desierto') else '')
    return t
M={};LOG={}
for k,h in E.items():
    t=cuerpo(k); 
    ti=(re.search(r'aria-label="([^"]*)"',h) or [0,''])[1]; d=set();n=set(); T=ti.lower()
    has=lambda *a:any(re.search(r'\b'+x+r'\(',t) for x in a)
    inn=has('inte','pal','salon','cuarto','santuario_','persia_','egsala_','cint','cpal') and not has('ext','cost','desi','rio')
    mar=has('sea','cost','coast','galilea','barca','barco','oleaje') and not inn; ar=has('rio','aguas') or 'jordan' in k; des=has('desi','desierto','ruinas','campamento','monte_sinai'); 
    ex=not inn and (has('ext','rural','campo','trigal','rebano','olivo','tree','grass','skyday','cielo','calle_','cal','rio','jeru'))
    flam=has('fogata','horno') or re.search(r"\bflame\(\(?[^)]*\)?,\s*(\.[5-9]|1|0\.[5-9])",t)
    if mar: d.add('m');n.add('m')
    elif ar: d|={'a','p'};n|={'a','g'}
    elif des: d.add('v');n|={'v','g'}
    elif ex: d.add('p');n.add('g')
    if has('fogata'):
        n.add('f'); 
        if not re.search(r'fogata\([^\n]*if night',t): d.add('f')
    elif flam and re.search('fuego|horno|brasas|altar|holocausto|quema|sacrificio|arde',T): d.add('f');n.add('f')
    if re.search('lluvia|llueve|diluvio',T): d|={'l'};n|={'l'}; d.discard('p');n.discard('g')
    if re.search(r'\btormentas?\b|relámpag|trueno|torbellino|diluvio',T): d|={'l','t'};n|={'l','t'};d.discard('p');n.discard('g')
    if re.search('sinaí|monte.*human|truena',T): d|={'t','v'};n|={'t','v'};d.discard('p');n.discard('g')
    if re.search(r'cruz|crucif|muert|muere|sepul|llora|ruina|batalla|juicio|destru|cautiv|lepros|sacrific|entierr|castig|centurión|calvario',T) and 'p' in d: d.discard('p'); d.add('v'); n.discard('g'); n.add('v')
    if has('rebano') and not ar and not mar: d.add('r')
    O='tlmycsokafruvpgh'; f=lambda s:''.join(q for q in O if q in s)[:3]
    if k in GU:
        st,co,ti2,solo=GU[k]; d=set();n=set(); T=ti2.lower()
        if st in ('mar','marsolo'): d={'m'};n={'m'}
        elif st=='tempestad': d={'m','l','t'};n={'m','l','t'}
        elif st=='rio': d={'a','p'};n={'a','g'}
        elif st in ('desierto','tiendas','campamento','roca','ruinas','egipto','nubes','gloria','sinai'): d={'v'};n={'v'}|({'g'} if st!='nubes' else set())
        elif st in ('campo','flores','pasto','trigo','viña','peña','monte','cerro','calle','puerta','atrio','azotea','ciudad','estrellas','templo'): d={'p'};n={'g'}
        elif st in ('casa','palacio','trono','santuario'): d={'h'};n={'h'}
        elif st=='carcel': d={'h','v'};n={'h','v'}
        elif st=='cueva': d={'v'};n={'v','g'}
        if not solo and st in ('casa','palacio','trono','santuario','calle','puerta','atrio','templo','ciudad','campamento','gloria'): d.add('u');n.add('u')
        if re.search(r'fogata|horno|\baltar\b(?!frio)',co): n.add('f'); d.add('f')
        if re.search('ovejas|oveja@',co) or st=='pasto': d.add('r')
        if 'lluvia' in co: d={'l'};n={'l'}
        if re.search('llora|ruina|cautiv|luto|muert',T) and 'p' in d: d.discard('p');d.add('v')
    if not d and not n:   # interiores y escenas hechas a mano: murmullo si hay gente, y el aire del lugar
        try: gente=len(json.load(open(f'out/{k}_d.json')).get('cab',[]))
        except Exception: gente=4
        if re.search(r'cruz|crucif|calvario|corona de espinas|azot|burl',T) and not inn: d={'v'};n={'v'}
        elif inn or not ex: d={'h'};n={'h'}
        else: d={'p'};n={'g'}
        if gente>=4: d.add('u');n.add('u')
    if k in ('ladroncruz3','piecruz3','calvario3','centurion3','crucvacia3'): d={'v','u'};n={'v','u'}
    if k=='crucvacia3': d={'v','p'};n={'v','g'}
    if re.search(r'\bllora|lament|lágrima|\bluto|gemid|endech|plañ',T): X='y'
    elif re.search(r'barrab|crucif[ií]c|hosanna|aclama|alborot|multitud qué|grita|gritan|vítor|motín|celebra|he aquí el hombre',T) and not re.search('en la cruz|sepulcr',T): X='c'
    elif re.search(r'arpa|canta|cántico|cantan|\bsalmo\b|alaba|música|músic|címbal|pandero|danza',T): X='k'
    elif re.search(r'trompeta|bocina|cuerno',T): X='o'
    elif re.search(r'soldado|arrest|prend(en|er)|ejército|marcha|capitán|caballería|carros de|escarn|burlan|guardias',T): X='s'
    else: X=''
    for z in (d,n):
        if X: z.add(X)
        if X in ('c','y'): z.discard('u'); z.discard('p')
    if k=='lucas23c': d|={'s'};n|={'s'}
    if k=='lucas23v26c': d={'y','s','v'};n={'y','s','v'}
    M[k]=[f(d),f(n)]; LOG[k]=ti
# ---- revisión a mano (escena por escena) y reglas finas para las del guion
MANO={'2reye2c':'qfv','exodo14v5c':'q','exodo14c':'mq','nahum2c':'q'}
PAS=('campo','flores','pasto','trigo','viña','desierto','tiendas','campamento','rio','calle','puerta','atrio','templo','ciudad','egipto','cerro','peña','monte')
ROM=set()
for g in glob.glob('gu_*.txt'):
    for l in open(g):
        a=[q.strip() for q in l.split('|')]
        if len(a)==7 and re.search(r'\b(romano|soldado)\b',a[2]): b,c=a[0].split(); q=re.match(r'(\d+)(?::(\d+))?',c); ROM|={re.sub(r'\W','',b)[:5]+q[1]+(w or '')+'c' for w in ('','v'+(q[2] or '0'))}
CAM=set()
CALV=dict(marco15v21c='uzv',piecruz3='udv',ladroncruz3='udv',calvario3='udv',centurion3='uzdv',juan19v17c='uziv',juan19v23c='uzv',juan19v28c='uzdv',juan19v31c='uzdv',lucas23v32c='udv',lucas23v44c='uzdv',lucas23v26c='usv',lucas23c='csz',marco15c='udv',marco15v42c='vp',mateo27v57c='vp',lucas23v50c='vp',juan19v38c='vp',mateo27v3c='uzh',crucvacia3='vpi',juan19c='cz')
for l in open('sonmano.txt',encoding='utf-8'):
    if ':' in l and l[0]!='#':
        c,_,ks=l.partition(':')
        for k in ks.split(): MANO[k]=c.strip()
O='qtlmycsbokafjewxrnudzivpgh'; ord3=lambda s:''.join(q for q in O if q in s)[:4]
for k in list(M):
    d,n=M[k]; T=LOG[k].lower()
    if k in MANO:
        d=MANO[k]; n=d.replace('p','g')
        if 'f' in M[k][1] and 'f' not in n and len(n)<3: n+='f'
    elif k in GU:
        st,co,ti2,solo=GU[k]; D=set(d);X=set(n)
        def pon(z,quita=''):
            for s in (D,X): s.update(z); s.difference_update(quita)
        if st in ('nubes','gloria') : pon('w','vpg')
        elif re.search(r'gloria de jehová|serafin|querubin|delante del trono|ante el trono|gran trono',T): pon('w')
        elif re.search(r'\b(un|el|los|dos) ángel(es)?\b',T) and solo: pon('w')
        if re.search(r'constru|reedific|edifica(n|ba)?\b (ciudad|torre|el muro|altar)|labran?\b(?!.*tierra)|herrer|carpinter|cantero|ladrill|artífices (termin|labr)|bezaleel|levanta(n)? el muro|\brepara',T) and not re.search('desech|sobre el único|solo reedific',T): pon('x')
        if re.search(r'león|leones',T) and re.search(r'ruge|sansón|foso|mata al león|oso',T): pon('e')
        if re.search(r'caballo|carros?\b|cabalga|jinete',T) and not re.search('confían en|confian|nuevo',T): pon('j')
        if re.search(r'camello|en asnos|caravana',T): pon('j')
        if re.search(r'pelea(n)?\b|combate|en la batalla|hiere|derrota|persigue|vence a|matan? a',T) and not re.search('antes de|para pelear|ofrece|cuidan|despide|hambre|herodes|contra eva',T): pon('b')
        if co and 'lluvia' in co and not re.search(r'lluvia|llueve|truen|tormenta|diluvio|granizo',T): pon('a','lt')
        if re.search(r'pozo|fuente|manantial|brota agua|lava los pies|agua de la peña|sale agua|cántaro',T): pon('a')
        if re.search(r'tormenta|truen|relámpag',T): pon('lt','pg')
        d,n=''.join(D),''.join(X)
    # capas suaves para que ninguna escena quede solo con viento: pasos de la gente que camina, roce de armaduras y trueno lejano
    if k in GU:
        st,co,ti2,solo=GU[k]; z=set()
        if not solo and st in PAS and not re.search(r'cruz|sepul|tumba|muer|entierr|llora|lament|féretro|getsemaní|batalla|ejército|huye|cautiv|visión|noche',T) and 's' not in d+n and 'j' not in d+n: z.add('i')
        if k in ROM and 's' not in d+n and 'b' not in d+n: z.add('z')
        d+=''.join(z); n+=''.join(z)
    elif len(set(d))<3 and k in CAM: d+='i';n+='i'
    if k in CALV: d=n=CALV[k]
    if set(d)=={'v'}: d='vp'
    if set(n)=={'v'}: n='vg'
    if 'y' in d+n:   # el llanto sintético suena mal (lo pidió sacar el 25-dic): queda murmullo y trueno lejano muy suave
        q=[c for c in d+n if c!='y']; d=''.join(c for c in d if c!='y')+'u'; n=''.join(c for c in n if c!='y')+'u'
    M[k]=[ord3(d),ord3(n)]
print('a mano',len(MANO),'sin existir',[k for k in MANO if k not in M])
import collections
print(len(M),collections.Counter(tuple(v) for v in M.values()).most_common(40)); 
json.dump(M,open('sonmap.json','w'))
for c in 'tl': print(c,[(k,LOG[k][:60]) for k,v in M.items() if c in v[0]+v[1]])
print('sin',[(k,LOG[k][:44]) for k,v in M.items() if not v[0] and not v[1]][:400:6])
print('mar',[(k,LOG[k][:44]) for k,v in M.items() if 'm' in v[0]][::3])
print('noenc',[k for k in M if k not in src])

G=collections.defaultdict(list)
for k,v in M.items():
    if v[0] or v[1]: G['|'.join(v)].append(k)
js='{'+','.join(json.dumps(g)+':"'+' '.join(sorted(L))+'"' for g,L in sorted(G.items()))+'}'
src_=open('son.js',encoding='utf-8').read().replace('__MAPA__',js)
ix=open(S+'index.html',encoding='utf-8').read(); a='<script>/*SONJS*/'; z='/*SONJS*/</script>'
if a in ix: p=ix.index(a); q=ix.index(z,p)+len(z); ix=ix[:p]+a+src_+z+ix[q:]
else: p=ix.rindex('</body>'); ix=ix[:p]+a+src_+z+'\n'+ix[p:]
open(S+'index.html','w',encoding='utf-8').write(ix); print('puesto',len(js),sum(len(L) for L in G.values()))
