from t44 import *
TG={}; S3={}
x,y,_=pt('boquim3','d','angel'); a,b,_=pt('boquim3','d','humo'); bq=lambda s:halo('q9a',x,y+20,96)+rays('q9a',x,y+10,230,16,0,360,s,.03)+smoke('q9a',a,b,5,1.0)+mo(281,'#fff1cf',14)
esc(S3,'boquim3','q9a',bq(4)+birds(20,.5,8),bq(5)+stars(20,0,600,3,34,5),'El ángel de Jehová habla en Boquim y el pueblo llora','48% 60%',rgrad('q9ar',x,y+10,230,'#fff1c8',.30),.9)
x,y,_=pt('aod3','d','cuerno'); on1=''.join(f'<circle cx="{R(x)}" cy="{R(y)}" r="{8+j*9}" fill="none" stroke="#fff1c8" stroke-width="1.1" opacity=".5" class="e3s" style="animation-delay:-{j*.9:.1f}s"/>' for j in range(3))
r,g=sol_('q9b',200,4); esc(S3,'aod3','q9b',r+on1+B8(282)+polvo(430,226,6,'#d8cca4',1.1),on1+N8(282,30,18)+polvo(430,226,6,'#a89c80',1.1),'Aod toca el cuerno en el monte de Efraín y el pueblo lo sigue','46% 60%',g)
r,g=sol_('q9c',300,4); esc(S3,'jefte3','q9c',r+B8(283),N8(283,24,10),'La hija de Jefté sale a recibirlo con panderos y danzas','50% 60%',g)
esc(S3,'micaia3','q9d',mo(284,'#f6e4c0',12),mo(284,'#ffcf86',14)+stars(5,48,148,22,60,5),'Micaía y el levita delante de su casa de ídolos','50% 60%')
x,y,_=pt('era3','n','rut') ; esc(S3,'era3','q9e',mo(285,'#ffe9b0',16),halo('q9e',x,y+16,54)+mo(285,'#d7ff9a',14)+stars(20,0,600,1,20,5),'Rut a los pies de Booz en la era','42% 66%')
x,y,_=pt('jonatan3','d','manto'); r,g=sol_('q9f',290,4); esc(S3,'jonatan3','q9f',r+halo('q9f',x,y,36)+B8(286),halo('q9f',x,y,40)+N8(286,30,18),'Jonatán entrega su manto y sus armas a David','50% 60%',g)
r,g=sol_('q9g',240,4); esc(S3,'abigail3','q9g',r+B8(287),N8(287,24,16),'Abigail se inclina ante David y le trae provisiones','50% 60%',g)
hs=lambda c:''.join(smoke('q9h',p[0],p[1]+10,6,1.5) for p in J('siclag3','d')['humo'] if 0<p[0]<600)+motes(16,60,560,60,160,9,'#ffae5a',(.5,1.0),(-20,30),(-50,-20),(3,6)); x,y,_=pt('siclag3','d','david')
r,g=sol_('q9h',x-30,4,74,106); esc(S3,'siclag3','q9h',r+hs(1),hs(1)+rays('q9h',x-30,-75,340,7,74,106,5,.045)+stars(8,0,600,3,22,5),'David se fortalece en Jehová entre las ruinas de Siclag','48% 60%',g,.8,(0,3))
POS={'boquim3':('l',L_(1,38,1)),'aod3':('l',L_(1,38,1)),'jefte3':('l',L_(1,38,1)),'micaia3':('l',L_(12,48,1)),'era3':{'*':('r',Rr(1,56,1)),'Rut':('l',L_(1,60,1))},'jonatan3':('l',L_(2,70,1)),'abigail3':{'*':('l',L_(2,60,1)),'David':('l',L_(2,66,1))},'siclag3':('l',L_(1,40,1))}
MAP=MAPDE(list(S3),POS)
