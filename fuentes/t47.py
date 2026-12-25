from t46 import *
TG={}; S3={}
x,y,_=pt('zacarias3','d','angel'); a,b,_=pt('zacarias3','d','humo'); za=lambda s:halo('r2a',x,y+14,96)+rays('r2a',x,y,230,14,0,360,s,.03)+smoke('r2a',a,b,7,.9)+mo(301,'#ffe9b0',16)
esc(S3,'zacarias3','r2a',za(4),za(5),'El ángel Gabriel se aparece a Zacarías a la derecha del altar del incienso','54% 60%',rgrad('r2ar',x,y,230,'#fff1c8',.32))
x,y,_=pt('juannace3','d','tablilla'); esc(S3,'juannace3','r2b',halo('r2b',x,y,34)+mo(302,'#f6e4c0',14),halo('r2b',x,y,38)+mo(302,'#ffcf86',14)+stars(6,20,120,24,60,5),'Zacarías escribe en la tablilla: Juan es su nombre','48% 60%')
x,y,_=pt('corderodios3','d','jesus'); r,g=sol_('r2c',x-40,4,66,106); sh=lambda c:shimmer(16,40,430,180,198,4,c,(8,30))
esc(S3,'corderodios3','r2c',r+halo('r2c',x,y,54)+sh('#f2fbff')+B8(303),halo('r2c',x,y,58)+sh('#cfe0ff')+N8(303,24,14),'Juan el Bautista señala a Jesús: He aquí el Cordero de Dios','56% 60%',g)
x,y,_=pt('babilcae3','d','angel'); bc=lambda:C2('babilcae3','r2d',2.2)+br(13)+halo('r2d',x,y,80)+shimmer(30,60,560,140,196,4,'#ffc27a',(10,40))
esc(S3,'babilcae3','r2d',bc(),bc(),'Babilonia arde al otro lado del mar y el ángel levanta la piedra de molino','54% 58%',fh=.75,skip=(2,))
r,g=sol_('r2e',220,4); esc(S3,'felipe3','r2e',r+B8(305),N8(305,12,5),'Felipe predica a Cristo en Samaria y hay gran gozo','48% 60%',g)
x,y,_=pt('dorcas3','d','dorcas'); esc(S3,'dorcas3','r2f',rays('r2f',560,-10,460,6,130,166,4,.045)+halo('r2f',x,y,62)+mo(306,'#fff1cf',16),halo('r2f',x,y,66)+mo(306,'#ffcf86',14)+stars(8,404,524,14,60,5),'Tabita se incorpora viva delante de Pedro y de las viudas','46% 60%',rgrad('r2fr',560,-10,460,'#ffedc4',.24))
x,y,_=pt('macedonio3','d','macedonio'); ma=lambda s:halo('r2g',x,y+24,104)+rays('r2g',x,y+10,250,16,0,360,s,.03)+motes(20,x-70,x+70,70,230,s,'#fff6da',(.5,1.1),(-14,14),(-40,-14))
esc(S3,'macedonio3','r2g',ma(4)+stars(18,0,600,3,40,5),ma(5)+stars(44,0,600,3,60,5),'Pablo ve en visión a un varón macedonio que le ruega','54% 60%',rgrad('r2gr',x,y+10,250,'#fff1c8',.32))
r,g=sol_('r2h',220,4); esc(S3,'arresto3','r2h',r+polvo(260,232,6,'#e0cca8',1.1)+mo(308,'#fff6dd',10),mo(308,'#ffcf86',12)+polvo(260,232,6,'#b09a78',1.1),'La multitud arrastra a Pablo fuera del templo y llegan los soldados','48% 60%',g)
POS={'zacarias3':('l',L_(1,70,1)),'juannace3':('l',L_(20,46,1)),'corderodios3':{'*':('l',L_(2,58,1)),'Jesús':('r',Rr(20,40,1))},'babilcae3':{'*':('l',L_(1,56,1))},'dorcas3':('l',L_(46,20,1)),'macedonio3':('l',L_(2,48,1)),'arresto3':('l',L_(2,40,1))}
MAP={**MAPDE(list(S3)+['saulo3'],{**POS,'saulo3':{'*':('r',Rr(1,40,1)),'Pablo':('l',L_(2,40,1))}}),('hechos',11):('felipe3',None),('marcos',11):('envia3',[['Jesús','8:29','l','left:4%;top:1%;max-width:76%'],['Pedro','8:29','l','left:4%;top:1%;max-width:76%',2],['Jesús','8:34','l','left:4%;top:1%;max-width:76%']])}
