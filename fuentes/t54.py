from t53 import *
TG={}; S3={}

esc(S3,'febe3','s7a',mo(381,'#f6e4c0',14),mo(381,'#ffcf86',14)+stars(8,30,110,24,80,5)+stars(8,492,560,24,80,6),'Febe entrega a los hermanos de Roma la carta de Pablo','48% 60%')
r,g=sol_('s7b',260,4); esc(S3,'onesimo3','s7b',r+B8(382),N8(382,30),'Filemón recibe a Onésimo como a hermano amado','48% 60%',g)
esc(S3,'amor3','s7c',rays('s7c',120,-20,380,6,30,72,4,.045)+mo(383,'#fff1cf',14),mo(383,'#ffcf86',14)+stars(8,76,188,6,60,5),'La iglesia cuida con amor a un enfermo y a los necesitados','48% 60%',rgrad('s7cr',120,-20,380,'#ffedc4',.24))
r,g=sol_('s7d',300,4); esc(S3,'cananea3','s7d',r+B8(384),N8(384,40),'La mujer cananea ruega a Jesús por su hija','48% 60%',g)
x,y,_=pt('cristoeres3','d','jesus'); r,g=sol_('s7e',250,4,64,110); esc(S3,'cristoeres3','s7e',r+halo('s7e',x,y-8,44)+shimmer(18,4,72,166,236,4,'#f4ffff',(6,20))+B8(385),halo('s7e',x,y-8,50)+shimmer(18,4,72,166,236,4,'#cfe0ff',(6,20))+N8(385,14)+br(27),'En Cesarea de Filipo, Pedro confiesa que Jesús es el Cristo','50% 60%',g)
r,g=sol_('s7f',290,4); esc(S3,'diezleprosos3','s7f',r+B8(386),N8(386,40),'De los diez leprosos sanados, solo el samaritano vuelve a dar gracias','52% 60%',g)
r,g=sol_('s7g',300,4); esc(S3,'fiestas3','s7g',r+B8(387),N8(387,26),'Israel celebra la fiesta de los tabernáculos bajo las enramadas','50% 60%',g)
x,y,_=pt('jubileo3','d','cuerno'); on=lambda:''.join(f'<ellipse cx="{R(x+4)}" cy="{R(y-2)}" rx="{9+i*10}" ry="{7+i*8}" fill="none" stroke="#fff0d0" stroke-width="1" opacity=".34" class="e3s" style="animation-delay:-{i*.8:.1f}s"/>' for i in range(4)); r,g=sol_('s7h',200,4); esc(S3,'jubileo3','s7h',r+B8(388),N8(388,40),'Suena la trompeta del jubileo y los siervos quedan libres','50% 58%',g)
POS={'febe3':('l',L_(16,68,1)),'onesimo3':('l',L_(10,76,1)),'amor3':('l',L_(18,66,1)),'cananea3':{'*':('l',L_(10,76,1)),'Jesús':('r',Rr(8,60,1))},'cristoeres3':{'*':('l',L_(18,70,1)),'Pedro':('r',Rr(4,50,1))},'diezleprosos3':('r',Rr(4,66,1)),'fiestas3':('l',L_(14,72,1)),'jubileo3':('r',Rr(1,54,1))}
MAP=MAPDE(list(S3),POS)
