from t50 import *
TG={}; S3={}

r,g=sol_('s4a',60,4,34,78,'#ffdca8'); esc(S3,'jobuno3','s4a',r+C2('jobuno3','s4a',1.4)+polvo(360,224,5,'#d8c09a')+polvo(480,226,5,'#d8c09a')+mo(351,'#f6e4c0',10),C2('jobuno3','s4a',1.4)+br(14)+N8(351,30)+polvo(360,224,5,'#a89070'),'Job rasga su manto y adora mientras llegan los mensajeros con malas noticias','46% 60%',g)
x,y,_=pt('redentor3','d','alba'); rd=lambda s,c:rays('s4b',300,96,420,18,180,360,s,.03)+halo('s4b',300,92,120)+motes(18,180,420,40,200,s,c,(.5,1.1),(-12,12),(-36,-10))
esc(S3,'redentor3','s4b',rd(4,'#ffe6b8'),rd(5,'#dfe8ff')+N8(352,60,30),'Job levanta las manos hacia el amanecer: yo sé que mi Redentor vive','50% 56%',rgrad('s4br',300,96,420,'#ffd9a0',.30))
vt=lambda:''.join(f'<circle cx="{R(q.uniform(a,b))}" cy="{R(q.uniform(12,150))}" r="{q.uniform(.7,1.5):.1f}" fill="#fff0b0" class="e3t" style="animation-delay:-{q.uniform(0,5):.1f}s;animation-duration:{q.uniform(2.4,4.6):.1f}s"/>' for q in [random.Random(9)] for a,b in ((6,170),(430,594)) for _ in range(26))
esc(S3,'minasabio3','s4c',vt()+rays('s4c',300,50,300,9,60,120,4,.04)+mo(353,'#ffe2a8',16),vt()+mo(353,'#ffcf86',16)+stars(5,275,335,22,34,5),'Los mineros buscan oro y zafiros en lo hondo de la tierra, y el sabio pregunta dónde se hallará la sabiduría','50% 60%',rgrad('s4cr',300,50,300,'#fff0cc',.26))
r,g=sol_('s4d',240,4); esc(S3,'jobrest3','s4d',r+B8(354),N8(354,44)+br(15),'Dios restaura a Job: sus hijos, sus hijas y sus ganados','48% 60%',g)
x,y,_=pt('construye3','d','sillar'); r,g=sol_('s4e',210,4); esc(S3,'construye3','s4e',r+polvo(470,226,5,'#e6d8b8')+polvo(60,206,4,'#e6d8b8')+B8(355),N8(355,40)+polvo(470,226,5,'#b09a80'),'Salomón y el maestro Hiram dirigen la construcción del templo','48% 60%',g)
r,g=sol_('s4f',330,4); esc(S3,'cimientos3','s4f',r+B8(356)+''.join(smoke('s4f',c[0],c[1]+6,4,.8) for c in J('cimientos3','d').get('humo',[])[:1]),N8(356,50)+br(16),'Unos lloran y otros gritan de alegría al ponerse los cimientos del templo','48% 60%',g)
x,y,_=pt('rioezequiel3','d','templo'); ag=lambda c:shimmer(18,96,196,170,234,4,c,(10,26))+shimmer(18,352,440,170,234,8,c,(10,26))+shimmer(16,262,330,96,140,6,c,(6,16))
esc(S3,'rioezequiel3','s4g',halo('s4g',x,y,90)+rays('s4g',x,y,300,14,20,160,4,.03)+ag('#f4ffff')+B8(357),halo('s4g',x,y,110)+rays('s4g',x,y,300,14,20,160,5,.03)+ag('#ffe6b8')+N8(357,30),'Del templo sale un río de vida que va creciendo, con árboles a ambos lados','50% 60%',rgrad('s4gr',x,y,300,'#fff0c4',.34))
x,y,_=pt('angular3','d','piedra'); r,g=sol_('s4h',300,4,66,114); an=lambda:halo('s4h',x,y,64); esc(S3,'angular3','s4h',r+an()+polvo(300,214,5,'#e0cca8')+B8(358),an()+N8(358,40)+polvo(300,214,5,'#a89070'),'Los constructores ponen la piedra angular, escogida y preciosa','50% 60%',g)
POS={'jobuno3':('l',L_(16,70,1)),'redentor3':('l',L_(1,42,1)),'minasabio3':('l',L_(4,90,1)),'jobrest3':('l',L_(18,62,1)),'construye3':('l',L_(18,66,1)),'cimientos3':('l',L_(14,72,1)),'rioezequiel3':('l',L_(3,58,1)),'angular3':{'*':('l',L_(10,78,1))}}
MAP=MAPDE(list(S3),POS)
