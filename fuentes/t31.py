from t30 import *
TG={}; S3={}
TIT=dict(perfume3='Lucas 7 · El frasco de alabastro',paralitico3='Lucas 5 · Bajado por el techo',manto3='Marcos 5 · Tocó su manto',ascension3='Hechos 1 · La ascensión',negacion3='Juan 18 · Pedro niega a Jesús',pazvosotros3='Juan 20 · ¡Señor mío, y Dios mío!',brasas3='Juan 21 · ¿Me amas?')
x,y,_=pt('perfume3','d','frasco')
S3['perfume3']=scene('perfume3','oa',halo('oa',x,y,34)+mo(120,'#fff0c4',10),halo('oa',x,y,34)+mo(120,'#ffcf86',10),'36% 62%',alt='La mujer con el frasco de alabastro a los pies de Jesús',fh=1.1)
x,y,_=pt('paralitico3','d','camilla')
pa=lambda s:rays('ob',x,-30,250,9,72,108,3,.05)+motes(22,x-45,x+45,60,180,s,'#e6d2ae',(.4,.9),(-8,10),(20,60),(3,6))
S3['paralitico3']=scene('paralitico3','ob',pa(4)+birds(16,.36,5,3),pa(5),'50% 55%',rgrad('obr',x,-30,250,'#fff3d4',.5),alt='Cuatro hombres bajan al paralítico por el techo delante de Jesús',fh=1.1)
x,y,_=pt('manto3','d','mano')
S3['manto3']=scene('manto3','oc',halo('oc',x,y,26)+motes(10,x-14,x+14,y-14,y+10,4,'#fff3cf',(.4,.9),(-8,10),(-34,-12))+mo(122,n=8),halo('oc',x,y,30)+motes(12,x-14,x+14,y-14,y+10,4,'#fff3cf',(.4,.9),(-8,10),(-34,-12))+mo(122,'#ffcf86',8),'50% 60%',alt='Una mujer toca el manto de Jesús entre la multitud',fh=1.1)
x,y,_=pt('ascension3','d','nube'); X,Y,_=pt('ascension3','d','jesus')
def nube(c1,c2,s,o):
    q=random.Random(s); P=[]
    for i in range(64):
        a=q.uniform(0,6.283); r=q.uniform(0,1)**.55; P.append((x+92*r*math.cos(a),y-3+13*r*math.sin(a)-7*(1-abs(r*math.cos(a))),q.uniform(9,17)*(1.35-.65*r)))
    def el(cx,cy,w,k,op): dx=q.uniform(-6,6); dy=q.uniform(-1.8,1.8); return f'<ellipse cx="{R(cx)}" cy="{R(cy)}" rx="{R(w*1.25)}" ry="{R(w*.8)}" fill="{k}" opacity="{op*o:.2f}"><animateTransform attributeName="transform" type="translate" values="0 0;{R(dx)} {R(dy)};0 0" dur="{q.uniform(9,16):.1f}s" repeatCount="indefinite"/></ellipse>'
    return '<g style="filter:blur(2.4px)">'+''.join(el(a,b+4,w,c2,.5) for a,b,w in P[:30])+''.join(el(a,b-2,w*.8,c1,.62) for a,b,w in P[30:])+'</g>'
