from t51 import *
TG={}; S3={}

esc(S3,'roboam3','s5a',mo(361,'#f6e4c0',14),mo(361,'#ffcf86',16),'Roboam escucha a los ancianos y a los jóvenes','50% 58%')
r,g=sol_('s5b',90,4,40,86,'#ffd9a0'); a=J('salomoncae3','d')['humo']; sm=lambda:''.join(smoke('s5b',c[0],c[1],5,1.1) for c in a); esc(S3,'salomoncae3','s5b',r+sm()+mo(362,'#f6e4c0',10),sm()+br(17)+N8(362,30),'En su vejez, Salomón se deja llevar tras dioses ajenos','48% 58%',g)
esc(S3,'asa3','s5c',C2('asa3','s5c',1.5)+br(18)+polvo(370,220,6,'#d8c09a',1.2)+mo(363,'#fff6dd',8),C2('asa3','s5c',1.5)+br(18)+N8(363,30)+polvo(370,220,6,'#a89070',1.2),'El rey Asa derriba los ídolos y los quema','48% 60%')
r,g=sol_('s5d',120,4,44,92); esc(S3,'josafat3','s5d',r+B8(364)+polvo(200,226,5,'#e0cca8')+polvo(400,228,5,'#e0cca8'),N8(364,50)+polvo(200,226,5,'#a89070')+polvo(400,228,5,'#a89070'),'Los cantores van delante del ejército de Josafat alabando a Dios','48% 60%',g)
x,y,_=pt('amosleon3','d','leon'); rg=lambda:''.join(f'<ellipse cx="{R(x-26)}" cy="{R(y+2)}" rx="{12+i*11}" ry="{9+i*8}" fill="none" stroke="#fff0d0" stroke-width="1" opacity=".34" class="e3s" style="animation-delay:-{i*.8:.1f}s"/>' for i in range(4)); r,g=sol_('s5e',470,4,84,136); esc(S3,'amosleon3','s5e',r+polvo(150,226,5,'#e0cca8')+B8(365),N8(365,36)+br(19),'Amós, el pastor de Tecoa, anuncia que Jehová ruge desde Sion','56% 58%',g)
x,y,_=pt('jereminino3','d','luz'); u,v,_=pt('jereminino3','d','jeremias'); c,d,_=pt('jereminino3','d','olla'); q=random.Random(5)
pe=lambda s:''.join(f'<ellipse cx="{R(random.Random(s*50+i).uniform(380,600))}" cy="{R(random.Random(s*70+i).uniform(70,190))}" rx="1.9" ry="1.1" fill="#ffe6ec" opacity=".9" class="e3p" style="--x:{random.Random(s+i).uniform(-60,-10):.0f}px;--y:{random.Random(s*3+i).uniform(20,60):.0f}px;animation-duration:{random.Random(i).uniform(5,9):.1f}s;animation-delay:-{random.Random(i*7).uniform(0,8):.1f}s"/>' for i in range(20))
je=lambda s:rays('s5f',u-6,-50,300,9,70,110,s,.05)+halo('s5f',u,v,52)+motes(16,u-50,u+50,30,170,s,'#fff2cf',(.5,1.1),(-10,10),(10,34))+pe(s)+smoke('s5f',c,d-8,5,1.0)
esc(S3,'jereminino3','s5f',je(4)+birds(20,.45,8),je(5)+br(20)+stars(18,0,600,3,40,5),'Dios toca la boca del joven Jeremías; el almendro florece y la olla hierve','50% 58%',rgrad('s5fr',u-6,-50,320,'#fff1c8',.44))
r,g=sol_('s5g',230,4); esc(S3,'miqueas3','s5g',r+C2('miqueas3','s5g') if J('miqueas3','d').get('columna') else r+B8(367),N8(367,40)+br(21),'Miqueas enseña lo que Dios pide: justicia, misericordia y humildad','50% 60%',g)
r,g=sol_('s5h',170,4); ar=lambda c:shimmer(18,430,520,172,236,4,c,(6,18)); esc(S3,'desiertoflor3','s5h',r+ar('#f4ffff')+B8(368),ar('#cfe0ff')+N8(368,44)+br(22),'El desierto florece, el cojo salta y los ciegos ven','48% 60%',g,skip=(0,1,2))
POS={'roboam3':{'Los ancianos':('l',L_(2,40,1)),'*':('l',L_(8,80,1))},'salomoncae3':('l',L_(1,54,1)),'asa3':{'*':('l',L_(4,80,1)),'Azarías':('r',Rr(2,70,1))},'josafat3':('l',L_(10,76,1)),'amosleon3':('l',L_(1,68,1)),'jereminino3':{'*':('l',L_(1,46,1)),'Jeremías':('r',Rr(4,46,1))},'miqueas3':{'*':('l',L_(10,78,1)),'El pueblo':('r',Rr(4,76,1))},'desiertoflor3':('l',L_(4,60,1))}
MAP=MAPDE(list(S3),POS)
