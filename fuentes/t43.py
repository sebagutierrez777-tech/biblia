from t42 import *
TG={}; S3={}; MAP={}; POS={}
def esc(S,k,p,dia,noche,alt,o='50% 60%',defs='',fh=1.0,skip=()): S[k]=scene(k,p,dia,noche,o,defs,alt=alt,fh=fh,skip=skip)
def sol_(p,x,s,a0=58,a1=104,col='#ffedc4',o=.24): return rays(p,x,-75,340,7,a0,a1,s,.045), rgrad(p+'r',x,-75,340,col,o)
B8=lambda s:birds(22,.5,8)+mo(s,'#fff6dd',12); N8=lambda s,y=40,n=22:mo(s,'#ffcf86',12)+stars(n,0,600,3,y,5)
x,y,_=pt('expulsion3','d','espada'); a,b,_=pt('expulsion3','d','querubin'); r,g=sol_('q7a',60,4,30,76)
gir=lambda:''.join(f'<ellipse cx="{R(x)}" cy="{R(y)}" rx="{w}" ry="{h}" fill="none" stroke="#ffc45a" stroke-width="1.6" stroke-dasharray="26 40" stroke-linecap="round" opacity=".6" class="e3r" style="animation-duration:{d}s"/>' for w,h,d in ((30,34,1.5),(22,40,2.1)))
ex=lambda s:halo('q7a',a,b-10,74)+gir()+polvo(470,234,5,'#d8b890',1.1)
esc(S3,'expulsion3','q7a',r+ex(4)+mo(261,'#ffe9b0',14),ex(5)+N8(261,30),'El querubín con la espada encendida guarda el huerto mientras Adán y Eva se van vestidos con pieles','46% 60%',g,.9)
x,y,_=pt('enoc3','d','luz'); en=lambda s:halo('q7b',x,y,110)+rays('q7b',x,y-10,420,14,120,230,s,.04)+mo(262,'#fff1cf',18)
esc(S3,'enoc3','q7b',en(4)+birds(22,.5,8),en(5)+stars(16,0,600,3,30,5),'Enoc camina con Dios hacia la luz mientras su familia lo mira','56% 60%',rgrad('q7br',x,y-10,420,'#fff1c8',.34))
r,g=sol_('q7c',180,4); esc(S3,'melqui3','q7c',r+B8(263),N8(263,36),'Melquisedec, rey de Salem, bendice a Abram y le ofrece pan y vino','46% 60%',g)
x,y,_=pt('agar3','d','angel'); w_,z_,_=pt('agar3','d','agua'); ag2=lambda s,c:halo('q7d',x,y+16,92)+rays('q7d',x,y,210,14,0,360,s,.03)+shimmer(5,w_-34,w_+30,z_-3,z_+4,3,c,(6,18))+mo(264,'#fff1cf',14)
esc(S3,'agar3','q7d',ag2(4,'#f2fbff'),ag2(5,'#cfe0ff')+stars(34,0,600,3,70,5),'El ángel de Jehová habla con Agar junto a la fuente en el desierto','52% 60%',rgrad('q7dr',x,y,210,'#fff1c8',.30))
x,y,_=pt('isaacnace3','d','bebe'); esc(S3,'isaacnace3','q7e',halo('q7e',x,y,34)+B8(265),halo('q7e',x,y,40)+N8(265,22,10),'Sara ríe con Isaac recién nacido en brazos junto a Abraham','48% 62%')
r,g=sol_('q7f',200,4); esc(S3,'rebeca3','q7f',r+B8(266)+shimmer(4,392,520,176,182,3,'#f2fbff',(8,22)),N8(266,16,8),'Rebeca da de beber al siervo de Abraham junto al pozo','48% 60%',g)
x,y,_=pt('esaujacob3','d','guiso'); esc(S3,'esaujacob3','q7g',smoke('q7g',x,y-10,5,.8)+B8(267),smoke('q7g',x,y-10,5,.8)+N8(267,26,12),'Jacob ofrece el guiso rojo a Esaú, que vuelve cansado del campo','50% 62%',fh=.9)
r,g=sol_('q7h',250,4); esc(S3,'raquel3','q7h',r+B8(268),N8(268,28,14),'Jacob remueve la piedra del pozo delante de Raquel y sus ovejas','50% 60%',g)
POS={'expulsion3':('l',L_(42,56,1)),'melqui3':('l',L_(2,92,1)),'agar3':{'*':('l',L_(2,44)),'Agar':('l',L_(2,44))},'isaacnace3':('l',L_(2,92,1)),'rebeca3':('l',L_(2,84,1)),'esaujacob3':{'*':('l',L_(1,40,1)),'Esaú':('r',Rr(1,34,1))}}
MAP={**MAPDE(list(S3),POS),**{('genesis',4):('enoc3',None),('genesis',20):('raquel3',None)}}
