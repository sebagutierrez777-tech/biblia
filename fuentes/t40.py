from t39 import *
TG={}; S3={}
x,y,_=pt('tronocordero3','d','trono'); a,b,_=pt('tronocordero3','d','cordero')
tr=lambda s:halo('q4a',x,y,130)+rays('q4a',x,y,320,22,0,360,s,.034)+halo('q4a',a,b-10,54)+mo(231,'#fff6da',20,(10,200))
S3['tronocordero3']=scene('tronocordero3','q4a',tr(4)+shimmer(14,200,400,212,238,4,'#ffffff',(10,40)),tr(5)+shimmer(14,200,400,212,238,4,'#cfd8ff',(10,40))+stars(18,0,600,3,60,5),'50% 54%',rgrad('q4ar',x,y,320,'#fff1c8',.40),alt='El trono de Dios, el Cordero y los ancianos que lo adoran',fh=1.0)
x,y,_=pt('reyreyes3','d','rey')
re=lambda s:halo('q4b',x,y-14,90)+rays('q4b',x+4,-40,360,16,20,160,s,.036)+mo(232,'#fff6da',18,(10,200))
S3['reyreyes3']=scene('reyreyes3','q4b',re(4),re(5)+stars(26,0,600,3,70,5),'48% 58%',rgrad('q4br',x+4,-40,360,'#fff1c8',.42),alt='El Rey de reyes viene sobre un caballo blanco con los ejércitos del cielo',fh=1.0)
B=J('trompetas3','d')['campana']; x,y,_=pt('trompetas3','d','angel')
on=lambda:''.join(f'<circle cx="{R(p[0])}" cy="{R(p[1])}" r="{9+j*7}" fill="none" stroke="#ffe9b0" stroke-width="1" opacity=".5" class="e3s" style="animation-delay:-{i*.7+j*1.1:.1f}s"/>' for i,p in enumerate(B) if 0<p[0]<600 for j in range(2))
tp=lambda s:rays('q4c',x,-60,340,14,30,150,s,.036)+on()+mo(233,'#fff1cf',18,(10,200))
S3['trompetas3']=scene('trompetas3','q4c',tp(4),tp(5)+stars(20,0,600,3,60,5),'50% 58%',rgrad('q4cr',x,-60,340,'#fff1c8',.34),alt='Los siete ángeles tocan sus trompetas',skip=tuple(range(5)))
S3['jesusensena3']=scene('jesusensena3','q4d',birds(26,.5,8)+mo(234,'#fff6dd',12)+rays('q4d',150,-70,330,7,58,100,4,.045),mo(234,'#ffcf86',12)+stars(16,0,600,3,40,5),'42% 58%',rgrad('q4dr',150,-70,330,'#ffedc4',.24),alt='Jesús enseña en el atrio del templo',fh=1.0)
S3['envia3']=scene('envia3','q4e',birds(24,.5,8)+mo(235,'#fff6dd',12)+rays('q4e',250,-70,330,7,62,108,4,.045),mo(235,'#d7ff9a',12)+stars(16,0,600,3,34,5),'50% 58%',rgrad('q4er',250,-70,330,'#ffedc4',.22),alt='Jesús envía a sus discípulos de dos en dos',fh=1.0)
x,y,_=pt('sanidades3','d','mano')
S3['sanidades3']=scene('sanidades3','q4f',halo('q4f',x,y,40)+mo(236,'#fff6dd',14),halo('q4f',x,y,46)+mo(236,'#ffcf86',14)+stars(6,270,330,3,30,5),'50% 62%',alt='Jesús sana a los enfermos',fh=1.0)
S3['cantares3']=scene('cantares3','q4g',birds(24,.5,8)+motes(20,60,560,30,200,7,'#f6b8c8',(.7,1.5),(-34,30),(26,64),(6,11)),motes(16,60,560,120,220,7,'#d7ff9a',(.5,.9),(-20,20),(-18,8))+motes(12,60,560,30,200,8,'#f6b8c8',(.7,1.4),(-34,30),(26,64),(6,11))+stars(18,0,600,3,36,5),'50% 60%',alt='El amado y la amada bajo la pérgola de vid en el huerto',fh=1.0)
POS={'tronocordero3':('l',L_(1,38,1)),'reyreyes3':('l',L_(2,76,1)),'trompetas3':('l u',L_(4,60,64)),'jesusensena3':('l',L_(2,62,1)),'envia3':('l',L_(4,76,1)),'sanidades3':('l',L_(18,72,1)),'cantares3':{'*':('l',L_(1,34,1)),'El amado':('r',Rr(1,34,1))}}
MAP=MAPDE(list(S3),POS)
