from t45 import *
TG={}; S3={}
esc(S3,'mefiboset3','r1a',mo(291,'#f6e4c0',14),mo(291,'#ffcf86',16),'Mefi-boset come a la mesa del rey David','50% 60%',skip=(2,3))
jr=J('jehu3','d')['ruedas'][0]; jp=lambda c:polvo(jr[0]-20,226,9,c,1.5)+polvo(120,230,7,c,1.4)+polvo(520,206,6,c,1.2)+f'<ellipse cx="{R(jr[0]-5)}" cy="{R(jr[1]-20)}" rx="26" ry="36" fill="none" stroke="#f0dcb0" stroke-width="1.3" stroke-dasharray="10 16" opacity=".5" class="e3r" style="animation-duration:.8s"/>'
esc(S3,'jehu3','r1b',jp('#e6cfa4')+birds(20,.5,8),jp('#b09068')+N8(292,30,18),'Jehú avanza impetuosamente en su carro','46% 60%')
x,y,_=pt('cofre3','d','cofre'); r,g=sol_('r1c',260,4); gl=''.join(f'<circle cx="{R(x+dx)}" cy="{R(y+dy)}" r="1.1" fill="#fff6c8" class="e3t" style="animation-delay:-{i*.6:.1f}s"/>' for i,(dx,dy) in enumerate(((-16,1),(-6,-2),(5,0),(14,2),(20,-1))))
esc(S3,'cofre3','r1c',r+gl+mo(293,'#fff6dd',12),gl+mo(293,'#ffcf86',12)+stars(8,0,100,3,40,5),'El pueblo echa sus ofrendas en el arca para reparar el templo','50% 60%',g)
T2=J('saba3','d')['tesoro']; gl=''.join(f'<circle cx="{R(t[0]+dx)}" cy="{R(t[1]+dy)}" r="1.2" fill="#fffbe0" class="e3t" style="animation-delay:-{i*.5:.1f}s"/>' for t in T2 for i,(dx,dy) in enumerate(((-18,-2),(-7,-6),(6,-4),(15,-1))))
esc(S3,'saba3','r1d',gl+mo(294,'#f6e4c0',14),gl+mo(294,'#ffcf86',16),'La reina de Sabá trae sus regalos a Salomón','48% 60%',skip=(0,1))
x,y,_=pt('confesion3','d','esdras'); esc(S3,'confesion3','r1e',halo('r1e',x,y,60)+lluv(34,'#e6eef2',.26,8),halo('r1e',x,y,64)+lluv(34,'#a9c0ea',.24,8),'Esdras ora de rodillas ante el templo y el pueblo llora bajo la lluvia','50% 60%')
r,g=sol_('r1f',300,4,72,108); esc(S3,'danielmesa3','r1f',r+mo(296,'#fff1cf',14),mo(296,'#ffcf86',14)+stars(8,170,430,4,40,5),'Daniel y sus amigos comen legumbres y agua en Babilonia','50% 60%',g,skip=(0,1))
def met(col,n=14):
    import random; q=random.Random(7); return ''.join(f'<path d="M0,0 l10,-30" stroke="{col}" stroke-width="{q.choice([1.4,2,2.6])}" stroke-linecap="round" style="offset-path:none"><animateTransform attributeName="transform" type="translate" from="{q.uniform(60,680):.0f} -40" to="{q.uniform(-40,520):.0f} 260" dur="{q.uniform(1.1,2.2):.1f}s" begin="-{q.uniform(0,2.2):.1f}s" repeatCount="indefinite"/></path>' for _ in range(n))
gg=lambda:C2('gog3','r1g',1.8)+lluv(26,'#e6e2ea',.3,8)+met('#ffb45a')+br(12)
esc(S3,'gog3','r1g',gg(),gg(),'Granizo y fuego caen sobre los ejércitos de Gog','50% 60%',skip=(0,1,2,3))
r,g=sol_('r1h',210,4); esc(S3,'jetro3','r1h',r+mo(298,'#fff1cf',12),N8(298,30,22),'Jetro aconseja a Moisés delante del pueblo','48% 60%',g)
POS={'mefiboset3':('l',L_(18,64,1)),'jehu3':{'*':('l',L_(37,48,1)),'Jehú':('l',L_(37,40,1))},'saba3':('l',L_(41,58,1)),'confesion3':('l',L_(18,64,1)),'danielmesa3':('l',L_(18,64,1)),'gog3':('l',L_(16,68,1)),'jetro3':('l',L_(2,60,1))}
MAP={**MAPDE(list(S3),POS),('2reyes',4):('cofre3',None)}
