from t27 import *
TG={}; S3={}
TIT=dict(leones3='Daniel 6 · En el foso de los leones',horno3='Daniel 3 · El horno de fuego',isaias3='Isaías 6 · Santo, santo, santo',jonas3='Jonás 1 · Jonás y el gran pez',samuel3='1 Samuel 3 · Habla, que tu siervo oye',lazaro3='Juan 11 · La resurrección de Lázaro',emaus3='Lucas 24 · El camino a Emaús')
x,y,_=pt('leones3','d','daniel'); ax,ay,_=pt('leones3','d','angel')
le=lambda s:rays('la',x-66,-60,260,8,56,86,3,.05)+halo('la',ax,ay,62)+motes(18,x-90,x+110,20,190,s,'#fff0c4',(.4,1),(-14,16),(-20,14))
S3['leones3']=scene('leones3','la',le(4),le(5),'48% 62%',rgrad('lar',x-66,-60,250,'#fff0c4',.42),alt='Daniel ora en el foso y el ángel cierra la boca de los leones')
hx,hy,_=pt('horno3','d','horno'); cx,cy,_=pt('horno3','d','cuarto')
S3['horno3']=scene('horno3','lb',halo('lb',hx,hy,90,'e3g','g')+halo('lb',cx,cy,36)+motes(18,hx-50,hx+50,hy-40,hy+40,4,'#ffc777',(.5,1.2),(-30,30),(-70,-24),(1.8,3.8)),halo('lb',hx,hy,130,'e3g','g')+halo('lb',cx,cy,40)+motes(28,hx-60,hx+60,hy-40,hy+40,4,'#ffb45a',(.5,1.3),(-36,36),(-80,-24),(1.8,3.8))+stars(14,0,150,3,40,5),'52% 60%',alt='Cuatro varones se pasean en medio del horno de fuego ante Nabucodonosor',fh=1.1)
tx,ty,_=pt('isaias3','d','trono'); ux,uy,_=pt('isaias3','d','humo')
hu='<g style="filter:blur(9px)">'+''.join(f'<ellipse cx="{a}" cy="{b}" rx="{c}" ry="{d}" fill="#fff4dc" opacity=".34" class="e3s" style="mix-blend-mode:normal;animation-duration:{7+i}s;animation-delay:-{i*1.7:.1f}s"/>' for i,(a,b,c,d) in enumerate(((90,30,90,20),(300,14,120,18),(510,34,90,20),(210,150,80,12),(420,160,80,12))))+'</g>'
S3['isaias3']=scene('isaias3','lc',hu+halo('lc',tx,ty,120)+rays('lc',tx,ty,300,18,0,360,5,.04)+smoke('lc',ux,uy,4,1.1)+mo(92,'#fff0c4',14,(40,190)),hu+halo('lc',tx,ty,130)+rays('lc',tx,ty,300,18,0,360,5,.04)+smoke('lc',ux,uy,4,1.1)+mo(92,'#ffe0a0',16,(40,190)),'50% 50%',rgrad('lcr',tx,ty,290,'#fff0c4',.40),alt='Isaías ve al Señor en su trono y a los serafines',fh=1.1)
S3['jonas3']=scene('jonas3','ld',lluv(34,'#e6eef2',.34,6)+motes(14,320,600,90,200,4,'#ffffff',(.5,1.2),(8,34),(-26,16),(1.6,3)),lluv(34,'#a9c0ea',.30,6)+motes(14,320,600,90,200,4,'#cfe0ff',(.5,1.2),(8,34),(-26,16),(1.6,3)),'48% 55%',alt='Jonás en el mar y el gran pez que Jehová tenía preparado')
sx,sy,_=pt('samuel3','n','samuel'); wx,wy,_=pt('samuel3','n','arca')
sa=lambda s:rays('le',sx-70,-50,240,7,52,84,3,.05)+halo('le',wx,wy,58)+motes(12,sx-70,sx+50,40,180,s,'#fff0c4',(.4,.9),(-12,14),(-18,12))
S3['samuel3']=scene('samuel3','le',sa(5),sa(6),'44% 62%',rgrad('ler',sx-70,-50,230,'#eef2ff',.32),alt='El niño Samuel oye la voz de Jehová junto a la lámpara y el arca',fh=1.2)
qx,qy,_=pt('lazaro3','d','lazaro')
S3['lazaro3']=scene('lazaro3','lf',halo('lf',qx,qy,46)+birds(20,.4,5,3)+mo(95,n=9),halo('lf',qx,qy,48)+stars(8,0,120,3,34,5)+mo(95,'#ffcf86',9),'52% 60%',alt='Lázaro sale del sepulcro a la voz de Jesús',fh=1.1)
zx,zy,_=pt('emaus3','d','sol'); jx,jy,_=pt('emaus3','d','jesus')
S3['emaus3']=scene('emaus3','lg',halo('lg',zx,max(zy,20),90)+rays('lg',zx,max(zy,20),330,9,10,80,4,.05)+birds(26,.45,6)+mo(96,'#ffe0b0',12),halo('lg',jx,jy,60)+stars(16,0,600,3,50,5)+lu(97),'48% 60%',rgrad('lgr',zx,max(zy,20),320,'#ffd9a0',.30),alt='Jesús camina con dos discípulos hacia Emaús')
T2='left:27%;top:3%;max-width:40%'
MAP={('daniel',4):('leones3',[['El rey','6:20','l','left:2%;top:3%;max-width:33%'],['Daniel','6:22','l','left:2%;top:3%;max-width:33%',None,1]]),
('daniel',2):('horno3',[['Los tres jóvenes','3:17','l',L,None,1],['Los tres jóvenes','3:18','l',L,None,1],['El rey','3:24','l',L],['El rey','3:25','l',L]]),
('isaias',2):('isaias3',[['Los serafines','6:3','l u','left:2%;top:56%;max-width:33%'],['Isaías','6:5','l u','left:2%;top:56%;max-width:33%'],['Un serafín','6:7','l u','left:2%;top:56%;max-width:33%'],['El Señor','6:8','l u','left:2%;top:56%;max-width:33%'],['Isaías','6:8','l u','left:2%;top:56%;max-width:33%',2]]),
('jonas',0):('jonas3',None),
('1samuel',1):('samuel3',[['Samuel','3:5','r','left:26%;top:3%;max-width:40%'],['Elí','3:5','r','left:26%;top:3%;max-width:40%',2],['Jehová','3:10','r','left:26%;top:3%;max-width:40%'],['Samuel','3:10','r','left:26%;top:3%;max-width:40%',2]]),
('juan',21):('lazaro3',[['Marta','11:21','l','left:1%;top:3%;max-width:31%'],['Jesús','11:25','l','left:1%;top:3%;max-width:31%'],['Marta','11:27','l','left:1%;top:3%;max-width:31%'],['Jesús','11:43','l','left:1%;top:3%;max-width:31%'],['Jesús','11:44','l','left:1%;top:3%;max-width:31%']]),
('lucas',30):('emaus3',[['Jesús','24:17','l','left:1%;top:3%;max-width:31%'],['Jesús','24:26','l','left:1%;top:3%;max-width:31%',None,1],['Los discípulos','24:29','r','right:3%;top:3%;max-width:36%'],['Los discípulos','24:32','r','right:3%;top:3%;max-width:36%']])}
