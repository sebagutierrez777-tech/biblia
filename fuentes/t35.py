from t34 import *
TG={}; S3={}
S3['pescadores3']=scene('pescadores3','sa',shimmer(22,150,470,96,150,4,'#eaf7fa',(8,30))+birds(20,.45,5),shimmer(22,150,470,96,150,5,'#a9c0ea',(8,30))+mo(160,'#ffcf86',8)+stars(8,0,600,3,30,5),'46% 58%',alt='Jesús llama a Pedro y a Andrés junto al mar de Galilea',fh=1.1)
x,y,_=pt('roca3','d','ventana')
def relampago(): return bolt('sb') if False else '<rect x="0" y="0" width="600" height="240" fill="#dfe8ff" opacity="0" class="e3l"/>'
S3['roca3']=scene('roca3','sb',halo('sb',x,y,34,'e3g')+lluv(70,'#e6eef2',.40,8)+relampago(),halo('sb',x,y,44,'e3g')+lluv(70,'#a9c0ea',.34,8)+relampago(),'46% 55%',alt='La casa sobre la roca resiste la tormenta y la casa sobre la arena se derrumba')
x,y,_=pt('simeon3','d','nino')
si=lambda s:halo('sc',x,y,60)+rays('sc',x-30,-50,230,10,66,104,s,.045)+motes(18,x-60,x+70,40,190,s,'#fff6da',(.5,1.1),(-12,14),(-34,-10))
S3['simeon3']=scene('simeon3','sc',si(4),si(5)+mo(162,'#ffcf86',8),'50% 58%',rgrad('scr',x-30,-50,240,'#fff1cc',.36),alt='Simeón recibe al niño Jesús en el templo, junto a María, José y Ana',fh=1.1,skip=(0,))
x,y,_=pt('viuda3','d','moneda')
vi=halo('sd',x,y,20)+f'<circle cx="{x}" cy="{y}" r="1.6" fill="#ffe2a0" class="e3t"/>'
S3['viuda3']=scene('viuda3','sd',vi+mo(163,'#fff0c4',12,(20,190)),vi+mo(163,'#ffcf86',12,(20,190)),'44% 60%',alt='La viuda pobre echa sus dos blancas en el arca de las ofrendas',fh=1.1)
S3['bartimeo3']=scene('bartimeo3','se',mo(164,'#f0dfbd',14),stars(6,0,160,3,30,5)+mo(164,'#ffcf86',12),'50% 60%',alt='Jesús se detiene ante el ciego Bartimeo a la salida de Jericó',fh=1.1)
S3['adultera3']=scene('adultera3','sf',mo(165,'#f0dfbd',12),mo(165,'#ffcf86',12),'50% 62%',alt='Jesús escribe en tierra junto a la mujer mientras los acusadores dejan caer las piedras',fh=1.1)
x,y,_=pt('hermosa3','d','puerta')
he=lambda s:halo('sg',x,y,76)+motes(16,x-60,x+60,y,y+90,s,'#fff0c4',(.5,1.1),(-12,14),(-30,-10))
S3['hermosa3']=scene('hermosa3','sg',he(4),he(5)+mo(166,'#ffcf86',8),'44% 58%',alt='Pedro toma de la mano al cojo en la puerta Hermosa del templo',fh=1.1)
MAP={('mateo',3):('pescadores3',[['Jesús','4:19','l',L_(20,60,1)]]),
('mateo',8):('roca3',[['Jesús','7:24','r',Rr(1,42),None,1],['Jesús','7:25','r',Rr(1,42),None,1]]),
('lucas',4):('simeon3',[['Simeón','2:29','l',L_(30,40),None,1],['Simeón','2:30','l',L_(30,36),None,1],['Simeón','2:34','l',L_(30,42)]]),
('lucas',25):('viuda3',[['Jesús','21:3','l',L_(1,42)],['Jesús','21:4','l',L_(1,46),None,1]]),
('marcos',15):('bartimeo3',[['Bartimeo','10:47','l',L_(4,40)],['Jesús','10:51','l',L_(54,34)],['Bartimeo','10:51','l',L_(4,40),2],['Jesús','10:52','l',L_(54,36)]]),
('juan',15):('adultera3',[['Los escribas','8:4','r',Rr(1,56,1)],['Los fariseos','8:5','r',Rr(1,56,1),None,1],['Jesús','8:7','l',L_(33,56,1)],['Jesús','8:10','l',L_(33,56,1)],['La mujer','8:11','l',L_(56,30)],['Jesús','8:11','l',L_(33,50,1),2]]),
('hechos',5):('hermosa3',[['Pedro','3:6','l',L_(32,56,1)]])}
