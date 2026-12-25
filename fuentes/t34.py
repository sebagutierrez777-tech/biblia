from t33 import *
TG={}; S3={}
x,y,_=pt('pared3','d','letras'); X,Y,_=pt('pared3','d','mano')
pr=halo('ra',x-70,y,60,'e3g')+halo('ra',x+10,y,66)+halo('ra',x+80,y,60,'e3g',d=1)+halo('ra',X,Y,34)
S3['pared3']=scene('pared3','ra',pr+mo(150,'#ffdf9a',14,(20,200)),pr+mo(150,'#ffcf86',14,(20,200)),'48% 40%',alt='Una mano escribe en la pared del palacio ante el rey Belsasar',fh=1.1)
S3['ester3']=scene('ester3','rb',mo(151,'#fff0c4',12,(20,190)),stars(10,205,410,4,40,5)+mo(151,'#ffcf86',12,(20,190)),'48% 58%',alt='Ester señala a Amán delante del rey Asuero',fh=1.1)
x,y,_=pt('huesos3','d','viento')
def viento(c,s):
    q=random.Random(s); return ''.join(f'<path d="M{R(q.uniform(-40,420))},{R(q.uniform(70,205))} q{R(q.uniform(30,60))},{R(q.uniform(-16,-6))} {R(q.uniform(80,130))},{R(q.uniform(-4,6))} q{R(q.uniform(20,40))},{R(q.uniform(6,14))} {R(q.uniform(60,90))},{R(q.uniform(-6,2))}" fill="none" stroke="{c}" stroke-width="{q.uniform(.6,1.5):.1f}" stroke-linecap="round" stroke-dasharray="70 130" opacity=".42" class="e3r" style="animation-duration:{q.uniform(2.6,5):.1f}s;animation-delay:-{q.uniform(0,5):.1f}s"/>' for _ in range(15))
hv=lambda s,c:rays('rc',x,-50,250,12,62,118,s,.045)+viento(c,s)+motes(26,150,560,120,215,s,c,(.5,1.2),(30,90),(-30,-6),(2,4))
S3['huesos3']=scene('huesos3','rc',hv(4,'#f6e6c4'),hv(5,'#cfd8f0'),'52% 58%',rgrad('rcr',x,-50,260,'#fff1cc',.42),alt='Ezequiel profetiza y los huesos secos se levantan como un gran ejército')
S3['ninive3']=scene('ninive3','rd',birds(16,.36,5,3)+mo(153,'#e6dccb',14),stars(8,215,380,3,40,5)+mo(153,'#ffcf86',12),'50% 58%',alt='Jonás predica y Nínive se arrepiente en cilicio y ceniza',fh=1.1)
x,y,_=pt('naaman3','d','agua')
nq=lambda s,c:shimmer(26,10,590,172,232,s,c,(10,38))+motes(16,x-34,x+34,y-8,y+4,s,'#ffffff',(.5,1.2),(-12,12),(-22,-6),(1.2,2.4))
S3['naaman3']=scene('naaman3','re',nq(4,'#dff3f5')+birds(20,.42,5),nq(5,'#a9c0ea')+mo(154,'#ffcf86',6),'50% 60%',alt='Naamán sale limpio del Jordán después de lavarse siete veces',fh=1.1)
x,y,_=pt('silbo3','d','elias')
def brisa(c,s):
    q=random.Random(s); return ''.join(f'<path d="M{R(q.uniform(-30,200))},{R(q.uniform(60,190))} q40,-12 90,-2 q36,9 80,-3" fill="none" stroke="{c}" stroke-width="{q.uniform(.5,1.1):.1f}" stroke-linecap="round" stroke-dasharray="60 140" opacity=".36" class="e3r" style="animation-duration:{q.uniform(5,9):.1f}s;animation-delay:-{q.uniform(0,8):.1f}s"/>' for _ in range(9))
sb=lambda s,c:rays('rf',-20,40,360,10,-8,42,s,.045)+brisa(c,s)+motes(18,40,360,60,200,s,c,(.5,1.1),(20,70),(-16,6),(5,9))
S3['silbo3']=scene('silbo3','rf',sb(4,'#fff1d2'),sb(5,'#cfdcf6')+stars(18,0,190,3,60,5),'46% 58%',rgrad('rfr',-20,40,360,'#ffe2ae',.34),alt='Elías se cubre el rostro a la puerta de la cueva ante el silbo apacible')
hg=lambda:''.join(halo('rg',p_[0],p_[1]-6,58,'e3g',d=i*.7) for i,p_ in enumerate([pt('sodoma3','d','columna',i) for i in (1,3,5,7)]))
def llueve(s,n):
    q=random.Random(s); o=''
    for i in range(n):
        a=q.uniform(150,620); b=q.uniform(60,125); l=q.uniform(12,30); o+=f'<path d="M{R(a)},{R(b-l*1.7)} l{R(-l*.45)},{R(l*1.7)}" stroke="#ffb04a" stroke-width="{q.uniform(.8,2):.1f}" stroke-linecap="round" class="e3p" style="--x:{-q.uniform(26,46):.0f}px;--y:{q.uniform(80,130):.0f}px;animation-duration:{q.uniform(.9,1.9):.2f}s;animation-delay:-{q.uniform(0,2):.2f}s"/>'
    return o
sm=lambda:''.join(smoke('rg',p_[0],p_[1]-6,4,1.5) for p_ in [pt('sodoma3','d','columna',i) for i in range(0,11,2)])
S3['sodoma3']=scene('sodoma3','rg',hg()+llueve(4,46)+sm()+mo(156,'#ff9a4a',22,(60,220)),hg()+llueve(5,56)+sm()+mo(156,'#ff9a4a',26,(60,220)),'46% 58%',alt='Lot huye con sus hijas mientras cae fuego sobre Sodoma y su mujer queda hecha estatua de sal',fh=.52)
MAP={('daniel',3):('pared3',[['El rey','5:16','r',Rr(1,30),None,1],['Daniel','5:17','l',L_(2,54,25)],['Daniel','5:25','l',L_(2,54,25)],['Daniel','5:27','l',L_(2,54,25)],['Daniel','5:28','l',L_(2,54,25)]]),
('ester',2):('ester3',[['El rey','7:2','r',Rr(2,40)],['Ester','7:3','l',L_(26,42)],['El rey','7:5','r',Rr(2,40)],['Ester','7:6','l',L_(26,38)]]),
('ezequiel',7):('huesos3',[['Jehová','37:3','r',Rr(3,40)],['Ezequiel','37:3','l',L_(1,36),2],['Jehová','37:5','r',Rr(3,42)],['Ezequiel','37:9','l',L_(1,42),2,1]]),
('jonas',1):('ninive3',[['Jonás','3:4','l',L_(30,38)],['El rey de Nínive','3:9','r',Rr(1,40),None,1]]),
('2reyes',1):('naaman3',[['Eliseo','5:10','l',L_(1,40)],['Los criados','5:13','l',L_(1,42)],['Naamán','5:15','l',L_(28,42)]]),
('1reyes',7):('silbo3',[['Jehová','19:13','l',L_(1,34)],['Elías','19:10','l',L_(63,36)],['Jehová','19:15','l',L_(1,34)]]),
('genesis',14):('sodoma3',[['Los ángeles','19:17','l',L_(1,54)]])}
