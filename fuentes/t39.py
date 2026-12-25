from t38 import *
TG={}; S3={}
x,y,_=pt('job3','d','job')
S3['job3']=scene('job3','q3a',rays('q3a',x-60,-70,330,7,58,104,4,.045)+polvo(90,236,5,'#d8c0a0',1.0)+mo(221,'#e8d8c0',12),polvo(90,236,5,'#a89aa8',1.0)+mo(221,'#d8cce0',10)+stars(12,60,540,2,22,5),'48% 60%',rgrad('q3ar',x-60,-70,330,'#ffedc4',.22),alt='Job sentado en ceniza habla con sus amigos',fh=1.0)
S3['juiciosal3']=scene('juiciosal3','q3b',mo(222,'#f6e4c0',14),mo(222,'#ffcf86',16),'50% 58%',alt='Salomón juzga entre las dos madres desde su trono de marfil y oro',skip=(0,1))
S3['virtuosa3']=scene('virtuosa3','q3c',rays('q3c',20,20,420,6,14,48,4,.045)+mo(223,'#fff1cf',16),mo(223,'#ffcf86',14)+stars(8,18,126,28,70,5),'46% 60%',rgrad('q3cr',20,20,420,'#ffedc4',.26),alt='La mujer virtuosa trabaja en el telar con su familia en casa',fh=1.0)
S3['puertaciudad3']=scene('puertaciudad3','q3d',birds(26,.5,8)+mo(224,'#fff6dd',12),mo(224,'#ffcf86',12)+stars(8,232,368,30,52,5),'50% 60%',alt='Los ancianos enseñan a los jóvenes sentados a la puerta de la ciudad',fh=1.0)
C=J('jerusalenarde3','d')['columna']
hu=lambda s:''.join(smoke('q3e',a[0],a[1],5,s*(1.6 if i<3 else 1.1)) for i,a in enumerate(C) if 0<a[0]<600 and i not in (9,10))+''.join(halo('q3e',a[0],a[1]+16,34) for a in C[:3])+motes(34,40,560,40,150,9,'#ffae5a',(.5,1.1),(-30,40),(-70,-30),(3,6))
S3['jerusalenarde3']=scene('jerusalenarde3','q3e',hu(1.0),hu(1.0),'48% 56%',alt='La ciudad arde y llevan cautivo al pueblo mientras Jeremías llora',fh=.95,skip=(3,4,5,6,7,8,11))
x,y,_=pt('profeta3','d','profeta')
S3['profeta3']=scene('profeta3','q3f',rays('q3f',x-90,-60,340,7,52,86,4,.045)+mo(226,'#fff1cf',12),mo(226,'#ffcf86',12)+stars(5,86,120,2,30,5),'44% 58%',rgrad('q3fr',x-90,-60,340,'#ffedc4',.24),alt='El profeta clama en la calle delante del rey y del pueblo',fh=1.0)
S3['abramcamino3']=scene('abramcamino3','q3g',polvo(150,226,6,'#e6cfa4',1.2)+polvo(330,230,6,'#e6cfa4',1.2)+polvo(520,228,5,'#e6cfa4',1.2)+birds(20,.5,8),polvo(150,226,6,'#a8906c',1.2)+polvo(330,230,6,'#a8906c',1.2)+polvo(520,228,5,'#a8906c',1.2)+stars(26,0,600,2,34,5),'44% 60%',alt='La caravana camina por el desierto con sus camellos y rebaños',fh=1.0)
POS={'job3':{'*':('l',L_(28,62,1)),'Eliú':('r',Rr(2,60,1))},'juiciosal3':{'*':('l',L_(2,44)),'La madre':('l',L_(2,44))},'virtuosa3':('l',L_(3,56,1)),'puertaciudad3':('l',L_(2,60,1)),'jerusalenarde3':('l',L_(2,60,1)),'profeta3':('l',L_(1,38,1)),'abramcamino3':('l',L_(2,92,1))}
MAP=MAPDE(list(S3),POS); MAP[('1reyes',1)][1][1].append(2)
