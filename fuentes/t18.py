from g3 import *
TG={}
TIT=dict(creacion='Génesis 1 · En el principio',abram15='Génesis 15 · Cuenta las estrellas',josehermanos='Génesis 45 · Yo soy José',gloria='Éxodo 33 · Muéstrame tu gloria',josue24='Josué 24 · Yo y mi casa serviremos a Jehová',torbellino='Job 38 · Jehová responde desde el torbellino',betesda='Juan 5 · El estanque de Betesda',ciego='Juan 9 · El ciego de nacimiento',virgenes='Mateo 25 · Las diez vírgenes',publicano='Lucas 18 · El fariseo y el publicano',oracion17='Juan 17 · La oración de Jesús',areopago='Hechos 17 · Pablo en el Areópago')
def pt(k,m,n,i=0): return J(k,m)[n][i]
S3={}
x,y,_=pt('creacion','d','sol'); lx,ly,_=pt('creacion','n','luna')
S3['creacion']=scene('creacion','ca',halo('ca',x,y,150)+halo('ca',x,y,62,'e3g')+rays('ca',x,y,330,16,0,360,3,.045)+shimmer(34,150,480,164,238,4,'#ffe2a6',(8,40)),stars(46,0,600,4,150,5)+halo('ca',lx,ly,80,'e3s','m')+shimmer(26,120,300,164,236,6,'#cfe0ff',(8,30)),f'{x/6:.0f}% {y/2.4:.0f}%',rgrad('car',x,y,320,'#ffdf9e',.34)+'<radialGradient id="cam"><stop offset="0" stop-color="#cfe0ff" stop-opacity=".5"/><stop offset="1" stop-color="#9db9ee" stop-opacity="0"/></radialGradient>',alt='Dios separa la luz de las tinieblas sobre el mar')
c=pt('abram15','n','carpa')
S3['abram15']=scene('abram15','cb',stars(14,0,600,3,60,7)+halo('cb',c[0],c[1],70),stars(70,0,600,3,105,8)+halo('cb',c[0],c[1],90),'30% 70%',alt='Abram mira las estrellas junto a su tienda')
S3['josehermanos']=scene('josehermanos','cc',rays('cc',60,-10,330,5,34,62,9,.05)+motes(16,60,330,60,190,3,'#fff0cc',(.4,.9),(-14,14),(-26,10)),motes(8,40,560,120,200,4,'#ffc777',(.4,.8)),'40% 55%',rgrad('ccr',60,-10,330,'#ffe9bd',.30),alt='José se da a conocer a sus hermanos en Egipto')
g=pt('gloria','d','gloria')
gl=lambda n:halo('cd',g[0],g[1],190 if n else 170)+halo('cd',g[0],g[1],90,'e3g')+rays('cd',g[0],g[1],470,18,95,265,11,.04)+motes(26,170,560,60,220,12,'#ffe9b0',(.5,1.3),(-60,-10),(-34,6))
S3['gloria']=scene('gloria','cd',gl(0),gl(1)+stars(16,430,600,3,60,3),'32% 75%',rgrad('cdr',g[0],g[1],450,'#ffe2a0',.42),alt='Moisés en la hendidura de la peña mientras pasa la gloria de Dios')
S3['josue24']=scene('josue24','ce',birds(34,.55,6)+motes(10,120,520,90,190,5,'#fff6d8',(.4,.8)),stars(20,150,420,4,70,4)+motes(9,60,560,140,220,6,'#d7ff9a',(.5,.9),(-20,20),(-18,8)),'30% 70%',alt='Josué y el pueblo junto a la piedra de testimonio bajo la encina')
b=pt('torbellino','d','base')
def dust(col): return '<g style="filter:blur(1.8px)">'+''.join(f'<ellipse cx="{R(b[0])}" cy="{R(b[1]+dy)}" rx="{rx}" ry="{ry}" fill="none" stroke="{col}" stroke-width="{w*2.2}" stroke-dasharray="{da}" stroke-linecap="round" opacity="{o}" class="e3r" style="animation-duration:{du}s"/>' for dy,rx,ry,w,da,o,du in [(0,46,6,1.6,'30 14 8 8',.5,1.5),(4,64,9,1.2,'18 22',.38,2.0),(-10,30,4,1.4,'22 8',.45,1.1),(-34,26,4.4,1.3,'20 10 6 4',.35,1.0),(-62,31,5,1.3,'26 14',.3,1.1),(-92,42,6,1.3,'30 10',.26,1.3)])+'</g>'+motes(26,b[0]-60,b[0]+60,b[1]-30,b[1]+6,9,col,(.5,1.4),(-60,60),(-80,-20),(1.6,3.6))
bolt=lambda x,h,d,s:f'<g class="e3l" style="animation-delay:-{d}s"><rect width="600" height="240" fill="#cfdcff" opacity=".20"/><path d="M{x},0 l{-7*s},{h*.2:.0f} l{9*s},{h*.13:.0f} l{-12*s},{h*.24:.0f} l{8*s},{h*.12:.0f} l{-9*s},{h*.31:.0f} M{x+2*s},{h*.33:.0f} l{14*s},{h*.17:.0f} l{-3*s},{h*.12:.0f} l{12*s},{h*.16:.0f}" fill="none" stroke="#f2f6ff" stroke-width="1.7" stroke-linejoin="round" style="filter:drop-shadow(0 0 5px #9db8ff)"/></g>'
S3['torbellino']=scene('torbellino','cf',dust('#e6d3b6')+bolt(452,118,0,1)+bolt(118,96,4.4,-1),dust('#b9c8ec')+bolt(452,118,0,1)+bolt(118,96,4.4,-1)+bolt(560,90,6.5,1),'30% 78%',alt='Job escucha a Jehová desde el torbellino')
S3['betesda']=scene('betesda','cg',shimmer(9,205,282,185,203,3,L=(6,16))+shimmer(14,368,505,185,203,8,L=(6,20))+motes(8,120,520,60,170,4,'#fff6dd',(.4,.8)),shimmer(6,205,282,185,203,3,'#ffcf8a',L=(6,16))+shimmer(9,368,505,185,203,8,'#ffcf8a',L=(6,20)),'32% 70%',alt='Jesús habla con el enfermo junto al estanque de Betesda')
S3['ciego']=scene('ciego','ch',rays('ch',40,-20,420,5,22,52,4,.04)+motes(12,100,480,50,190,5,'#fff2cf',(.4,.9),(-14,20),(-24,6)),stars(10,215,375,4,48,3),'40% 72%',rgrad('chr',40,-20,420,'#ffedc4',.22),alt='Jesús pone la mano sobre el ciego de nacimiento')
pu=pt('virgenes','n','puerta')
S3['virgenes']=scene('virgenes','ci',halo('ci',pu[0],pu[1],120),halo('ci',pu[0],pu[1],150)+halo('ci',pu[0],pu[1],80,'e3g'),'62% 65%',alt='Las vírgenes con sus lámparas esperan al esposo',fh=1.25)
h=pt('publicano','d','humo')
S3['publicano']=scene('publicano','cj',smoke('cj',h[0],h[1],4,1)+birds(26,.5,3),smoke('cj',h[0],h[1],4,1),'70% 70%',skip=(0,),alt='El fariseo y el publicano oran en el templo')
j=pt('oracion17','n','jesus')
S3['oracion17']=scene('oracion17','ck',rays('ck',j[0],-60,240,7,70,110,5,.05)+motes(12,100,330,40,190,5,'#ffe6c0',(.4,.9)),stars(38,150,600,3,80,6)+halo('ck',222,38,70,'e3s','m')+rays('ck',j[0],-60,240,7,70,110,5,.05),f'{j[0]/6:.0f}% 65%',rgrad('ckr',j[0],-60,250,'#fff0cf',.30)+'<radialGradient id="ckm"><stop offset="0" stop-color="#cfe0ff" stop-opacity=".5"/><stop offset="1" stop-color="#9db9ee" stop-opacity="0"/></radialGradient>',alt='Jesús ora con los ojos alzados al cielo junto a sus discípulos')
S3['areopago']=scene('areopago','cl',birds(26,.55,9)+motes(9,80,540,90,200,6,'#fff6d8',(.4,.8)),stars(34,0,320,3,80,9),'27% 68%',alt='Pablo habla en el Areópago frente a la Acrópolis')
L='left:3%;top:4%;max-width:44%'; R_='right:3%;top:4%;max-width:44%'; C_='left:28%;top:4%;max-width:44%'
MAP={('genesis',0):('creacion',[['Dios','1:3','l',L],['Dios','1:14','l',L],['Dios','1:26','l',L]]),
('genesis',10):('abram15',[['Jehová','15:1','r',R_],['Abram','15:2','l',C_],['Jehová','15:5','r',R_]]),
('genesis',28):('josehermanos',[['José','45:3','l',C_],['José','45:4','l',C_,2],['José','45:5','l',C_]]),
('exodo',17):('gloria',[['Jehová','33:14','r',C_],['Moisés','33:18','l',C_],['Jehová','33:20','r',C_],['Jehová','33:22','r',C_]]),
('josue',8):('josue24',[['Josué','24:15','l',C_],['El pueblo','24:16','r',R_],['El pueblo','24:24','r',R_],['Josué','24:27','l',C_]]),
('job',7):('torbellino',[['Jehová','38:3','r',R_],['Jehová','38:4','r',R_],['Jehová','38:35','r',R_]]),
('juan',9):('betesda',[['Jesús','5:6','l',C_],['Jesús','5:8','l',C_]]),
('juan',18):('ciego',[['Los discípulos','9:2','l',L],['Jesús','9:3','l',C_],['Jesús','9:5','l',C_],['Jesús','9:7','l',C_],['El que era ciego','9:38','r',R_]]),
('mateo',26):('virgenes',[['Una voz','25:6','r',R_],['Las insensatas','25:8','l',L],['Las prudentes','25:9','l',C_],['Jesús','25:13','l',C_]]),
('lucas',22):('publicano',[['El fariseo','18:11','l',C_],['El publicano','18:13','r',R_],['Jesús','18:14','l',C_]]),
('juan',32):('oracion17',[['Jesús','17:1','l',C_],['Jesús','17:3','l',C_,None,1],['Jesús','17:17','l',C_],['Jesús','17:21','l',C_]]),
('hechos',26):('areopago',[['Los atenienses','17:19','r',R_],['Pablo','17:22','l',C_],['Pablo','17:24','l',C_],['Otros','17:32','r',R_]])}
if __name__=='__main__': print(sum(len(v) for v in S3.values()))
