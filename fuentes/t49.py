from t48 import *
TG={}; S3={}
x,y,_=pt('ayunosion3','d','cuerno'); on2=''.join(f'<circle cx="{R(x)}" cy="{R(y)}" r="{8+j*9}" fill="none" stroke="#fff1c8" stroke-width="1.1" opacity=".5" class="e3s" style="animation-delay:-{j*.9:.1f}s"/>' for j in range(3))
r,g=sol_('s2a',210,4); esc(S3,'ayunosion3','s2a',r+on2+mo(321,'#fff1cf',12),on2+mo(321,'#ffcf86',14),'El profeta llama al ayuno y se toca trompeta en Sion','48% 60%',g)
r,g=sol_('s2b',220,4); esc(S3,'oseas3','s2b',r+B8(322),N8(322,30,8),'Oseas recibe otra vez a su esposa','50% 60%',g)
r,g=sol_('s2c',230,4); a,b,_=pt('acaz3','d','agua'); esc(S3,'acaz3','s2c',r+B8(323),N8(323,14,6),'Isaías y su hijo salen al encuentro del rey Acaz junto al acueducto','48% 60%',g)
x,y,_=pt('padrehijo3','n','lampara'); esc(S3,'padrehijo3','s2d',rays('s2d',40,-10,420,6,16,52,4,.045)+mo(324,'#fff1cf',14),halo('s2d',x,y,80)+mo(324,'#ffcf86',16)+stars(8,28,118,8,50,5),'Un padre enseña la palabra de Dios a sus hijos en casa','48% 62%',rgrad('s2dr',40,-10,420,'#ffedc4',.24))
r,g=sol_('s2e',200,4); esc(S3,'perezoso3','s2e',r+B8(325)+motes(14,20,260,110,190,5,'#ffe9a0',(.4,.8),(10,34),(-14,4)),N8(325,30,18),'Unos siegan el trigo mientras el perezoso duerme junto a su viña llena de espinos','52% 60%',g)
esc(S3,'predicador3','s2f',rays('s2f',60,-20,430,7,16,58,4,.045)+birds(26,.55,8,5)+mo(326,'#ffe2b0',14),mo(326,'#ffcf86',14)+stars(34,30,570,3,60,5),'El Predicador, rey en Jerusalén, medita rodeado de todo lo que tuvo','48% 60%',rgrad('s2fr',60,-20,430,'#ffdca8',.28))
r,g=sol_('s2g',250,4); esc(S3,'puertatemplo3','s2g',r+birds(20,.5,8)+mo(327,'#fff1cf',12),mo(327,'#ffcf86',12),'Jeremías predica a la puerta del templo','48% 60%',g)
r,g=sol_('s2h',240,4); x,y,_=pt('partirpan3','d','pan'); esc(S3,'partirpan3','s2h',r+halo('s2h',x,y,34)+mo(328,'#fff6dd',12),halo('s2h',x,y,38)+mo(328,'#ffcf86',12)+stars(5,130,250,2,14,5),'Una familia parte su pan con los hambrientos y viste a los pobres','48% 60%',g)
POS={'ayunosion3':('l',L_(1,76,1)),'oseas3':('l',L_(2,76,1)),'acaz3':('l',L_(2,66,1)),'padrehijo3':('l',L_(24,58,1)),'perezoso3':('l',L_(2,76,1)),'predicador3':('l',L_(1,39,1)),'puertatemplo3':('l',L_(1,44,1)),'partirpan3':('l',L_(1,78,1))}
MAP=MAPDE(list(S3),POS)
