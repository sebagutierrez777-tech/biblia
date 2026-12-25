from t54 import *
TG={}; S3={}

x,y,_=pt('bendicion3','d','aaron'); nb=lambda p,c:halo(p,300,24,84)+rays(p,300,20,300,10,50,130,4,.04)
esc(S3,'bendicion3','s8a',nb('s8a',0)+mo(391,'#fff6dd',14),nb('s8a',0)+br(28)+mo(391,'#ffcf86',14)+stars(20,0,600,3,44,5),'Aarón levanta las manos y bendice al pueblo de Israel','50% 58%',rgrad('s8ar',300,20,300,'#fff0c8',.34))
x,y,_=pt('vara3','d','vara'); va=lambda s:halo('s8b',x,y,60)+motes(18,x-34,x+34,y-30,y+60,s,'#fff4f6',(.6,1.2),(-16,16),(-10,34)); esc(S3,'vara3','s8b',va(4)+halo('s8b',300,20,60)+mo(392,'#fff6dd',10),va(5)+halo('s8b',300,20,70)+br(29)+N8(392,36),'La vara de Aarón reverdece, florece y da almendras','50% 58%')
r,g=sol_('s8c',280,4); esc(S3,'hijas3','s8c',r+halo('s8c',300,20,60)+mo(393,'#fff6dd',12),halo('s8c',300,20,70)+br(30)+N8(393,36),'Las cinco hijas de Zelofehad piden su heredad ante Moisés','46% 60%',g)
r,g=sol_('s8d',260,4); esc(S3,'oficial3','s8d',r+B8(394)+polvo(384,226,5,'#d8c09a'),N8(394,40)+polvo(384,226,5,'#a89070'),'Los siervos salen al encuentro del oficial: tu hijo vive','50% 60%',g)
x,y,_=pt('aguaviva3','d','agua'); jv=lambda c:motes(16,x-10,x+10,y-26,y+40,4,c,(.6,1.2),(-8,8),(16,40),(1.4,2.6)); r,g=sol_('s8e',250,4); esc(S3,'aguaviva3','s8e',r+jv('#ffffff')+B8(395),jv('#dfeaff')+N8(395,20),'En la fiesta, Jesús clama: si alguno tiene sed, venga a mí y beba','48% 58%',g,skip=(0,1,2))
x,y,_=pt('luzmundo3','d','jesus'); lu=lambda s:halo('s8f',x,y,96)+rays('s8f',x,y-10,300,16,0,360,s,.022)+mo(396,'#fff1cf',16); a=J('luzmundo3','d')['llama']; la=lambda:''.join(halo('s8f',c[0],c[1]-6,22,d=i*.5) for i,c in enumerate(a) if 0<c[0]<600)
esc(S3,'luzmundo3','s8f',lu(4),lu(5)+la()+N8(396,20,10),'Junto a los grandes candelabros del templo, Jesús dice: yo soy la luz del mundo','50% 56%',rgrad('s8fr',x,y,300,'#fff1c8',.36))
r,g=sol_('s8g',310,4); x,y,_=pt('venidami3','d','jesus'); esc(S3,'venidami3','s8g',r+halo('s8g',x,y,54)+B8(397),halo('s8g',x,y,60)+N8(397,40),'Jesús abre los brazos a los trabajados y cargados','50% 58%',g)
r,g=sol_('s8h',290,4); esc(S3,'espigas3','s8h',r+mo(398,'#fff0b8',18)+birds(20,.5,8),mo(398,'#ffcf86',16)+stars(20,0,600,3,40,5),'Los discípulos arrancan espigas en el día de reposo y los fariseos los acusan','50% 60%',g)
POS={'bendicion3':('l',L_(1,42,1)),'vara3':('l',L_(1,45,1)),'hijas3':{'*':('l',L_(4,76,1)),'Jehová':('r',Rr(4,70,1))},'oficial3':{'*':('l',L_(2,40,1)),'Los siervos':('r',Rr(20,40,1))},'aguaviva3':('l',L_(14,66,1)),'luzmundo3':('l',L_(14,72,1)),'venidami3':('l',L_(18,66,1)),'espigas3':('l',L_(14,72,1))}
MAP=MAPDE(list(S3),POS)
