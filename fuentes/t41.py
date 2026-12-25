from t40 import *
TG={}; S3={}
x,y,_=pt('cenaiglesia3','d','pan')
S3['cenaiglesia3']=scene('cenaiglesia3','q5a',halo('q5a',x,y,38)+mo(241,'#f6e4c0',14),halo('q5a',x,y,42)+mo(241,'#ffcf86',14)+stars(6,232,368,14,50,5),'50% 58%',alt='La iglesia parte el pan en una casa y comparte con los necesitados',fh=1.0)
S3['babilonia3']=scene('babilonia3','q5b',shimmer(26,150,560,150,186,4,'#e8f4fa',(8,34))+birds(20,.5,8)+mo(242,'#fff1cf',10),shimmer(26,150,560,150,186,4,'#ffc88a',(8,34))+mo(242,'#d7ff9a',12)+stars(6,420,560,2,24,5),'50% 60%',alt='Los cautivos junto a los ríos de Babilonia, con las arpas colgadas en los sauces',fh=1.0)
x,y,_=pt('rollo3','d','lampara')
S3['rollo3']=scene('rollo3','q5c',rays('q5c',40,-10,420,6,16,52,4,.045)+halo('q5c',x,y,54)+mo(243,'#fff1cf',14),halo('q5c',x,y,70)+mo(243,'#ffcf86',14)+stars(5,76,182,18,50,5),'50% 60%',rgrad('q5cr',40,-10,420,'#ffedc4',.24),alt='El profeta dicta la palabra de Jehová y el escriba la copia en el rollo',fh=1.0)
x,y,_=pt('reino3','d','nino')
S3['reino3']=scene('reino3','q5d',rays('q5d',x-80,-80,360,8,56,96,4,.045)+shimmer(18,40,580,156,170,4,'#f2fbff',(8,30))+birds(20,.5,8)+mo(244,'#fff6dd',14),shimmer(18,40,580,156,170,4,'#cfe0ff',(8,30))+mo(244,'#d7ff9a',18)+stars(14,0,600,2,24,5),'50% 62%',rgrad('q5dr',x-80,-80,360,'#ffedc4',.26),alt='El lobo mora con el cordero, el león come paja y un niño los pastorea',fh=1.0)
x,y,_=pt('hijohombre3','d','trono'); a,b,_=pt('hijohombre3','d','hijo')
hh=lambda s:halo('q5e',x,y,120)+rays('q5e',x,y,300,20,0,360,s,.034)+halo('q5e',a,b,64)+mo(245,'#fff6da',18,(10,200))
S3['hijohombre3']=scene('hijohombre3','q5e',hh(4),hh(5)+stars(22,0,600,3,60,5),'50% 56%',rgrad('q5er',x,y,300,'#fff1c8',.36),alt='Uno como un hijo de hombre viene con las nubes ante el Anciano de días',fh=1.0)
x,y,_=pt('ezequiel3','d','trono'); W=J('ezequiel3','d')['rueda']
gi2=lambda col:''.join(f'<ellipse cx="{R(p[0])}" cy="{R(p[1])}" rx="{r}" ry="{r}" fill="none" stroke="{col}" stroke-width="1.6" stroke-dasharray="{8+i*5} {16+i*3}" stroke-linecap="round" opacity=".75" class="e3r" style="animation-duration:{1.6+.4*i}s"/>' for p in W for i,r in enumerate((36,31)))
ez=lambda s:halo('q5f',x,y,120)+rays('q5f',x,y,310,20,0,360,s,.034)+gi2('#eafff8')+''.join(smoke('q5f',q,176,5,1.5) for q in (150,300,450))+motes(26,120,480,90,200,9,'#ffae5a',(.5,1.1),(-24,24),(-60,-24),(3,6))
S3['ezequiel3']=scene('ezequiel3','q5f',ez(4),ez(5)+stars(14,0,600,3,50,5),'50% 56%',rgrad('q5fr',x,y,310,'#ffe2a0',.36),alt='La visión de Ezequiel: los seres vivientes, las ruedas y el trono de zafiro',fh=1.0)
x,y,_=pt('candelero3','d','candelero')
ca=lambda s:halo('q5g',x,y,110)+rays('q5g',x,y,230,16,0,360,s,.03)+mo(247,'#ffe9b0',14)
S3['candelero3']=scene('candelero3','q5g',ca(4)+birds(22,.5,8),ca(5)+stars(20,0,600,3,50,5),'50% 56%',rgrad('q5gr',x,y,230,'#fff1c8',.28),alt='El candelero de oro entre los dos olivos, y el ángel que habla con Zacarías',fh=1.0)
x,y,_=pt('mujerdragon3','d','mujer'); H=J('mujerdragon3','d')['cabeza']
fu=lambda:''.join(smoke('q5h',p[0]-16,p[1]+2,4,.8) for p in H if 0<p[0]<600)+motes(20,200,460,40,150,9,'#ff9a4a',(.5,1.1),(-40,10),(-40,-14),(2.4,5))
mu=lambda s:halo('q5h',x,y+20,120)+rays('q5h',x,y+20,230,22,0,360,s,.03)+fu()
S3['mujerdragon3']=scene('mujerdragon3','q5h',mu(4)+stars(40,0,600,3,110,5),mu(5)+stars(40,0,600,3,110,5),'46% 58%',rgrad('q5hr',x,y+20,230,'#fff1c8',.34),alt='La mujer vestida del sol y el gran dragón escarlata',fh=1.0)
POS={'cenaiglesia3':('l',L_(12,78,1)),'babilonia3':('l',L_(34,64,1)),'rollo3':('l',L_(26,72,1)),'reino3':('l',L_(2,60,1)),'hijohombre3':('l',L_(1,31,1)),'ezequiel3':{'*':('l',L_(1,34,1)),'Jehová':('r',Rr(1,34,1))},'candelero3':{'*':('l',L_(1,32,1)),'El ángel':('r',Rr(1,33,1))},'mujerdragon3':('l u',L_(31,36,54))}
MAP=MAPDE(list(S3),POS)
