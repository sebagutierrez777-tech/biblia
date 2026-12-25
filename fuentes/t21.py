from t20 import *
TG=dict(sinagogad=.38,sanedrind=.38,romad=.38,aposentoaltod=.36,orandod=.36)
TIT=dict(doce='Lucas 6 · Los doce',sinagoga='Lucas 4 · En la sinagoga de Nazaret',ninos='Marcos 10 · Dejad a los niños venir a mí',aposentoalto='Juan 14 · En el aposento alto',pastor='Juan 10 · El buen pastor',pan='Marcos 6 · Cinco panes y dos peces',orando='Hechos 1 · Unánimes en oración',sermon='Hechos 2 · El primer sermón de Pedro',sanedrin='Hechos 4 · Ante el Sanedrín',mileto='Hechos 20 · Despedida en Mileto',agripa='Hechos 26 · Pablo ante el rey Agripa',roma='Hechos 28 · El evangelio en Roma')
S3={}
mo=lambda s,c='#fff2cf',n=10,y=(60,200):motes(n,80,540,y[0],y[1],s,c,(.4,.85),(-16,20),(-26,6))
lu=lambda s:motes(9,40,570,150,225,s,'#d7ff9a',(.5,.9),(-20,20),(-18,8))
S3['doce']=scene('doce','ea',birds(26,.5,5)+mo(4),stars(34,0,600,3,60,5)+lu(6),'46% 65%',alt='Jesús enseña a los doce en el monte')
S3['pastor']=scene('pastor','eb',birds(24,.5,11)+mo(5),stars(34,0,600,3,55,6)+lu(8),'40% 68%',alt='El buen pastor con sus ovejas')
j=pt('sinagoga','d','rollo')
S3['sinagoga']=scene('sinagoga','ec',rays('ec',-10,10,480,7,8,42,4,.05)+mo(6,n=16),mo(7,'#ffc777',8),f'{j[0]/6:.0f}% 60%',rgrad('ecr',-10,10,470,'#ffedc4',.30),alt='Jesús lee el rollo de Isaías en la sinagoga de Nazaret',fh=1.25)
S3['ninos']=scene('ninos','ed',birds(20,.4,8,3)+mo(8,n=14),stars(8,345,372,4,50,3)+lu(4),'50% 62%',skip=(1,),alt='Jesús recibe a los niños')
j=pt('aposentoalto','d','jesus')
S3['aposentoalto']=scene('aposentoalto','ee',halo('ee',j[0],j[1],120)+mo(9,'#ffdca0',12,(90,180)),halo('ee',j[0],j[1],120)+mo(9,'#ffc777',12,(90,180)),'50% 60%',alt='Jesús con sus discípulos en el aposento alto',fh=1.2)
S3['pan']=scene('pan','ef',birds(20,.45,9)+rays('ef',272,-70,250,7,68,112,5,.05)+mo(3),stars(34,0,600,3,55,8)+rays('ef',272,-70,250,7,68,112,5,.05)+lu(9),'46% 62%',rgrad('efr',272,-70,260,'#fff3d2',.26),alt='Jesús bendice los panes ante la multitud')
l=pt('orando','d','luz')
S3['orando']=scene('orando','eg',halo('eg',l[0],l[1]+20,170)+mo(12,'#ffdca0',14),halo('eg',l[0],l[1]+20,170)+mo(12,'#ffc777',14),'50% 65%',alt='Los discípulos perseveran unánimes en oración',fh=1.15)
S3['sermon']=scene('sermon','eh',rays('eh',40,-30,430,6,26,58,4,.05)+mo(13),mo(14,'#ffc777',8),'48% 45%',rgrad('ehr',40,-30,420,'#ffedc4',.24),alt='Pedro predica en Jerusalén')
S3['sanedrin']=scene('sanedrin','ei',rays('ei',-10,0,470,6,14,46,9,.05)+mo(15),mo(16,'#ffc777',8),'46% 70%',rgrad('eir',-10,0,460,'#ffedc4',.28),alt='Pedro y Juan ante el Sanedrín')
lx,ly,_=pt('mileto','n','luna')
S3['mileto']=scene('mileto','ej',birds(24,.5,4)+mo(17,n=6),stars(30,0,400,3,55,8)+halo('ej',lx,ly,72,'e3s','m')+shimmer(8,196,222,118,185,6,'#cfe0ff',(5,12)),'42% 72%',ML('ej'),alt='Pablo ora de rodillas con los ancianos de Éfeso')
S3['agripa']=scene('agripa','ek',birds(26,.32,6,3)+mo(18,n=8),stars(18,160,430,3,80,4)+mo(19,'#ffc777',8),'38% 65%',alt='Pablo habla ante el rey Agripa')
S3['roma']=scene('roma','el',rays('el',255,40,330,6,20,70,5,.06)+mo(20,n=12),mo(21,'#ffc777',9),'42% 68%',rgrad('elr',255,40,330,'#ffedc4',.24),alt='Pablo enseña en su casa alquilada en Roma',fh=1.2)
ca=[['Jesús','14:1','l',L],['Tomás','14:5','r',R_],['Jesús','14:6','l',L],['Felipe','14:8','r',R_],['Jesús','14:9','l',L]]
MAP={('lucas',9):('doce',[['Jesús','6:20','r',R_],['Jesús','6:27','r',R_],['Jesús','6:31','r',R_,None,1],['Jesús','6:36','r',R_]]),
('marcos',3):('doce',[['Jesús','3:33','r',R_],['Jesús','3:35','r',R_]]),
('lucas',6):('sinagoga',[['Jesús','4:18','l',C_],['Jesús','4:21','l',C_],['La gente','4:22','r',R_],['Jesús','4:24','l',C_]]),
('marcos',14):('ninos',[['Jesús','10:14','l',C_],['Jesús','10:15','l',C_]]),
('mateo',19):('ninos',[['Jesús','18:3','l',C_],['Jesús','18:10','l',C_],['Jesús','18:14','l',C_]]),
('juan',28):('aposentoalto',ca),
('juan',27):('aposentoalto',[['Jesús','13:34','l',L],['Pedro','13:36','r',R_],['Pedro','13:37','r',R_],['Jesús','13:38','l',L]]),
('juan',19):('pastor',[['Jesús','10:9','r',R_],['Jesús','10:11','r',R_],['Jesús','10:14','r',R_]]),
('marcos',8):('pan',[['Los discípulos','6:35','l',L],['Jesús','6:37','r',R_],['Jesús','6:38','r',R_]]),
('hechos',1):('orando',None),
('hechos',3):('sermon',[['Pedro','2:14','r',R_],['Pedro','2:36','r',R_],['El pueblo','2:37','l',L],['Pedro','2:38','r',R_]]),
('hechos',6):('sanedrin',[['El concilio','4:7','r',R_],['Pedro','4:12','l',L],['Pedro y Juan','4:19','l',L],['Pedro y Juan','4:20','l',L]]),
('hechos',31):('mileto',[['Pablo','20:24','l',L],['Pablo','20:32','l',L],['Pablo','20:35','l',L]]),
('hechos',36):('agripa',[['Agripa','26:1','r',R_],['Festo','26:24','r',R_],['Pablo','26:25','l',L],['Pablo','26:27','l',L],['Agripa','26:28','r',R_],['Pablo','26:29','l',L]]),
('hechos',39):('roma',[['Pablo','28:28','l',L]])}
