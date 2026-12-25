from t26 import *
TG={}; S3={}
TIT=dict(jerico3='Josué 6 · Los muros de Jericó',rahab3='Josué 2 · Rahab y el cordón de grana',trescientos3='Jueces 7 · Gedeón y los trescientos',carmelo3='1 Reyes 18 · Elías en el Carmelo',carros3='2 Reyes 6 · Abre sus ojos',elias3='2 Reyes 2 · Elías sube en un torbellino',nehemias3='Nehemías 4 · La espada y la obra')
P3=[pt('jerico3','d',k)[:2] for k in ('polvo','polvo2','polvo3')]
pj=lambda c,o:'<g style="filter:blur(7px)">'+''.join(f'<ellipse cx="{R(x+dx)}" cy="{R(y+dy)}" rx="{r}" ry="{r*.46:.0f}" fill="{c}" opacity="{o}" class="e3s" style="mix-blend-mode:normal;animation-duration:{3.4+i*.6:.1f}s;animation-delay:-{i*1.1:.1f}s"/>' for i,(x,y,dx,dy,r) in enumerate([(a,b,dx,dy,r) for a,b in P3 for dx,dy,r in ((0,-34,40),(24,-52,28))]))+'</g>'
S3['jerico3']=scene('jerico3','ka',pj('#e6d2ae',.30)+motes(20,120,480,20,110,3,'#f0dfbd',(.6,1.4),(-20,24),(10,46),(2,4)),pj('#a88a86',.30)+motes(20,120,480,20,110,3,'#d8c0b0',(.6,1.4),(-20,24),(10,46),(2,4)),'46% 60%',alt='Los sacerdotes tocan las bocinas y caen los muros de Jericó',fh=1.1)
cx,cy,_=pt('rahab3','n','cordon')
S3['rahab3']=scene('rahab3','kb',mo(81,'#ffdca0',8,(40,150)),mo(81,'#ffcf86',9,(40,150)),'58% 40%',alt='Rahab en la ventana del muro con el cordón de grana; los espías escapan de noche',fh=1.1)
S3['trescientos3']=scene('trescientos3','kc',motes(20,60,560,40,150,5,'#ffc777',(.4,1),(-18,24),(-50,-18),(2.4,5)),motes(24,60,560,40,150,5,'#ffb45a',(.4,1.1),(-18,24),(-50,-18),(2.4,5)),'50% 58%',alt='Gedeón y los trescientos con trompetas y teas rodean el campamento de Madián',fh=1.15,skip=range(7))
x,y,_=pt('carmelo3','d','fuegoc')
def col_(m):
    q=random.Random(3); o='<g style="filter:blur(2.4px)">'
    for i in range(13): w=q.uniform(5,13); xx=x+q.uniform(-12,12); o+=f'<path d="M{xx-w:.0f},{y+6:.0f} C{xx-w*1.6:.0f},{y-70:.0f} {xx+w:.0f},{y-130:.0f} {xx+q.uniform(-14,18):.0f},-10 L{xx+w*.9:.0f},-10 C{xx+w*1.8:.0f},{y-90:.0f} {xx+w*.4:.0f},{y-40:.0f} {xx+w:.0f},{y+6:.0f}Z" fill="{("#ffd35a","#ff9a2e","#ff6a1c","#ffe9a8")[i%4]}" class="e3s" style="animation-duration:{q.uniform(.9,2.2):.1f}s;animation-delay:-{q.uniform(0,2):.1f}s" opacity=".5"/>'
    return o+'</g>'+halo('kd',x,y-20,150 if m=='n' else 100,'e3g','g')+motes(26,x-50,x+50,y-50,y+10,4,'#ffc777',(.5,1.3),(-40,44),(-70,-20),(1.6,3.6))+smoke('kd',x+4,y-6,4,1.4)
S3['carmelo3']=scene('carmelo3','kd',col_('d'),col_('n'),'50% 62%',alt='Cae fuego de Jehová sobre el altar de Elías en el monte Carmelo',fh=1.1)
def fc(p,k,n=4,sz=(9,17)):
    o='';q=random.Random(9)
    for m in 'd':
        for i,a in enumerate(J(k,m)['carro']):
            if not(-20<a[0]<620 and -20<a[1]<150): continue
            for j in range(n): o+=flame(p,a[0]+q.uniform(-22,22),a[1]+q.uniform(-4,9),q.uniform(*sz),i*n+j,.9 if j==0 else 0)
    return o
S3['carros3']=scene('carros3','ke',fc('ke','carros3')+motes(18,40,560,10,110,5,'#ffc777',(.4,1),(-18,24),(-40,-14),(2.4,5)),fc('ke','carros3')+motes(24,40,560,10,110,5,'#ffb45a',(.4,1.1),(-18,24),(-40,-14),(2.4,5)),'48% 40%',alt='El monte lleno de gente de a caballo y de carros de fuego alrededor de Eliseo',fh=1.1)
ax,ay,_=pt('elias3','d','carro'); bx,by,_=pt('elias3','d','caballos')
def fe(s):
    q=random.Random(4); return ''.join(flame('kf',ax+q.uniform(-22,20),ay+q.uniform(4,26),q.uniform(14,30),i,s if i%4==0 else 0) for i in range(7))+''.join(flame('kf',bx+q.uniform(-34,30),by+q.uniform(-10,26),q.uniform(12,28),i+9,s if i%4==0 else 0) for i in range(5))
S3['elias3']=scene('elias3','kf',fe(.7)+motes(24,ax-60,bx+60,ay-10,ay+70,5,'#ffc777',(.5,1.2),(-50,20),(-10,40),(1.8,3.8)),fe(1)+motes(28,ax-60,bx+60,ay-10,ay+70,5,'#ffb45a',(.5,1.2),(-50,20),(-10,40),(1.8,3.8)),'56% 40%',alt='Elías sube al cielo en un carro de fuego y Eliseo lo mira',fh=1.1)
S3['nehemias3']=scene('nehemias3','kg',birds(20,.42,4)+mo(86,n=11),stars(10,0,600,3,34,5)+mo(86,'#ffcf86',10),'48% 60%',alt='Nehemías y el pueblo edifican el muro con la espada ceñida',fh=1.1)
MAP={('josue',3):('jerico3',[['Josué','6:16','l','left:28%;top:3%;max-width:40%']]),
('josue',1):('rahab3',[['Rahab','2:9','l',L,None,1],['Los espías','2:18','l',L,None,1],['Rahab','2:21','l',L]]),
('jueces',3):('trescientos3',[['Gedeón','7:18','l',L,None,1],['Los trescientos','7:20','r',R_]]),
('1reyes',6):('carmelo3',[['Elías','18:21','l',L],['Elías','18:37','l',L,None,1],['El pueblo','18:39','r',R_]]),
('2reyes',2):('carros3',[['El criado','6:15','r',R_],['Eliseo','6:16','l',L],['Eliseo','6:17','l',L]]),
('2reyes',0):('elias3',[['Elías','2:9','l','left:2%;top:3%;max-width:34%'],['Eliseo','2:9','l','left:2%;top:3%;max-width:34%',2],['Elías','2:10','l','left:2%;top:3%;max-width:34%'],['Eliseo','2:12','l','left:2%;top:3%;max-width:34%']]),
('nehemias',1):('nehemias3',[['Nehemías','4:14','l','left:26%;top:3%;max-width:42%'],['Nehemías','4:20','l','left:26%;top:3%;max-width:42%',None,1]])}
