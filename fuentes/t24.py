from t23 import *
TG={}; S3={}
TIT=dict(ramos3='Mateo 21 · La entrada en Jerusalén',pilato3='Juan 18 · Ante Pilato',transfig3='Mateo 17 · La transfiguración',pentecostes3='Hechos 2 · El día de Pentecostés',tormenta3='Marcos 4 · Jesús calma la tempestad',aguas3='Juan 6 · Jesús camina sobre el mar',pesca3='Lucas 5 · La pesca milagrosa')
S3['ramos3']=scene('ramos3','ha',birds(20,.4,6)+mo(51,n=10),stars(16,60,540,3,26,5)+mo(52,'#ffcf86',10),'48% 62%',alt='Jesús entra en Jerusalén sobre un pollino y la gente lo recibe con palmas',fh=1.1)
jx,jy,_=pt('pilato3','d','jesus')
S3['pilato3']=scene('pilato3','hb',birds(22,.35,8,3)+rays('hb',jx-70,-40,260,7,50,86,3,.05)+mo(53,n=8),mo(54,'#ffc777',9)+stars(10,330,590,3,60,5),'46% 55%',rgrad('hbr',jx-70,-40,250,'#ffedc4',.24),alt='Jesús ante Pilato, con la multitud frente al pretorio',fh=1.15)
x,y,_=pt('transfig3','d','jesus')
G=lambda n:halo('hc',x,y,110)+halo('hc',x,y,54,'e3g')+rays('hc',x,y-6,210,18,0,360,5,.045)+motes(16,x-120,x+120,y-60,y+70,6,'#fff6da',(.5,1.1))
nb=lambda c,o:'<g style="filter:blur(7px)">'+''.join(f'<ellipse cx="{x+dx:.0f}" cy="{y0}" rx="{a}" ry="{b}" fill="{c}" opacity="{o}" class="e3s" style="mix-blend-mode:normal;animation-duration:{6+i}s;animation-delay:-{i*1.6:.1f}s"/>' for i,(dx,y0,a,b) in enumerate(((-90,18,90,14),(70,12,110,15),(0,26,80,10),(170,28,70,11),(-190,30,70,11))))+'</g>'
S3['transfig3']=scene('transfig3','hc',nb('#fffaf0',.75)+G(1),nb('#cfdcf6',.40)+G(1)+stars(20,0,600,3,60,5),'50% 48%',rgrad('hcr',x,y-6,200,'#fff3cf',.42),alt='Jesús transfigurado, con Moisés y Elías, ante Pedro, Jacobo y Juan',fh=1.1)
def lenguas(m):
    j=J('pentecostes3',m); return ''.join(flame('hd',a[0],a[1]+1,max(7,(a[1]-b[1])*1.05),i,.42) for i,(a,b) in enumerate(zip(j['lengua'],j['lh'])))
vi='<g style="filter:blur(1.4px)">'+''.join(f'<path d="M-60,{q} C120,{q-22} 260,{q+26} 420,{q-6} S600,{q+10} 680,{q-8}" stroke="#fff2d2" stroke-width="{w}" fill="none" stroke-dasharray="46 74" class="e3r" opacity="{o}" style="animation-duration:{d}s"/>' for q,w,o,d in ((22,1.2,.32,2.6),(40,.9,.26,3.4),(56,1.1,.22,2.9),(12,.8,.26,3.8)))+'</g>'
S3['pentecostes3']=scene('pentecostes3','hd',vi+lenguas('d')+motes(16,60,540,30,150,4,'#ffc777',(.4,.9),(-18,26),(-34,-8)),vi+lenguas('n')+motes(22,60,540,30,150,4,'#ffb45a',(.4,1),(-18,26),(-34,-8)),'50% 58%',alt='Lenguas repartidas como de fuego sobre los discípulos en Pentecostés',fh=1.1)
def lluv(n,c,o,s): 
    q=random.Random(s); return '<g transform="rotate(14 300 120)" opacity="'+str(o)+'">'+''.join(f'<path d="M{q.uniform(-40,640):.0f},-60 v420" stroke="{c}" stroke-width="{q.uniform(.4,.9):.1f}" stroke-dasharray="{q.uniform(8,18):.0f} {q.uniform(40,90):.0f}" class="e3r" style="animation-duration:{q.uniform(.55,.9):.2f}s;animation-delay:-{q.uniform(0,1):.2f}s"/>' for _ in range(n))+'</g>'
