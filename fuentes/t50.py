from t49 import *
TG={}; S3={}
esc(S3,'favoritismo3','s3a',mo(331,'#f6e4c0',14),mo(331,'#ffcf86',14)+stars(5,492,580,24,60,5),'Un rico con anillo de oro y un pobre entran a la reunión de la iglesia','46% 60%')
esp=lambda c:shimmer(40,0,600,92,128,5,c,(12,40))
esc(S3,'timon3','s3b',esp('#f2fbff')+birds(26,.55,8,5)+motes(16,40,300,150,230,4,'#eef8ff',(.5,1.0),(-26,10),(-26,-6),(2.5,5)),esp('#a9c0ea')+motes(16,40,300,150,230,4,'#cfe0ff',(.5,1.0),(-26,10),(-26,-6),(2.5,5)),'El piloto gobierna una gran nave con un timón muy pequeño','40% 60%')
esc(S3,'familia3','s3c',mo(333,'#f6e4c0',14),mo(333,'#ffcf86',16)+stars(8,24,120,22,60,5)+stars(8,484,580,22,60,6),'Una familia cristiana da gracias en la mesa','50% 62%')
r,g=sol_('s3d',290,4,62,118); esc(S3,'adoracion3','s3d',r+mo(334,'#fff1cf',18),mo(334,'#ffcf86',18),'La iglesia canta y alaba a Dios en el patio de una casa','48% 60%',g)
x,y,_=pt('aguijon3','d','pablo'); gr=lambda s:rays('s3e',x+30,-60,330,10,72,108,s,.05)+halo('s3e',x,y,74)+motes(18,x-60,x+60,30,200,s,'#fff6da',(.5,1.1),(-12,12),(-36,-12))
esc(S3,'aguijon3','s3e',gr(4),gr(5)+stars(16,226,420,3,40,5),'Pablo ora de rodillas y recibe la gracia de Dios en su debilidad','50% 62%',rgrad('s3er',x+30,-60,330,'#fff1c8',.40))
x,y,_=pt('ofrenda3','d','cesto'); gl=''.join(f'<circle cx="{R(x+dx)}" cy="{R(y+dy)}" r="1.1" fill="#fff6c8" class="e3t" style="animation-delay:-{i*.6:.1f}s"/>' for i,(dx,dy) in enumerate(((-12,0),(-4,-3),(5,-1),(12,1))))
esc(S3,'ofrenda3','s3f',gl+mo(336,'#f6e4c0',14),gl+mo(336,'#ffcf86',14)+stars(5,20,100,24,60,5),'La iglesia reúne una ofrenda para los hermanos necesitados','50% 60%')
x,y,_=pt('timoteo3','d','rollo'); esc(S3,'timoteo3','s3g',rays('s3g',120,-20,380,6,36,76,4,.045)+halo('s3g',x,y,40)+mo(337,'#fff1cf',14),halo('s3g',x,y,46)+mo(337,'#ffcf86',14)+stars(8,76,200,3,50,5),'Eunice y Loida enseñan las Escrituras al niño Timoteo','48% 62%',rgrad('s3gr',120,-20,380,'#ffedc4',.24))
x,y,_=pt('ancianos3','d','anciano'); esc(S3,'ancianos3','s3h',rays('s3h',300,-60,320,7,70,110,4,.045)+halo('s3h',x,y,58)+mo(338,'#fff1cf',14),halo('s3h',x,y,62)+mo(338,'#ffcf86',14)+stars(8,224,376,20,50,5),'Tito establece ancianos en Creta con imposición de manos','50% 60%',rgrad('s3hr',300,-60,320,'#ffedc4',.24))
esc(S3,'concilio3','s3i',mo(339,'#f6e4c0',14),mo(339,'#ffcf86',14)+stars(5,36,120,24,60,5),'Los apóstoles y los ancianos se reúnen en Jerusalén','50% 60%')
POS={'favoritismo3':('l',L_(18,58,1)),'timon3':('l',L_(1,68,1)),'familia3':('l',L_(18,64,1)),'adoracion3':('l',L_(16,68,1)),'aguijon3':('l',L_(1,43,1)),'ofrenda3':('l',L_(18,64,1)),'timoteo3':('l',L_(1,62,1)),'ancianos3':('l',L_(18,64,1)),'concilio3':('l',L_(18,64,1))}
MAP=MAPDE(list(S3),POS)
