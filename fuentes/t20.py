from t18 import *
from t18 import L,R_,C_
TG={}
TIT=dict(maria='Éxodo 15 · El cántico de Moisés y María',pacto='Éxodo 24 · La sangre del pacto',tabernaculo='Éxodo 40 · La gloria llena el tabernáculo',esdras='Nehemías 8 · Esdras lee la ley',danielora='Daniel 9 · La oración de Daniel',pactodavid='2 Samuel 7 · David delante de Jehová')
S3={}
lx,ly,_=pt('maria','n','luna'); ML=lambda p:f'<radialGradient id="{p}m"><stop offset="0" stop-color="#cfe0ff" stop-opacity=".5"/><stop offset="1" stop-color="#9db9ee" stop-opacity="0"/></radialGradient>'
S3['maria']=scene('maria','da',birds(22,.55,7),stars(30,0,600,3,60,5)+halo('da',lx,ly,72,'e3s','m')+shimmer(9,196,232,124,200,6,'#cfe0ff',(5,12)),'50% 70%',ML('da'),alt='María y las mujeres danzan con panderos junto al mar')
c=pt('pacto','d','cumbre'); h=pt('pacto','d','humo')
nube=lambda col,o:'<g style="filter:blur(5px)">'+''.join(f'<ellipse cx="{R(c[0]+dx)}" cy="{R(c[1]+dy)}" rx="{rx}" ry="{ry}" fill="{col}" opacity="{o}" class="e3s" style="mix-blend-mode:normal;animation-duration:{du}s;animation-delay:-{du/2}s"/>' for dx,dy,rx,ry,du in ((0,0,74,13,9),(-40,7,58,10,7),(46,5,62,11,8),(8,-11,48,11,6)))+'</g>'
S3['pacto']=scene('pacto','db',nube('#efe9e2',.8)+halo('db',c[0],c[1],70)+halo('db',c[0],c[1]-2,30,'e3g')+smoke('db',h[0],h[1],4,1.1),nube('#8a6a62',.7)+halo('db',c[0],c[1],120,'e3g','g')+halo('db',c[0],c[1],50,'e3s')+bolt(int(c[0]-46),int(c[1]),2,1)+smoke('db',h[0],h[1],3,1.1),'42% 72%',alt='Moisés lee el libro del pacto al pie del Sinaí')
k=pt('tabernaculo','d','columna'); k2=pt('tabernaculo','d','cima'); h=pt('tabernaculo','d','humo')
col=lambda cl,mode,o:'<g style="filter:blur(4px)">'+''.join(f'<ellipse cx="{R(k[0]+dx)}" cy="{R(k[1]-i*13)}" rx="{26+i*2.2:.0f}" ry="13" fill="{cl[i%len(cl)]}" opacity="{o}" class="e3s" style="mix-blend-mode:{mode};animation-duration:{2.4+i*.35 if mode=="screen" else 6+i*.7:.1f}s;animation-delay:-{i*.8:.1f}s"/>' for i,dx in enumerate((0,-7,6,-5,8,-4,5,0)))+'</g>'
S3['tabernaculo']=scene('tabernaculo','dc',col(['#ffffff','#f4efe6'],'normal',.55)+smoke('dc',h[0],h[1],3,.8),col(['#ff9a2e','#ffcf6a','#ff6a1c'],'screen',.75)+halo('dc',k[0],k[1]-20,150,'e3g','g')+motes(24,k[0]-40,k[0]+40,k[1]-60,k[1]+10,4,'#ffc777',(.5,1.1),(-24,24),(-60,-24),(2.4,5)),'50% 60%',alt='La nube y el fuego de Jehová sobre el tabernáculo')
S3['esdras']=scene('esdras','dd',rays('dd',40,-30,460,6,28,60,4,.05)+motes(12,120,500,40,180,5,'#fff2cf',(.4,.9),(-14,20),(-24,6)),motes(6,150,450,60,160,5,'#ffc777',(.4,.8)),'50% 40%',rgrad('ddr',40,-30,440,'#ffedc4',.22),alt='Esdras lee el libro de la ley ante el pueblo')
a=pt('danielora','d','angel')
S3['danielora']=scene('danielora','de',halo('de',a[0],a[1]-6,120)+rays('de',a[0],a[1]-14,150,14,0,360,5,.06)+motes(14,a[0]-60,a[0]+50,a[1]-50,a[1]+70,6,'#fff0c4',(.5,1.1)),halo('de',a[0],a[1]-6,140)+rays('de',a[0],a[1]-14,160,14,0,360,5,.06)+motes(14,a[0]-60,a[0]+50,a[1]-50,a[1]+70,6,'#fff0c4',(.5,1.1)),'60% 65%',rgrad('der',a[0],a[1]-14,150,'#fff0cf',.32),alt='Gabriel habla con Daniel mientras ora')
q=pt('pactodavid','d','arca')
AR=halo('df',q[0],q[1]-6,110)+halo('df',q[0],q[1]-6,54,'e3g')+rays('df',q[0],q[1]-8,170,16,0,360,7,.05)+motes(14,q[0]-80,q[0]+80,q[1]-50,q[1]+60,6,'#fff0c4',(.5,1))
S3['pactodavid']=scene('pactodavid','df',AR,AR,'58% 60%',rgrad('dfr',q[0],q[1]-8,170,'#fff0cf',.28),alt='El rey David delante de Jehová, junto al arca',fh=1.2)
MAP={('exodo',7):('maria',[['María','15:21','l',C_],['Moisés y el pueblo','15:1','r',R_],['Moisés y el pueblo','15:2','r',R_]]),
('exodo',12):('pacto',[['El pueblo','24:3','r',R_],['El pueblo','24:7','r',R_],['Moisés','24:8','l',C_]]),
('exodo',18):('tabernaculo',None),
('nehemias',2):('esdras',[['El pueblo','8:6','r',R_],['Los levitas','8:9','l',L],['Nehemías','8:10','l',L]]),
('daniel',6):('danielora',[['Daniel','9:4','l',L],['Daniel','9:19','l',L],['Gabriel','9:22','r',C_],['Gabriel','9:23','r',C_]]),
('2samuel',2):('pactodavid',[['Jehová','7:16','r',R_],['David','7:18','l',L],['David','7:22','l',L],['David','7:28','l',L]])}
