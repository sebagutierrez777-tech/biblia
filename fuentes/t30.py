from t29 import *
TG={}; S3={}
TIT=dict(magos3='Mateo 2 · Los magos de oriente',anunciacion3='Lucas 1 · El anuncio a María',cana3='Juan 2 · Las bodas de Caná',bienav3='Mateo 5 · Las bienaventuranzas',sembrador3='Marcos 4 · El sembrador',sicomoro3='Lucas 19 · Zaqueo',mercaderes3='Juan 2 · Jesús limpia el templo')
x,y,_=pt('magos3','n','estrella')
es=halo('na',x,y,46)+rays('na',x,y,150,10,60,120,3,.03)+f'<path d="M{x},{y-15} L{x+2},{y-2} L{x+12},{y} L{x+2},{y+2} L{x},{y+30} L{x-2},{y+2} L{x-12},{y} L{x-2},{y-2}Z" fill="#fff8e0" class="e3g"/>'
S3['magos3']=scene('magos3','na',es+mo(110,'#fff0c4',8),es+stars(16,0,290,3,60,5)+mo(110,'#ffcf86',8),'60% 60%',rgrad('nar',x,y,150,'#fff3cf',.4),alt='Los magos ofrecen oro, incienso y mirra al niño Jesús',fh=1.1)
x,y,_=pt('anunciacion3','d','angel')
an=lambda s:halo('nb',x,y,95)+rays('nb',x,y,190,16,0,360,4,.035)+motes(20,x-60,x+150,30,210,s,'#fff6da',(.5,1.1),(-10,20),(-40,-12))
S3['anunciacion3']=scene('anunciacion3','nb',an(4),an(5)+stars(6,95,195,14,70,5),'48% 60%',rgrad('nbr',x,y,190,'#fff6dc',.3),alt='El ángel Gabriel anuncia a María el nacimiento de Jesús',fh=1.1)
S3['cana3']=scene('cana3','nc',mo(112,'#fff0c4',12),mo(112,'#ffcf86',14),'42% 62%',alt='Los siervos llenan las tinajas de agua en las bodas de Caná',fh=1.1)
S3['bienav3']=scene('bienav3','nd',birds(20,.42,5)+mo(113,'#fff6da',10),stars(16,0,600,3,50,5)+mo(113,'#ffcf86',8),'50% 45%',alt='Jesús enseña las bienaventuranzas a la multitud',fh=1.1)
S3['sembrador3']=scene('sembrador3','ne',birds(24,.42,5)+motes(22,245,330,120,190,4,'#e0b45c',(.6,1.1),(-60,60),(14,44),(1.6,3.2)),birds(24,.42,5)+motes(22,245,330,120,190,4,'#e8b86a',(.6,1.1),(-60,60),(14,44),(1.6,3.2)),'48% 62%',alt='El sembrador siembra: junto al camino, en pedregales, entre espinos y en buena tierra')
S3['sicomoro3']=scene('sicomoro3','nf',birds(16,.4,5,3)+mo(115,n=10),mo(115,'#ffcf86',10),'50% 45%',alt='Jesús llama a Zaqueo, que está subido en el sicómoro',fh=1.1)
S3['mercaderes3']=scene('mercaderes3','ng',mo(116,'#fff0d0',14,(20,180)),mo(116,'#ffcf86',12,(20,180)),'48% 60%',alt='Jesús echa del templo a los mercaderes y vuelca las mesas',fh=1.1)
A='left:1%;top:2%;max-width:36%'; B='right:1%;top:2%;max-width:36%'
MAP={('mateo',1):('magos3',[['Los magos','2:2','l','left:50%;top:2%;max-width:44%']]),
('lucas',1):('anunciacion3',[['El ángel','1:28','l','left:42%;top:2%;max-width:36%'],['El ángel','1:30','l','left:42%;top:2%;max-width:36%'],['María','1:34','r',B],['María','1:38','r',B]]),
('juan',3):('cana3',[['María','2:3','l','left:56%;top:3%;max-width:36%'],['María','2:5','l','left:56%;top:3%;max-width:36%'],['Jesús','2:7','l',A],['El maestresala','2:10','r','right:1%;top:2%;max-width:44%']]),
('mateo',4):('bienav3',[['Jesús','5:3','l','left:55%;top:2%;max-width:42%',None,1],['Jesús','5:8','l','left:55%;top:2%;max-width:42%',None,1],['Jesús','5:14','l','left:55%;top:2%;max-width:42%',None,1]]),
('marcos',4):('sembrador3',[['Jesús','4:3','r','right:2%;top:2%;max-width:42%',None,1],['Jesús','4:8','r','right:2%;top:2%;max-width:46%',None,1],['Jesús','4:9','r','right:2%;top:2%;max-width:42%']]),
('mateo',14):('sembrador3',[['Jesús','13:3','r','right:2%;top:2%;max-width:42%'],['Jesús','13:8','r','right:2%;top:2%;max-width:46%',None,1]]),
('lucas',23):('sicomoro3',[['Jesús','19:5','l','left:1%;top:2%;max-width:42%'],['Zaqueo','19:8','l','left:61%;top:2%;max-width:38%'],['Jesús','19:9','l','left:1%;top:2%;max-width:42%']]),
('juan',4):('mercaderes3',[['Jesús','2:16','l','left:12%;top:2%;max-width:44%'],['Los judíos','2:18','r',B],['Jesús','2:19','l','left:12%;top:2%;max-width:44%']])}