asc=lambda s:rays('od',X,Y,260,20,0,360,5,.03)+halo('od',X,Y,90)+motes(16,X-80,X+80,30,150,s,'#fff6da',(.5,1.1),(-10,12),(-40,-14))
S3['ascension3']=scene('ascension3','od',asc(4)+nube('#ffffff','#b4bfd2',7,1)+birds(18,.4,5,3),asc(5)+nube('#dfe6f6','#8fa0c6',7,.95)+stars(18,0,600,3,70,5),'50% 40%',rgrad('odr',X,Y,250,'#fff1c8',.34),alt='Jesús es alzado al cielo y una nube lo recibe ante sus discípulos')
x,y,_=pt('negacion3','n','humo'); 
S3['negacion3']=scene('negacion3','oe',smoke('oe',x,y-14,4,.8)+mo(124,'#ffcf86',6)+stars(12,0,290,3,60,5),smoke('oe',x,y-14,4,.8)+mo(124,'#ffcf86',6)+stars(16,0,290,3,60,5),'46% 60%',alt='Pedro niega a Jesús junto al fuego mientras Jesús está ante el sumo sacerdote',fh=.72)
x,y,_=pt('pazvosotros3','d','jesus')
pz=lambda s:halo('of',x,y,110)+rays('of',x,y,210,18,0,360,4,.03)+motes(18,x-90,x+90,40,210,s,'#fff6da',(.5,1.1),(-12,14),(-40,-14))
S3['pazvosotros3']=scene('pazvosotros3','of',pz(4),pz(5)+stars(5,10,70,14,70,5),'50% 60%',rgrad('ofr',x,y,200,'#fff1c8',.26),alt='Jesús resucitado se presenta en medio de sus discípulos y Tomás cree',fh=1.1)
x,y,_=pt('brasas3','d','humo')
S3['brasas3']=scene('brasas3','og',shimmer(20,20,560,98,170,4,'#ffe2b8',(8,30))+smoke('og',x,y,5,.8)+birds(26,.45,5),shimmer(20,20,560,98,170,4,'#a9c0ea',(8,30))+smoke('og',x,y,5,.8)+stars(12,0,600,3,24,5),'46% 62%',alt='Jesús y Pedro junto a las brasas en la orilla del mar',fh=1.1)
A='left:1%;top:2%;max-width:38%'; B='right:1%;top:2%;max-width:38%'
MAP={('lucas',10):('perfume3',[['Jesús','7:44','l','left:44%;top:3%;max-width:42%'],['Jesús','7:48','l','left:44%;top:3%;max-width:40%'],['Jesús','7:50','l','left:44%;top:3%;max-width:40%']]),
('juan',23):('perfume3',[['Judas','12:5','r','right:3%;top:2%;max-width:42%',None,1],['Jesús','12:7','l','left:44%;top:3%;max-width:40%']]),
('mateo',27):('perfume3',[['Los discípulos','26:8','r','right:3%;top:2%;max-width:40%'],['Jesús','26:10','l','left:44%;top:3%;max-width:42%'],['Jesús','26:13','l','left:44%;top:1%;max-width:46%',None,1]]),
('lucas',8):('paralitico3',[['Jesús','5:20','l','left:1%;top:34%;max-width:40%'],['Los fariseos','5:21','r','right:1%;top:34%;max-width:38%'],['Jesús','5:24','l','left:1%;top:28%;max-width:40%']]),
('marcos',6):('manto3',[['Jairo','5:23','l','left:1%;top:1%;max-width:42%'],['La mujer','5:28','l','left:53%;top:3%;max-width:38%'],['Jesús','5:30','l','left:12%;top:2%;max-width:38%'],['Los discípulos','5:31','l',A],['Jesús','5:34','l','left:12%;top:2%;max-width:40%']]),
('hechos',0):('ascension3',[['Jesús','1:7','l',A],['Jesús','1:8','l',A,None,1],['Dos varones','1:11','r','right:1%;top:1%;max-width:40%']]),
('juan',34):('negacion3',[['La criada','18:17','l','left:1%;top:2%;max-width:38%'],['Pedro','18:17','l','left:31%;top:12%;max-width:30%',2],['Los siervos','18:25','r','right:30%;top:12%;max-width:34%'],['Pedro','18:25','l','left:31%;top:12%;max-width:30%',2],['Un siervo','18:26','r','right:26%;top:12%;max-width:34%']]),
('juan',38):('pazvosotros3',[['Jesús','20:19','l','left:52%;top:3%;max-width:34%'],['Los discípulos','20:25','l',A],['Tomás','20:25','r','right:1%;top:1%;max-width:40%',2],['Jesús','20:27','l','left:1%;top:1%;max-width:42%'],['Tomás','20:28','r',B]]),
('juan',40):('brasas3',[['Jesús','21:15','l',A],['Pedro','21:15','l','left:61%;top:2%;max-width:36%',2],['Jesús','21:15','l',A,3],['Jesús','21:16','l',A],['Pedro','21:16','l','left:61%;top:2%;max-width:36%',2],['Jesús','21:16','l',A,3]])}