S3['tormenta3']=scene('tormenta3','he',lluv(44,'#e6eef2',.42,3)+motes(18,60,560,120,220,4,'#ffffff',(.6,1.4),(10,40),(-30,20),(1.6,3)),lluv(44,'#a9c0ea',.36,3)+motes(18,60,560,120,220,4,'#cfe0ff',(.6,1.4),(10,40),(-30,20),(1.6,3)),'45% 52%',alt='Jesús de pie en la barca reprende al viento y al mar',fh=1.1)
lx,ly,_=pt('aguas3','n','luna'); jx,jy,_=pt('aguas3','n','jesus')
S3['aguas3']=scene('aguas3','hf',halo('hf',jx,jy+10,70)+shimmer(14,215,470,120,200,5,'#ffe9cc',(8,26))+mo(55,n=6),halo('hf',lx,ly,56,'e3s','m')+halo('hf',jx,jy+10,74)+shimmer(16,215,470,118,206,5,'#d9e6ff',(8,26))+stars(18,0,600,3,70,6),'42% 60%',ML('hf'),alt='Jesús camina sobre el mar y extiende la mano a Pedro',fh=1.1)
lx,ly,_=pt('pesca3','n','luna')
S3['pesca3']=scene('pesca3','hg',birds(24,.55,3)+shimmer(12,20,580,170,232,4,'#fff0d6',(8,26))+motes(12,250,420,150,215,5,'#ffffff',(.5,1.1),(-12,14),(-24,10),(1.6,3)),halo('hg',lx,ly,54,'e3s','m')+shimmer(14,20,580,170,232,4,'#cfe0ff',(8,26))+stars(20,0,600,3,60,7)+motes(12,250,420,150,215,5,'#e6f0ff',(.5,1.1),(-12,14),(-24,10),(1.6,3)),'50% 62%',ML('hg'),alt='Los pescadores recogen la red llena de peces; Pedro de rodillas ante Jesús',fh=1.1)
RM=lambda *v:('ramos3',[[n,a,'r' if i%2 else 'l',(R_ if i%2 else L)] for i,(n,a) in enumerate(v)])
PL='right:2%;top:4%;max-width:42%'
MAP={('mateo',22):RM(('La gente','21:9')),('marcos',16):RM(('La gente','11:9')),('lucas',24):RM(('Los discípulos','19:38'),('Jesús','19:40'),('Jesús','19:42')),('juan',24):RM(('La gente','12:13')),('zacarias',2):RM(('Zacarías','9:9')),
('lucas',28):('pilato3',[['Pilato','23:4','r',PL],['La multitud','23:21','r',PL]]),('juan',35):('pilato3',[['Pilato','18:33','r',PL],['Jesús','18:36','r',PL],['Jesús','18:37','r',PL,2]]),('marcos',21):('pilato3',[['Pilato','15:2','r',PL],['La multitud','15:13','r',PL]]),('mateo',29):('pilato3',[['Pilato','27:22','r',PL],['Pilato','27:24','r',PL]]),
('mateo',18):('transfig3',[['Pedro','17:4','l',L],['Voz desde la nube','17:5','r','right:1%;top:4%;max-width:31%'],['Jesús','17:7','r','right:1%;top:4%;max-width:31%']]),('marcos',12):('transfig3',[['Pedro','9:5','l',L],['Voz desde la nube','9:7','r','right:1%;top:4%;max-width:31%']]),('lucas',12):('transfig3',[['Pedro','9:33','l',L],['Voz desde la nube','9:35','r','right:1%;top:4%;max-width:31%']]),
('hechos',2):('pentecostes3',None),
('marcos',5):('tormenta3',[['Los discípulos','4:38','r',R_],['Jesús','4:39','l',L],['Jesús','4:40','l',L]]),('mateo',9):('tormenta3',[['Los discípulos','8:25','r',R_],['Jesús','8:26','l',L]]),('lucas',11):('tormenta3',[['Los discípulos','8:24','r',R_]]),
('juan',12):('aguas3',[['Jesús','6:20','l',L]]),('mateo',15):('aguas3',[['Jesús','14:27','l',L],['Pedro','14:28','r',R_],['Pedro','14:30','r',R_],['Jesús','14:31','l',L]]),
('lucas',7):('pesca3',[['Jesús','5:4','l u','left:3%;top:56%;max-width:42%'],['Simón Pedro','5:5','l u','left:12%;top:56%;max-width:42%'],['Simón Pedro','5:8','l u','left:12%;top:56%;max-width:42%'],['Jesús','5:10','l u','left:3%;top:56%;max-width:42%']]),('juan',39):('pesca3',[['Jesús','21:6','l u','left:3%;top:56%;max-width:42%']])}
