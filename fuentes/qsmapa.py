# ¿Quién soy? y Sopa de letras: escena por personaje y por tema → juegos.json "qs" y "so"
import json,os
S='/home/claude/site/'
QS=dict(l.split('=') for l in '''Adán=expulsion3
Eva=expulsion3
Caín=cainabel3
Abel=cainabel3
Enoc=enoc3
Noé=noe3
Abraham=isaac3
Sara=isaacnace3
Isaac=genes26c
Rebeca=rebeca3
Jacob=escalera3
Esaú=esaujacob3
Raquel=genes30c
José, hijo de Jacob=josepalacio3
Moisés=zarza3
Aarón=numer6c
Faraón=exodo9c
Josué=jerico3
Caleb=josue14c
Rahab=rahab3
Débora=debora3
Gedeón=trescientos3
Sansón=juece16c
Rut=booz3
Noemí=rut3
Booz=era3
Ana, madre de Samuel=ana3
Samuel=samuel3
Saúl=1samu15c
David=1samu17c
Goliat=goliat3
Jonatán=1samu20c
Betsabé=gihonsalomon3
Natán=2samu12c
Salomón=juiciosal3
Elías=1reye18c
Eliseo=2reye4c
Acab=nabot3
Jezabel=1reye16c
Ezequías=2reye19c
Josías=2cron34c
Isaías=isaias3
Jeremías=alfarero3
Daniel=leones3
Ester=ester2c
Mardoqueo=ester4c
Nehemías=copero3
Esdras=esdras
Job=jobuno3
Jonás=jonas2c
Jesús=ascension3
María, madre de Jesús=anunciacion3
José, esposo de María=pesebre3
Juan el Bautista=vozdesierto3
Pedro=aguas3
Andrés=cordero3
Tomás=juan20v24c
Judas Iscariote=mateo26v47c
Nicodemo=nicodemo3
Lázaro=lazaro3
Marta=juan11v17c
María Magdalena=juan20v11c
Zaqueo=sicomoro3
Poncio Pilato=escarnio3
Herodes=mateo14v1c
Pablo=pablocarta3
Esteban=esteban3
Bernabé=bernabe3
Cornelio=hecho10v23c
Timoteo=primeropecador3
Silas=filipos3
Lidia=hecho16v13c
Priscila y Aquila=hecho18v1c
Apolos=apolos3
Lucas=librosmagia3
Gabriel=anunciacion3
Miguel=mujerdragon3
Felipe, el apóstol=caminoverdad3
Felipe, el evangelista=etiope3
Juan, el apóstol=apoca22c
Jacobo, hijo de Zebedeo=concilio3
Santiago, hermano del Señor=concilio3
Mateo=mateo9v9c
Marcos=marco1v29c
Elisabet=lucas1v39c
Zacarías, padre de Juan el Bautista=juannace3
Simeón=simeon3
Ana, la profetisa=lucas2v36c
Bartimeo=bartimeo3
Ananías de Damasco=hecho9v10c
Tabita=dorcas3
Gamaliel=hecho5v33c
José de Arimatea=lucas23v50c
María de Betania=alabastro3
Caifás=negacion3
Natanael=juan1v43c
Tito=titoconsuela3
Onésimo=onesimo3
Ezequiel=huesos3
Oseas=oseas3c
Joel=joel1c
Amós=amosleon3
Abdías=petra3
Miqueas=profetapueblo3
Nahum=ninivecae3
Habacuc=habacucatalaya3
Sofonías=canticossion3
Hageo=templopequeno3
Zacarías, el profeta=candelero3
Malaquías=malaq2c'''.split('\n'))
SO={'Apóstoles':['lucas6v12c',41,6,13],'Fruto del Espíritu':['fruto3',47,5,22],'Profetas':['isaias3',22,6,8],'Mujeres de la Biblia':['lucas8v1c',41,8,3],'Lugares':['llorajerusalen3',41,19,41],'Libros del Nuevo Testamento':['pablocarta3',54,3,16],'Palabras de fe':['galeriafe3',57,11,1],'Animales':['genes7c',0,7,15],'Nacimiento de Jesús':['pesebre3',41,2,7],'Frutos y plantas':['deute8c',4,8,8],'Oficios':['pescadores3',40,1,17],'Objetos':['goliat3',8,17,40],'Instrumentos':['salmo150c',18,150,3],'Reyes':['gihonsalomon3',10,1,39],'Jueces':['boquim3',6,2,16],'Tribus de Israel':['numer2c',3,2,2],'Montes y ríos':['sinai3',1,19,20],'Libros del Antiguo Testamento':['esdras',15,8,8],'Viajes de Pablo':['enviados3',43,13,2],'Ropa del tiempo bíblico':['sumosac3',1,28,4]}
def pon():
    J=json.load(open(S+'juegos.json',encoding='utf-8')); J['qs']=QS; J['so']=SO
    assert set(SO)==set(J['sopa'])
    for k in list(QS.values())+[x[0] for x in SO.values()]: assert os.path.exists(S+f'img/esc/{k}-d.webp') and os.path.exists(S+f'img/esc/{k}-n.webp'),k
    open(S+'juegos.json','w',encoding='utf-8').write(json.dumps(J,ensure_ascii=False,separators=(',',':')))
if __name__=='__main__':
    pon(); print('mapa puesto')
    if len(__import__('sys').argv)<2: raise SystemExit

    from qsesc import esc
    J=json.load(open(S+'fichas.json'))['fichas']
    N=[f['n'] for f in J if f['t']=='p' and f.get('d') and len(f['d'])>60]
    print('sin mapa',[n for n in N if n not in QS]); print('sobran',[n for n in QS if n not in N])
    print('sin escena',[(n,k) for n,k in QS.items() if not os.path.exists(S+f'img/esc/{k}-d.webp')])
    kw='jardin,resurr,nacimiento,pesebre,maria,herod,mago,estrella,mateo9,leví,fruto,cana,gigante,mujeres,vid,labrador,balsam,buey,animales,trompeta,arpa,salmo150,reyes,jueces,tribus,monte,olivos,roma,naufrag,mapa,efod,sacerd,aaron,exodo28,ropa,manto,espada,lampara,alfarero,carpint,pastor,rollo,ley'.split(',')
    import unicodedata
    nm=lambda s:unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode()
    for w in kw: print(w,'|',', '.join(f'{k}~{v[2][:26]}' for k,v in esc.items() if nm(w) in nm(k+' '+v[2]))[:420])
