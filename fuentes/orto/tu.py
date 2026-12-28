# pasa las preguntas "para meditar" de yo a tú. tu(texto) -> texto. Las citas «» no se tocan.
import re
IRR=dict(x.split(':') for x in """estoy:estás soy:eres doy:das voy:vas he:has sé:sabes tengo:tienes hago:haces digo:dices pongo:pones salgo:sales vengo:vienes traigo:traes oigo:oyes caigo:caes sigo:sigues persigo:persigues consigo:consigues mantengo:mantienes detengo:detienes obtengo:obtienes sostengo:sostienes valgo:vales veo:ves leo:lees creo:crees quepo:cabes conozco:conoces reconozco:reconoces agradezco:agradeces obedezco:obedeces ofrezco:ofreces parezco:pareces pertenezco:perteneces permanezco:permaneces fortalezco:fortaleces merezco:mereces aparezco:apareces protejo:proteges corrijo:corriges elijo:eliges exijo:exiges reconstruyo:reconstruyes construyo:construyes huyo:huyes contribuyo:contribuyes incluyo:incluyes convenzo:convences venzo:vences escojo:escoges acojo:acoges recojo:recoges niego:niegas ruego:ruegas juego:juegas distingo:distingues
puedo:puedes debo:debes vivo:vives quiero:quieres pido:pides siento:sientes recibo:recibes sirvo:sirves entiendo:entiendes escondo:escondes respondo:respondes atrevo:atreves corro:corres temo:temes cumplo:cumples dependo:dependes defiendo:defiendes abro:abres duermo:duermes comparto:compartes repito:repites aprendo:aprendes reparto:repartes sufro:sufres intercedo:intercedes resisto:resistes pierdo:pierdes prefiero:prefieres vuelvo:vuelves decido:decides cubro:cubres permito:permites acudo:acudes confundo:confundes combato:combates asisto:asistes interpreto:interpretas tiendo:tiendes arrepiento:arrepientes insisto:insistes ofendo:ofendes prometo:prometes descubro:descubres devuelvo:devuelves desprendo:desprendes enciendo:enciendes invierto:inviertes muevo:mueves escribo:escribes meto:metes creí:creíste mido:mides discuto:discutes acuerdo:acuerdas tardo:tardas extraño:extrañas halago:halagas molesto:molestas asombro:asombras completo:completas encuentro:encuentras detuve:detuviste
tuve:tuviste hice:hiciste dije:dijiste puse:pusiste quise:quisiste pude:pudiste fui:fuiste vine:viniste vi:viste di:diste estuve:estuviste supe:supiste traje:trajiste anduve:anduviste escogí:escogiste""".split())
AR="""necesito busco trato espero llevo miro escucho oro dejo confío uso descanso recuerdo hablo pienso amo pregunto alegro quedo cuido cambio canto cargo cuento valoro apoyo acerco considero corro ayuno muestro lloro rechazo presento gusto respeto entrego aviso paso consulto imagino echo alabo aprovecho rato empiezo termino manejo entro guardo gano examino enfrento apunto clamo fallo cobro reacciono sano olvido comparo gasto actúo esfuerzo acepto ayudo acompaño ando limpio animo critico fijo preocupo visito envidio logro reviso reconcilio participo intento recito perdono alejo cierro expreso quebranto adoro abandono anuncio lamento soporto respiro anhelo deseo invito importo equivoco saludo acuso repaso aparto levanto converso arreglo contesto paro saco encargo desconfío desprecio disfruto edifico aprecio borro estorbo velo aparento peleo ensucio explico invoco planto adjudico alimento conformo desanimo comento relaciono condeno controlo aburro fabrico admiro señalo trabajo sueño celebro noto regalo castigo consuelo abrazo enojo canso acostumbro siembro llamo callo tomo llego coopero predico toco aguanto cobijo doblego gozo dudo juzgo quejo doy ajusto tapo cultivo conservo preparo aflojo descuido demoro pago enseño gobierno gasto cosecho muevo cuelgo despierto refugio avanzo adorno ignoro acumulo postergo perdono sustento honro demuestro""".split()
for w in AR: IRR.setdefault(w,w[:-1]+'as')
IRR.pop('rato',None)
NOUN=set("""trabajo uso cambio canto cargo cuento apoyo ayuno trato gusto respeto aviso paso rechazo descanso recuerdo amo limpio sano gasto logro olvido oro velo paro encargo consuelo abandono alimento deseo anhelo saludo abrazo regalo sueño castigo enojo bajo entero fallo lamento descuido refugio gozo gobierno estorbo anuncio cuido esfuerzo fijo comento llanto adorno pago animo intento reflejo aprecio triunfo""".split())
DET=set("el un mi tu su del al de en con por sin este ese aquel otro cada mis nuestro cierto primer mejor gran ningún algún buen mal nuevo tanto poco verdadero entre propio santo hacia hasta".split())
PRO=set('yo me te le les lo la los las se nos no cuando si que aunque cómo dónde quién quiénes ya también solo siempre todavía adónde hoy nunca aún aun cuánto cuándo quien todo así donde'.split()); QV=set('uso cuido canto gasto celebro apoyo comento logro anuncio triunfo'.split())
NOUN|={'acuerdo','halago','asombro','encuentro','ayuno','quebranto','refugio','reparto','lloro','canto','consulto','regalo','rezago'}
IMP="había tenía estaba era sería podría debería tendría haría diría pediría vería estaría cambiaría pondría quería sabía conocía hacía esperaba encontraría respondería notaría confiaba miraba daba veía pedía aguantaría quedaría entendería levantaría decía mentía callaba escondía huía amaba llevaba cambiaba ofrecía ponía buscaba rechazaba creía oraba cuidaba deseaba anhelaba presentaría contestaría sabría hablaría llevaría actuaría perdonaba invitaría acudía llamaría querría ayudaría debía rompería mantendría preferiría atrevía podía volvería anotaría dejaría iría sostendría volcaría reuniría sentiría seguiría sentía hubiera tuviera pudiera hiciera estuviera quisiera supiera perdiera dejara".split()
SUB="sea esté haga tenga pueda quiera dé vea sepa deje viva sirva confíe siga vaya diga ponga ore crea busque llegue pida sienta escuche entienda reconozca hable pierda".split()
V3=set(IMP+SUB)
FIJO={'he aquí'}
def cap(a,b): return b[:1].upper()+b[1:] if a[:1].isupper() else b
def p2(w):
    if w in('dé',): return 'des'
    if w=='esté': return 'estés'
    if re.search('(iera|uera|ara|jera)$',w): return w+'s'
    return w+'s'
