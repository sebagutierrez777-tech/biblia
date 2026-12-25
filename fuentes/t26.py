from t25 import *
TG={}; S3={}
TIT=dict(eden3='Génesis 2 · El huerto del Edén',cainabel3='Génesis 4 · Caín y Abel',noe3='Génesis 7 · Noé y el arca',arcoiris3='Génesis 9 · El arco en las nubes',babel3='Génesis 11 · La torre de Babel',isaac3='Génesis 22 · Dios proveerá',escalera3='Génesis 28 · La escalera de Betel')
x,y,_=pt('eden3','d','vida'); lx,ly,_=pt('eden3','n','luna')
S3['eden3']=scene('eden3','ja',halo('ja',x,y,86)+rays('ja',60,-40,360,8,20,64,3,.05)+birds(26,.5,3)+mo(71,'#fff6c9',16)+shimmer(10,330,480,120,220,4,'#e6fff8',(6,20)),halo('ja',lx,ly,56,'e3s','m')+halo('ja',x,y,80)+stars(20,0,600,3,50,5)+motes(22,40,570,120,225,s if False else 7,'#d7ff9a',(.5,1),(-20,20),(-18,8))+shimmer(10,330,480,120,220,4,'#cfe0ff',(6,20)),'46% 60%',ML('ja')+rgrad('jar',60,-40,350,'#fff0c4',.30),alt='El huerto del Edén, con el árbol de la vida, el río y los animales en paz')
hx,hy,_=pt('cainabel3','d','humoA'); bx,by,_=pt('cainabel3','d','humoB')
S3['cainabel3']=scene('cainabel3','jb',smoke('jb',hx,hy,5,1.2)+rays('jb',hx-60,-50,230,7,58,92,3,.05)+birds(20,.4,6,3)+mo(72,n=7),smoke('jb',hx,hy,5,1.2)+rays('jb',hx-60,-50,230,7,58,92,3,.05)+mo(72,'#ffcf86',9),'46% 62%',rgrad('jbr',hx-60,-50,220,'#fff0c4',.36),alt='Las ofrendas de Abel y de Caín',fh=1.2)
S3['noe3']=scene('noe3','jc',mo(73,n=6),lluv(22,'#a9c0ea',.26,4)+mo(73,'#ffcf86',8),'48% 60%',alt='Los animales entran de dos en dos en el arca de Noé',fh=1.15)
def arco(o):
    c=['#e2574c','#f0913a','#f5d24a','#6fbf5a','#4aa3d8','#5a6ad0','#9a5fc0']; g=''
    for i,q in enumerate(c):
        rx,ry=262-i*4.6,142-i*4.2; p=lambda a:(300+rx*math.cos(a),158-ry*math.sin(a)); x0,y0=p(math.radians(158)); x1,y1=p(math.radians(22)); g+=f'<path d="M{x0:.1f},{y0:.1f} A{rx:.1f},{ry:.1f} 0 0 1 {x1:.1f},{y1:.1f}" stroke="{q}" stroke-width="5" fill="none"/>'
    g=f'<g mask="url(#jdk)">{g}</g>'; return f'<g style="filter:blur(1.8px)" opacity="{o}"><g class="e3s" style="animation-duration:9s">{g}</g></g><g style="filter:blur(2.2px)" opacity="{o*.6}">{g}</g>'
MK='<linearGradient id="jdl" x1="0" y1="0" x2="0" y2="240" gradientUnits="userSpaceOnUse"><stop offset=".28" stop-color="#fff"/><stop offset=".44" stop-color="#000"/></linearGradient><mask id="jdk" maskUnits="userSpaceOnUse" x="0" y="0" width="600" height="240"><rect width="600" height="240" fill="url(#jdl)"/></mask>'
hx,hy,_=pt('arcoiris3','d','humo')
S3['arcoiris3']=scene('arcoiris3','jd',arco(.62)+smoke('jd',hx,hy,4,1)+birds(30,.4,5,3)+mo(74,n=6),arco(.42)+smoke('jd',hx,hy,4,1)+mo(74,'#ffcf86',8),'48% 62%',MK,alt='El arco en las nubes, señal del pacto de Dios con Noé',fh=1.2)
S3['babel3']=scene('babel3','je',birds(26,.4,7)+mo(75,n=7),stars(18,0,600,3,60,6)+mo(75,'#ffcf86',8),'50% 58%',alt='Construcción de la torre de Babel',fh=1.1)
ax,ay,_=pt('isaac3','d','abram')
S3['isaac3']=scene('isaac3','jf',rays('jf',ax-40,-50,260,8,48,86,3,.05)+mo(76,'#fff0c4',10),rays('jf',ax-40,-50,260,8,48,86,3,.05)+stars(12,200,600,3,30,6)+mo(76,'#ffcf86',9),'46% 62%',rgrad('jfr',ax-40,-50,250,'#fff0c4',.40),alt='Abraham oye la voz del ángel; el carnero está en el zarzal',fh=1.2)
bx,by,_=pt('escalera3','n','base'); 
S3['escalera3']=scene('escalera3','jg',*([halo('jg',bx+18,40,130)+rays('jg',bx+24,-20,280,12,62,118,3,.05)+stars(30,0,600,3,70,6)+motes(22,bx-50,bx+90,20,190,7,'#fff0c4',(.5,1.1),(-14,14),(-50,-16))]*2),'52% 58%',rgrad('jgr',bx+24,-20,270,'#fff0c4',.34),alt='Jacob duerme y ve una escalera con ángeles que suben y descienden')
MAP={('genesis',1):('eden3',[['Jehová Dios','2:18','l',L]]),
('genesis',3):('cainabel3',[['Jehová','4:6','l','left:22%;top:4%;max-width:40%'],['Jehová','4:9','l','left:22%;top:4%;max-width:40%'],['Caín','4:9','r','right:2%;top:4%;max-width:34%',2],['Jehová','4:10','l','left:22%;top:4%;max-width:40%'],['Caín','4:13','r','right:2%;top:4%;max-width:34%']]),
('genesis',5):('noe3',[['Dios','6:13','r',R_],['Dios','6:14','r',R_,None,1],['Jehová','7:1','r',R_]]),
('genesis',6):('arcoiris3',[['Dios','9:13','l','left:2%;top:3%;max-width:33%'],['Dios','9:15','l','left:2%;top:3%;max-width:33%']]),
('genesis',7):('babel3',[['Los hombres','11:4','l','left:3%;top:4%;max-width:36%'],['Jehová','11:7','r','right:3%;top:4%;max-width:32%',None,1]]),
('genesis',16):('isaac3',[['Isaac','22:7','r','right:2%;top:4%;max-width:40%'],['Abraham','22:8','l','left:2%;top:4%;max-width:24%'],['El ángel','22:12','r','right:2%;top:4%;max-width:40%'],['Abraham','22:14','r','right:2%;top:4%;max-width:40%']]),
('genesis',19):('escalera3',[['Jehová','28:15','l',L,None,1],['Jacob','28:16','l',L],['Jacob','28:17','l',L]])}
