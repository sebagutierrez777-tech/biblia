from t28 import *
TG={}; S3={}
TIT=dict(saulo3='Hechos 9 · La conversión de Saulo',etiope3='Hechos 8 · Felipe y el etíope',filipos3='Hechos 16 · El carcelero de Filipos',naufragio3='Hechos 27 · El naufragio',nuevajer3='Apocalipsis 21 · Todo nuevo',prodigo3='Lucas 15 · El hijo pródigo',samaritano3='Lucas 10 · El buen samaritano')
x,y,_=pt('saulo3','d','saulo')
sl=lambda s:rays('ma',x+46,-60,270,12,88,122,3,.05)+halo('ma',x+10,y-10,90)+motes(18,x-50,x+80,20,190,s,'#fff6da',(.5,1.1),(-14,16),(6,34))
S3['saulo3']=scene('saulo3','ma',sl(4)+birds(20,.4,5,3),sl(5)+stars(10,0,600,3,24,5),'48% 62%',rgrad('mar',x+46,-60,260,'#fff6dc',.62),alt='Una luz del cielo rodea a Saulo caído en el camino a Damasco',fh=1.1)
S3['etiope3']=scene('etiope3','mb',birds(24,.45,5)+mo(102,n=9),stars(12,0,600,3,40,5)+mo(102,'#ffcf86',9),'48% 60%',alt='Felipe se acerca al carro del etíope que lee a Isaías',fh=1.1)
S3['filipos3']=scene('filipos3','mc',mo(103,'#e6d2ae',12,(20,180)),mo(103,'#d8c0a0',14,(20,180)),'46% 60%',alt='El carcelero se postra ante Pablo y Silas en la cárcel abierta',fh=1.15)
S3['naufragio3']=scene('naufragio3','md',lluv(40,'#e6eef2',.38,8)+motes(16,40,560,110,215,4,'#ffffff',(.6,1.3),(10,38),(-28,18),(1.6,3)),lluv(40,'#a9c0ea',.32,8)+motes(16,40,560,110,215,4,'#cfe0ff',(.6,1.3),(10,38),(-28,18),(1.6,3)),'52% 50%',alt='La nave de Pablo encalla frente a Malta y todos llegan a tierra')
x,y,_=pt('nuevajer3','d','luz')
nj=lambda s:halo('me',x,y,150)+rays('me',x,y,330,20,0,360,5,.035)+motes(20,120,480,10,130,s,'#fff0c4',(.5,1.1),(-12,14),(-26,-6))
S3['nuevajer3']=scene('nuevajer3','me',nj(4),nj(5)+stars(26,0,600,3,110,5),'50% 40%',rgrad('mer',x,y,320,'#ffe9b8',.34),alt='La santa ciudad, la nueva Jerusalén, desciende del cielo')
S3['prodigo3']=scene('prodigo3','mf',birds(22,.42,5)+mo(106,'#fff0c4',10),stars(12,0,380,3,36,5)+mo(106,'#ffcf86',10),'42% 62%',alt='El padre recibe al hijo que vuelve a casa',fh=1.1)
S3['samaritano3']=scene('samaritano3','mg',mo(107,'#f0dfbd',12),mo(107,'#ffcf86',10),'44% 64%',alt='El samaritano cura las heridas del hombre asaltado en el camino',fh=1.1)
MAP={('hechos',13):('saulo3',[['La voz','9:4','r',R_],['Saulo','9:5','l',L],['Jesús','9:5','r',R_,2],['Saulo','9:6','l',L],['El Señor','9:6','r',R_,2]]),
('hechos',12):('etiope3',[['Felipe','8:30','l','left:1%;top:2%;max-width:30%'],['El etíope','8:31','r',R_],['El etíope','8:36','r',R_],['Felipe','8:37','l','left:1%;top:2%;max-width:30%'],['El etíope','8:37','r',R_,2]]),
('hechos',24):('filipos3',[['Pablo','16:28','l',L],['El carcelero','16:30','r',R_],['Pablo y Silas','16:31','l',L]]),
('hechos',37):('naufragio3',[['Pablo','27:22','l',L,None,1],['El ángel','27:24','l',L],['Pablo','27:25','l',L,None,1]]),
('apocalipsis',10):('nuevajer3',None),
('lucas',19):('prodigo3',[['El hijo','15:21','r','right:1%;top:1%;max-width:44%'],['El padre','15:22','r','right:1%;top:1%;max-width:44%'],['El padre','15:24','r','right:1%;top:1%;max-width:44%',None,1]]),
('lucas',14):('samaritano3',[['El samaritano','10:35','l','left:2%;top:1%;max-width:38%'],['Jesús','10:36','l','left:2%;top:1%;max-width:38%',None,1],['Jesús','10:37','l','left:2%;top:1%;max-width:38%',2]])}
