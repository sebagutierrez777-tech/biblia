# erratas seguras de tipeo en los archivos de las Biblias (no cambia redacción)
import json,re,os
S='/home/claude/site/data/'; W=lambda s:dict(p.split('>') for p in s.split(';'))
F={'rvr1960':W('en le monte>en el monte;sea Jehová su Dios sea con>sea Jehová su Dios con'),
'rvg':W('dineos>dineos;que que voy>que voy;perimitirá>permitirá;filistos>filisteos'),
'rvc':W('discenir>discernir;silvo>silbo;reconstrución>reconstrucción;hipocrecía>hipocresía;engrendrar>engendrar'),
'ntv':W('contesó>contestó;encountrar>encontrar;suiguiendo>siguiendo;obtante>obstante;seguió>siguió;cíñele>cíñele'),
'lbla':W('reunen>reúnen;fíje>fije'),'nblh':W('frustado>frustrado'),
'dhh':W('supresa>su presa;que y a le>que ya le;y y a>y ya;averiguen>averigüen;de que y a el>de que ya el;cuando y a el>cuando ya el;Cuando y a el>Cuando ya el;yo y a le>yo ya le;llegado y a el>llegado ya el;Dejen y a el>Dejen ya el;y a le pusimos>ya le pusimos;y a el simple hecho>ya el simple hecho'),
'pdt':W('numerosoas>numerosas;publicamente>públicamente;pideles>pídeles;etiope>etíope;escoje>escoge;discusiónes>discusiones;avispónb>avispón;gabaonitasm>gabaonitas;guititab>guitita;fanegadasc>fanegadas;virreyesf>virreyes;apoderoa>apodero'),
'bj':W('en le desierto>en el desierto;en le heredad>en la heredad;linages>linajes;acuérdase>acuérdate;respóndame>respóndame;ejercito>ejército;quevive>que vive;marrullero>marrullero;atardecío>atardeció;estábais>estabais'),
'bl95':W('ventisiete>veintisiete;que que venga>que venga;huído>huido;dipersaré>dispersaré;egipios>egipcios;ofrcerán>ofrecerán;alrededorese>alrededores;hogueraa>hoguera;recontruir>reconstruir;llegqron>llegaron;canticos>cánticos;tambiém>también;resplendeciente>resplandeciente;medodía>mediodía;edifició>edificó;acontecimientso>acontecimientos;pereceo>pereceo'),
'tla':W('mentón>mentón;compañia>compañía;dragon>dragón;atienen>atienen'),
'bls':W('fpurificar>purificar;fídolo>ídolo;fsacrificaba>sacrificaba')}
for v,R in F.items():
    D=json.load(open(S+v+'.json')); n=0; B=json.load(open('/home/claude/site/meta.json'))['books']
    for b,L in enumerate(D):
        for c,K in enumerate(L):
            for i,x in enumerate(K):
                if not x: continue
                y=x
                for a,z in R.items():
                    if a!=z: y=re.sub(r'(?<!\w)'+re.escape(a)+r'(?!\w)',z,y)
                if v in('rvr1960','rvg','lbla','nblh','rvc','ntv','pdt','dhh','bj','bl95'): y=re.sub(r'(?<!\w)(O|o)ir(?!\w)',r'\1ír',y)
                if y!=x:
                    n+=1; K[i]=y; m=next((j for j in range(min(len(x),len(y))) if x[j]!=y[j]),0); print(v,B[b][0],c+1,i+1,x[max(0,m-22):m+18].replace('\n',' '),'=>',y[max(0,m-22):m+18].replace('\n',' '))
    if n:
        json.dump(D,open(S+v+'.json','w'),ensure_ascii=False,separators=(',',':'))
        for b in range(66):
            f=f'{S}{v}/{b}.json'
            if os.path.exists(f) and json.load(open(f))!=D[b]: json.dump(D[b],open(f,'w'),ensure_ascii=False,separators=(',',':'))
