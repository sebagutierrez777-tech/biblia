from t35 import *
TG={}; S3={}
x,y,_=pt('esteban3','d','esteban')
es=lambda s:rays('ta',x-20,-70,300,14,62,112,s,.05)+halo('ta',x-16,14,80)+motes(18,x-60,x+50,10,150,s,'#fff6da',(.5,1.1),(-10,12),(10,40))
S3['esteban3']=scene('esteban3','ta',es(4),es(5)+stars(8,0,280,3,30,5)+mo(170,'#ffcf86',6),'44% 58%',rgrad('tar',x-20,-70,310,'#fff1c8',.55),alt='Esteban ora de rodillas y ve los cielos abiertos',fh=1.1,skip=(('n',0),('n',1)))
x,y,_=pt('pedrocarcel3','d','angel')
pc=lambda s:halo('tb',x,y,96)+rays('tb',x,y,200,18,0,360,s,.032)+motes(18,x-80,x+70,30,210,s,'#fff6da',(.5,1.1),(-14,14),(-40,-12))
S3['pedrocarcel3']=scene('pedrocarcel3','tb',pc(4)+stars(8,210,430,6,60,5),pc(5)+stars(12,210,430,6,60,5),'50% 58%',rgrad('tbr',x,y,200,'#fff1c8',.34),alt='El ángel despierta a Pedro y las cadenas se le caen de las manos',fh=1.1)
S3['eutico3']=scene('eutico3','tc',mo(172,'#ffcf86',12),mo(172,'#ffcf86',12)+stars(10,0,200,3,30,5),'48% 62%',alt='Pablo abraza a Eutico, que está vivo, al pie de la casa de Troas',fh=1.1)
x,y,_=pt('malta3','d','humo')
S3['malta3']=scene('malta3','td',smoke('td',x,y-8,5,1)+lluv(26,'#e6eef2',.26,8)+mo(173,'#ffb45a',8),smoke('td',x,y-8,5,1)+lluv(26,'#a9c0ea',.24,8)+mo(173,'#ffb45a',10),'46% 60%',alt='Pablo junto a la fogata en Malta con la víbora prendida en su mano',fh=.7)
x,y,_=pt('patmos3','d','jesus')
pa_=lambda s:halo('te',x,y-14,110)+rays('te',x,y-20,260,22,0,360,s,.034)+motes(20,x-120,x+120,40,210,s,'#fff6da',(.5,1.1),(-14,14),(-40,-14))
S3['patmos3']=scene('patmos3','te',pa_(4)+shimmer(14,60,560,112,168,4,'#ffe9c4',(8,28)),pa_(5)+shimmer(14,60,560,112,168,4,'#a9c0ea',(8,28))+stars(22,0,600,3,60,5),'52% 55%',rgrad('ter',x,y-20,260,'#fff1c8',.40),alt='Juan cae a los pies de Jesucristo glorificado entre los siete candeleros en Patmos',fh=1.1)
S3['cuevasaul3']=scene('cuevasaul3','tf',mo(175,'#f0dfbd',14),mo(175,'#ffcf86',12),'50% 58%',alt='David muestra a Saúl la orilla del manto que cortó en la cueva',fh=1.1)
x,y,_=pt('dagon3','d','arca')
da=lambda s:halo('tg',x,y,74)+rays('tg',x,y-6,150,14,0,360,s,.03)+mo(176,'#ffe2a0',12,(20,200))
S3['dagon3']=scene('dagon3','tg',da(4),da(5),'54% 60%',rgrad('tgr',x,y-6,150,'#fff1c8',.30),alt='La imagen de Dagón caída delante del arca de Jehová',fh=1.1,skip=(1,))
MAP={('hechos',10):('esteban3',[['Esteban','7:56','l',L_(33,48,1)],['Esteban','7:59','l',L_(33,44,1)],['Esteban','7:60','l',L_(33,48,1)]]),
('hechos',18):('pedrocarcel3',[['El ángel','12:7','l',L_(62,28)],['El ángel','12:8','l',L_(62,34),2],['Pedro','12:11','l',L_(2,44)]]),
('hechos',30):('eutico3',[['Pablo','20:10','l',L_(49,34,27)]]),
('hechos',38):('malta3',[['Los naturales','28:4','r',Rr(1,56,1)]]),
('apocalipsis',0):('patmos3',[['Jesucristo','1:17','l',L_(1,40)],['Jesucristo','1:18','l',L_(1,44),None,1]]),
('1samuel',7):('cuevasaul3',[['David','24:6','l',L_(51,46,1)],['David','24:10','l',L_(51,46,1)],['Saúl','24:17','l',L_(4,42)]]),
('1samuel',2):('dagon3',[['Los de Asdod','5:7','l',L_(2,46)]])}