PRE3=re.compile(r"(?:\b(?:dios|jesús|señor|cristo|él|ella|espíritu|padre|esto|eso|alguien|otro|qué cosa|\w+ que)\s+(?:no\s+|me\s+|te\s+|lo\s+|le\s+|se\s+)*)$",re.I)
PRET=set('miré retiré esperé preparé compré entré lloré oré superé paré tiré separé mejoré admiré'.split())
def parte(x,flip=False,cit=False):
    T=re.split(r'(\w+)',x); W=lambda i:T[i].lower() if 0<=i<len(T) else ''
    out=T[:]; amb=[]
    for i in range(1,len(T),2):
        w=T[i]; l=w.lower(); a=W(i-2) if i>=2 and not re.search(r'[,.;:¿?]',T[i-1]) else ''; n=W(i+2)
        r=None
        if l=='mi' : r='tu'
        elif l=='mis': r='tus'
        elif l=='mí': r='ti'
        elif l=='conmigo': r='contigo'
        elif l=='me': r='te'
        elif l=='yo': r='tú'
        elif re.fullmatch('mí[oa]s?',l): r={'mío':'tuyo','mía':'tuya','míos':'tuyos','mías':'tuyas'}[l]
        elif l=='he' and n=='aquí': pass
        elif l in IRR:
            if a in DET and l not in ('he','soy','es'): pass
            elif l in NOUN and a and a not in PRO and not (a=='qué' and l in QV): pass
            else: r=IRR[l]
        elif l!='firme' and re.search(r'(ar|er|ir|ár|ér|ír)me(l[oae]s?)?$',l): r=re.sub(r'me(l[oae]s?)?$',lambda m:'te'+(m[1] or ''),l)
        elif re.search(r'(ndo)me$',l) or re.search(r'ndome(l[oa]s?)$',l): r=l.replace('ndome','ndote')
        elif re.fullmatch(r'\w{2,}é',l) and l not in {'josé','noé','qué','porqué','café','bebé','sé','esté','fe','pie','jefté','josué','bernabé','salomé','tomé_','cuánté'}: r=(l[:-1]+'ás' if re.search('(ar|er|ir)é$',l) and l not in PRET else l[:-1]+'aste'); r=re.sub('([^q])caste$',r'\1zaste',r); r=re.sub('quaste$','caste',r); r=re.sub('guaste$','gaste',r); r=re.sub('([^z])caste$',r'\1caste',r); r=re.sub('ncaste$','ncaste',r)
        elif re.fullmatch(r'\w{2,}í',l) and l not in {'así','aquí','allí','ahí','leví','sinaí','casi','sí','elí','noemí'}: r=l[:-1]+('íste' if l[-2] in 'aeo' else 'iste')
        elif l in V3: amb.append(l); r=p2(l) if ((''.join(T[:i]).rfind('¿')>''.join(T[:i]).rfind('?') and not PRE3.search(''.join(T[:i])[-40:]))!=flip) else None
        if r: out[i]=cap(w,r)
    return ''.join(out),amb
def tu(t,flip=False):
    if re.search(r'^(Señor|Padre|Dios m[ií]o|Jesús),|\b(enséñame|ayúdame|dame|guíame|límpiame|examíname|hazme|líbrame|perdóname)\b',re.sub('«[^»]*»','',t)): return t,['ORACIÓN']
    if not re.search(r"\b(yo|me|mi|mis|mí|conmigo|mí[oa]s?|"+'|'.join(IRR)+r"|\w+(?:é|í|rme|ndome|rmel[oa]s?)|"+'|'.join(V3)+r")\b",re.sub('«[^»]*»','',t),re.I): return t,[]
    A=[];o=[]
    for i,p in enumerate(re.split('(«[^»]*»)',t)):
        if i%2: o.append(p)
        else: x,a=parte(p,flip); o.append(x); A+=a
    return ''.join(o),A
