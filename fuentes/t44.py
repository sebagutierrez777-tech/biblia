from t43 import *
TG={}; S3={}
x,y,_=pt('betel3','d','humo'); hb=lambda:smoke('q8a',x,y,6,1.3)+smoke('q8a',x+6,y-18,5,1.6)
r,g=sol_('q8a',160,4); esc(S3,'betel3','q8a',r+hb()+B8(271),hb()+N8(271,26,14),'Jacob edifica el altar en Bet-el y su familia entierra los dioses ajenos','48% 60%',g,.85)
r,g=sol_('q8b',220,4); esc(S3,'judatamar3','q8b',r+B8(272),N8(272,14,6),'Tamar muestra a Judá el sello, el cordón y el báculo','50% 60%',g)
r,g=sol_('q8c',185,4,52,100,'#ffedc4',.34); esc(S3,'josecarcel3','q8c',r+mo(273,'#fff1cf',18),mo(273,'#ffcf86',14)+stars(5,140,238,4,40,5),'José escucha en la cárcel los sueños del copero y del panadero','48% 60%',g)
x,y,_=pt('jacobbendice3','d','hijos'); esc(S3,'jacobbendice3','q8d',halo('q8d',x,y-16,50)+mo(274,'#fff1cf',14),halo('q8d',x,y-16,56)+mo(274,'#ffcf86',14)+stars(6,40,140,24,60,5),'Jacob bendice a los hijos de José delante de sus hijos','50% 60%')
r,g=sol_('q8e',420,4,76,128,'#ffe2b0',.34); esc(S3,'nebo3','q8e',r+birds(34,.6,8,5)+mo(275,'#fff1cf',12),N8(275,40,30),'Moisés contempla la tierra prometida desde el monte Nebo','42% 60%',g)
C2=lambda k,p,s=1.4:''.join(smoke(p,c[0],max(c[1],10),5,s) for c in J(k,'d')['columna'] if 0<c[0]<600)
br=lambda s:motes(20,60,560,20,130,s,'#ffae5a',(.5,1.0),(-30,40),(-60,-24),(3,6))
esc(S3,'hai3','q8f',C2('hai3','q8f')+br(9)+polvo(300,214,6,'#d8c09a',1.2),C2('hai3','q8f')+br(9)+polvo(300,214,6,'#a89070',1.2),'Josué extiende la lanza hacia Hai mientras la ciudad arde','40% 60%',fh=.9)
x,y,_=pt('gabaon3','d','sol'); lu=(498,34)
sg=lambda s:halo('q8g',x,y+12,120)+f'<circle cx="{R(x)}" cy="{R(y+12)}" r="13" fill="#fff6d8" class="e3s"/>'+rays('q8g',x,y+12,460,18,0,140,s,.034)+f'<g opacity=".9"><circle cx="{lu[0]}" cy="{lu[1]}" r="9" fill="#f4f1e6"/><circle cx="{lu[0]-3}" cy="{lu[1]-2}" r="1.8" fill="#d8d4c6"/><circle cx="{lu[0]+3}" cy="{lu[1]+3}" r="1.3" fill="#d8d4c6"/></g>'+mo(277,'#ffe9b0',12)
esc(S3,'gabaon3','q8g',sg(4),sg(5)+stars(14,260,600,3,40,5),'Josué ora y el sol se detiene sobre Gabaón y la luna sobre el valle de Ajalón','50% 60%',rgrad('q8gr',x,y+12,460,'#fff1c8',.36))
hz=lambda:C2('hazor3','q8h')+''.join(smoke('q8h',c[0],c[1]+20,5,1.2) for c in J('hazor3','d')['humo'] if c[0]<600)+br(11)
esc(S3,'hazor3','q8h',hz(),hz()+stars(8,360,600,3,30,5),'Josué y los carros quemados delante de Hazor','48% 60%',fh=.8)
POS={'betel3':('l',L_(2,58,1)),'judatamar3':('l',L_(2,60,1)),'josecarcel3':('l',L_(16,68,1)),'jacobbendice3':('l',L_(20,60,1)),'nebo3':('l',L_(38,60,1)),'hai3':('l',L_(1,62,1)),'gabaon3':('l',L_(28,46,1)),'hazor3':('l',L_(2,92,1))}
MAP=MAPDE(list(S3),POS)
