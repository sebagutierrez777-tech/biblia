from t31 import *
class _T(dict): __missing__=lambda s,k:k
TIT=_T()
TG={}; S3={}
def L_(x,w=38,y=2): return f'left:{x}%;top:{y}%;max-width:{w}%'
def Rr(x=1,w=38,y=2): return f'right:{x}%;top:{y}%;max-width:{w}%'
S3['josevendido3']=scene('josevendido3','pa',birds(18,.4,5,3)+mo(130,'#f0dfbd',10),stars(12,0,600,3,36,5)+mo(130,'#ffcf86',8),'50% 58%',alt='Los hermanos venden a José a los mercaderes junto a la cisterna')
S3['josepalacio3']=scene('josepalacio3','pb',mo(131,'#fff0c4',14,(20,200)),mo(131,'#ffcf86',14,(20,200)),'50% 58%',alt='Faraón pone su anillo en la mano de José',fh=1.1)
S3['mamre3']=scene('mamre3','pc',birds(20,.42,5)+mo(132,'#fff6da',12),stars(12,0,380,3,36,5)+mo(132,'#ffcf86',12),'50% 58%',alt='Abraham recibe a los tres varones bajo el encino de Mamre',fh=1.1)
x,y,_=pt('jaboc3','d','lucha')
ja=lambda s:halo('pd',x+14,y-10,60)+motes(16,x-50,x+60,y,y+80,s,'#ffe9c8',(.5,1.1),(-16,18),(-44,-12))
S3['jaboc3']=scene('jaboc3','pd',ja(4)+stars(8,0,600,3,24,5)+shimmer(10,20,560,158,176,4,'#ffd9c0',(8,26)),ja(5)+stars(26,0,600,3,40,5)+shimmer(10,20,560,158,176,4,'#a9c0ea',(8,26)),'50% 58%',alt='Jacob lucha con el varón hasta que raya el alba',fh=1.1)
S3['espias3']=scene('espias3','pe',birds(18,.42,5)+mo(134,n=8),stars(12,0,600,3,36,5)+mo(134,'#ffcf86',8),'50% 56%',alt='Los espías vuelven con el racimo de uvas de Escol',fh=1.1)
x,y,_=pt('serpiente3','d','serpiente')
se=lambda s:halo('pf',x,y,64)+rays('pf',x,y,120,12,0,360,4,.03)
S3['serpiente3']=scene('serpiente3','pf',se(4)+mo(135,'#f0dfbd',10),se(5)+stars(10,0,600,3,24,5)+mo(135,'#ffcf86',8),'52% 42%',alt='Israel mira a la serpiente de bronce levantada en el desierto',fh=1.1)
x,y,_=pt('balaam3','d','angel'); X,Y,_=pt('balaam3','d','espada')
ba=lambda s:halo('pg',x,y,86)+rays('pg',x,y,170,16,0,360,4,.032)+halo('pg',X,Y,26,'e3g')+motes(14,x-60,x+60,40,200,s,'#fff6da',(.5,1.1),(-12,14),(-40,-14))
S3['balaam3']=scene('balaam3','pg',ba(4)+birds(20,.4,5,3),ba(5)+stars(12,0,600,3,30,5),'52% 58%',alt='El ángel de Jehová se pone delante de Balaam y su asna',fh=1.1)
MAP={('genesis',23):('josevendido3',[['Los hermanos','37:19','l',L_(1)],['Judá','37:26','l',L_(32,44)],['Judá','37:27','l',L_(32,44),None,1]]),
('genesis',26):('josepalacio3',[['José','41:16','l',L_(12,38)],['Faraón','41:38','l',L_(54,42)],['Faraón','41:41','l',L_(54,42)]]),
('genesis',13):('mamre3',[['Abraham','18:3','l',L_(30,30)],['Jehová','18:10','l',L_(46,40)],['Sara','18:12','l',L_(8,42)],['Jehová','18:14','l',L_(46,40,1),None,1]]),
('genesis',21):('jaboc3',[['El varón','32:26','r',Rr(8,36)],['Jacob','32:26','l',L_(12,34),2],['El varón','32:27','r',Rr(8,36)],['Jacob','32:27','l',L_(28,20),2],['El varón','32:28','r',Rr(4,40)],['Jacob','32:30','l',L_(2,38)]]),
('numeros',4):('espias3',[['Los espías','13:27','l',L_(2,46)],['Caleb','13:30','r',Rr(3,42)],['Los otros espías','13:31','l',L_(2,44)],['Josué y Caleb','14:9','r',Rr(3,42),None,1]]),
('numeros',6):('serpiente3',[['El pueblo','21:7','r',Rr(1,38)],['Jehová','21:8','l',L_(2,42)]]),
('numeros',7):('balaam3',[['El asna','22:28','l',L_(42,27)],['Balaam','22:29','l',L_(28,36)],['El asna','22:30','l',L_(42,27)],['El ángel de Jehová','22:32','r',Rr(38,34)],['Balaam','22:34','l',L_(24,42)]])}
