from t22 import *
TG={}; S3={}
TIT=dict(bautismo3='Mateo 3 · El bautismo de Jesús',getsemani3='Lucas 22 · Getsemaní',tumbavacia3='Mateo 28 · ¡Ha resucitado!',nicodemo3='Juan 3 · Nicodemo de noche',samaritana3='Juan 4 · La mujer samaritana',lavapies3='Juan 13 · Jesús lava los pies')
x,y,_=pt('bautismo3','d','paloma')
D=lambda o:halo('ga',x,y,62)+halo('ga',x,y,26,'e3g')+rays('ga',x,y-34,250,11,60,120,4,.06)+motes(16,x-70,x+70,y,y+110,3,'#fff6da',(.5,1.1),(-14,14),(10,44))
S3['bautismo3']=scene('bautismo3','ga',D(1)+shimmer(12,150,480,186,236,5,'#eefaf6',(8,26)),D(1)+shimmer(12,150,480,186,236,5,'#cfe0ff',(8,26))+stars(16,250,560,3,26,4),'52% 60%',rgrad('gar',x,y-34,230,'#fff3cf',.36),alt='Juan bautiza a Jesús en el Jordán y el Espíritu desciende como paloma',fh=1.1)
lx,ly,_=pt('getsemani3','n','luna'); jx,jy,_=pt('getsemani3','n','jesus')
S3['getsemani3']=scene('getsemani3','gb',halo('gb',lx,ly,60,'e3s','m')+rays('gb',jx-36,-30,210,7,66,94,3,.05)+lu(41),halo('gb',lx,ly,60,'e3s','m')+rays('gb',jx-36,-30,210,7,66,94,3,.05)+stars(20,120,420,3,60,7)+lu(41),'50% 62%',ML('gb')+rgrad('gbr',jx-36,-30,220,'#dfe9ff',.26),alt='Jesús ora de rodillas en Getsemaní mientras los discípulos duermen',fh=1.1)
lx,ly,_=pt('tumbavacia3','d','luz')
S3['tumbavacia3']=scene('tumbavacia3','gc',halo('gc',lx,ly,92)+rays('gc',lx,ly,240,12,120,235,6,.05)+mo(42,'#fff0c4',14)+birds(20,.4,5,3),halo('gc',lx,ly,110)+halo('gc',lx,ly,58,'e3g')+rays('gc',lx,ly,240,12,120,235,6,.05)+mo(43,'#ffe7ae',14)+stars(10,4,110,4,46,3),'58% 60%',rgrad('gcr',lx,ly,230,'#fff0cf',.30),alt='El ángel anuncia a las mujeres que Jesús ha resucitado',fh=1.1)
lx,ly,_=pt('nicodemo3','n','luna')
S3['nicodemo3']=scene('nicodemo3','gd',halo('gd',lx,ly,50,'e3s','m')+mo(44,'#ffdca0',7,(80,190)),halo('gd',lx,ly,56,'e3s','m')+stars(18,205,530,3,60,8)+mo(45,'#ffcf86',8,(80,190)),'50% 62%',ML('gd'),alt='Jesús conversa con Nicodemo de noche en la azotea',fh=1.05)
S3['samaritana3']=scene('samaritana3','ge',birds(24,.5,4)+mo(46,n=10),stars(20,150,450,3,40,5)+lu(47),'46% 62%',alt='Jesús habla con la mujer samaritana junto al pozo de Jacob',fh=1.1)
ax,ay,_=pt('lavapies3','n','agua')
S3['lavapies3']=scene('lavapies3','gf',mo(48,'#ffdca0',12,(60,180))+shimmer(3,ax-14,ax+14,ay-2,ay+3,4,'#fff1cf',(6,12)),mo(48,'#ffcf86',12,(60,180))+shimmer(3,ax-14,ax+14,ay-2,ay+3,4,'#fff1cf',(6,12)),'52% 65%',alt='Jesús lava los pies de Pedro',fh=1.05)
ps=lambda a,b,c:('getsemani3',[['Jesús',a,'l',L],['Jesús',b,'l',L]]+([['Jesús',c,'l',L]] if c else []))
SA='left:26%;top:3%;max-width:42%'; SB='right:29%;top:3%;max-width:42%'
MAP={('mateo',2):('bautismo3',[['Juan','3:14','l',L],['Jesús','3:15','r','right:2%;top:4%;max-width:38%'],['Voz de los cielos','3:17','r','right:2%;top:4%;max-width:38%']]),
('marcos',0):('bautismo3',[['Juan','1:7','l',L],['Voz de los cielos','1:11','r','right:2%;top:4%;max-width:38%']]),
('lucas',5):('bautismo3',[['Juan','3:16','l',L],['Voz del cielo','3:22','r','right:2%;top:4%;max-width:38%']]),
('juan',1):('bautismo3',[['Juan','1:29','l',L],['Juan','1:34','l',L,None,1]]),
('lucas',27):ps('22:42','22:46',None),('juan',33):('getsemani3',None),('marcos',20):ps('14:34','14:36',None),('mateo',28):ps('26:39','26:41',None),
('juan',37):('tumbavacia3',None),('marcos',23):('tumbavacia3',[['El joven','16:6','r',L]]),
('mateo',31):('tumbavacia3',[['El ángel','28:5','r',L],['El ángel','28:6','r',L,None,1],['Jesús','28:10','r',L]]),
('1pedro',0):('tumbavacia3',None),('1corintios',9):('tumbavacia3',None),
('juan',5):('nicodemo3',[['Nicodemo','3:2','r','right:2%;top:4%;max-width:30%'],['Jesús','3:3','l','left:2%;top:4%;max-width:30%'],['Nicodemo','3:4','r','right:2%;top:4%;max-width:30%'],['Jesús','3:5','l','left:2%;top:4%;max-width:30%'],['Jesús','3:16','l','left:2%;top:4%;max-width:30%',None,1]]),
('juan',7):('samaritana3',[['Jesús','4:7','l',L],['La mujer','4:9','r','right:31%;top:4%;max-width:40%'],['Jesús','4:10','l',L],['La mujer','4:15','r','right:31%;top:4%;max-width:40%'],['Jesús','4:26','l',L]]),
('juan',26):('lavapies3',[['Pedro','13:6','r',R_],['Jesús','13:7','l',L],['Pedro','13:9','r',R_],['Jesús','13:14','l',L,None,1]])}
