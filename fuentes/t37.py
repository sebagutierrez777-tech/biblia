from t36 import *
from mapa import MAPDE
TG={}; S3={}
x,y,_=pt('pablocarta3','d','lampara'); px,py,_=pt('pablocarta3','d','pablo')
S3['pablocarta3']=scene('pablocarta3','q1a',halo('q1a',x,y,70)+mo(201,'#f3e2bf',14),halo('q1a',x,y,84)+mo(201,'#ffcf86',14),'46% 60%',alt='Pablo escribe una carta encadenado a un soldado, a la luz de la lámpara',fh=1.1)
S3['iglesiacasa3']=scene('iglesiacasa3','q1b',mo(202,'#f6e4c0',14),mo(202,'#ffcf86',14),'49% 60%',alt='La carta del apóstol se lee en voz alta a la iglesia reunida en una casa',fh=1.0)
x,y,_=pt('agora3','d','fuente')
S3['agora3']=scene('agora3','q1c',birds(26,.5,5)+shimmer(6,x-22,x+22,y-2,y+4,3,L=(5,14))+motes(8,60,560,120,210,7,'#fff6dd',(.4,.8)),stars(16,120,480,3,50,7)+shimmer(6,x-22,x+22,y-2,y+4,3,'#ffd9a0',(5,14))+mo(203,'#ffcf86',10),'38% 62%',alt='Pablo anuncia a Cristo en la plaza de una ciudad griega',fh=1.0)
def polvo(x,y,n,col,s=1): return '<g style="filter:blur(2.4px)">'+''.join(f'<ellipse cx="{R(x-i*9)}" cy="{R(y-3-(i%3)*3)}" rx="{R((13+i%3*5)*s)}" ry="{R((5+i%2*2)*s)}" fill="{col}" opacity=".34" class="e3h" style="animation-delay:-{i*.9:.1f}s;animation-duration:{4+i%3}s"/>' for i in range(n))+'</g>'
x,y,_=pt('carrera3','d','polvo'); a,b,_=pt('carrera3','d','polvo2'); c,d,_=pt('carrera3','d','corona')
S3['carrera3']=scene('carrera3','q1d',polvo(x,y-4,7,'#e6cfa4')+polvo(a+30,b-8,6,'#e6cfa4')+halo('q1d',c,d,20)+birds(24,.5,8),polvo(x,y-4,7,'#d8b48a')+polvo(a+30,b-8,6,'#d8b48a')+halo('q1d',c,d,24)+stars(18,0,600,3,44,9),'56% 60%',alt='Los atletas corren en el estadio hacia la meta, donde espera la corona',fh=1.0)
x,y,_=pt('armadura3','d','alba'); ex,ey,_=pt('armadura3','d','espada'); sx,sy,_=pt('armadura3','d','escudo')
ar=lambda s:rays('q1e',x-60,-30,420,8,14,60,s,.045)+halo('q1e',ex,ey,18)+halo('q1e',sx,sy,26)+mo(205,'#f6e4c0',12)
S3['armadura3']=scene('armadura3','q1e',ar(4),halo('q1e',ex,ey,16)+halo('q1e',sx,sy,26)+mo(205,'#ffcf86',12),'46% 60%',rgrad('q1er',x-60,-30,420,'#ffedc4',.26),alt='Un soldado romano con su armadura completa, como la que describe Pablo',fh=1.0)
x,y,_=pt('alfarero3','d','vasija')
gi=lambda col:''.join(f'<ellipse cx="{R(x)}" cy="{R(y+17+i*2)}" rx="{26-i*4}" ry="{5-i}" fill="none" stroke="{col}" stroke-width="1.1" stroke-dasharray="{14-i*3} {9+i*2}" opacity=".42" class="e3r" style="animation-duration:{1.3+.3*i}s"/>' for i in range(3))
S3['alfarero3']=scene('alfarero3','q1f',halo('q1f',x,y,30)+gi('#f0dcbc')+mo(206,'#f0dcbc',14),halo('q1f',x,y,34)+gi('#ffcf9a')+mo(206,'#ffcf86',14),'42% 62%',alt='El alfarero vuelve a formar la vasija sobre la rueda mientras Jeremías observa',fh=1.0)
x,y,_=pt('bautizo3','d','agua')
ba=lambda s,c:rays('q1g',320,-60,300,7,66,114,s,.045)+shimmer(34,40,570,178,238,5,c,(10,44))+''.join(f'<ellipse cx="{R(x-18)}" cy="{R(y-6)}" rx="{34+i*16}" ry="{4+i*2}" fill="none" stroke="{c}" stroke-width=".9" opacity=".5" class="e3s" style="animation-delay:-{i*1.3:.1f}s"/>' for i in range(3))
S3['bautizo3']=scene('bautizo3','q1g',ba(4,'#f2fbff')+birds(26,.5,4),ba(5,'#cfe0ff')+stars(14,60,540,3,40,7),'50% 60%',rgrad('q1gr',320,-60,300,'#fff1cf',.26),alt='Un creyente es bautizado en el río ante la iglesia',fh=1.0)
POS={'pablocarta3':('l',L_(35,34,1)),'iglesiacasa3':('l',L_(10,80,1)),'agora3':('l',L_(2,44)),'carrera3':('l',L_(2,60,1)),'armadura3':('r',Rr(2,44)),'alfarero3':('l',L_(30,66,1)),'bautizo3':('l',L_(2,76,1))}
MAP={**MAPDE('viejas'),**MAPDE(list(S3),POS)}
