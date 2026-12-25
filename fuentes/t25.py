from t24 import *
TG={}; S3={}
TIT=dict(zarza3='Éxodo 3 · La zarza ardiente',pascua3='Éxodo 12 · La Pascua',becerro3='Éxodo 32 · El becerro de oro',sinai3='Éxodo 19 · El Sinaí y los mandamientos',amalec3='Éxodo 17 · Amalec y las manos de Moisés',moisesnilo3='Éxodo 2 · Moisés en el río',faraon3='Éxodo 5 · Deja ir a mi pueblo')
x,y,_=pt('zarza3','n','zarza'); x+=52; y+=4
def fz(m):
    q=random.Random(5); o=''
    for i in range(17): a=q.uniform(0,6.28); r=q.random()**.6; o+=flame('ia',x+78*r*math.cos(a),y+16+34*r*math.sin(a),q.uniform(24,46)*(1.15-.35*r),i,0 if i%5 else .5)
    return o
S3['zarza3']=scene('zarza3','ia',halo('ia',x,y,96,'e3g','g')+fz('d')+motes(16,x-50,x+50,y-60,y+20,3,'#ffc777',(.4,1),(-18,22),(-60,-26),(2.2,4.6)),halo('ia',x,y,130,'e3g','g')+fz('n')+motes(26,x-55,x+55,y-60,y+20,3,'#ffb45a',(.4,1.1),(-22,26),(-70,-26),(2.2,4.6))+stars(24,330,600,3,60,5),'58% 62%',alt='Moisés de rodillas ante la zarza que arde y no se consume',fh=1.35,skip=range(40))
lx,ly,_=pt('pascua3','n','luna')
S3['pascua3']=scene('pascua3','ib',mo(61,'#ffcf86',9),stars(14,0,90,3,50,5)+mo(61,'#ffcf86',11),'50% 62%',alt='Una familia hebrea marca con sangre el dintel la noche de la Pascua',fh=1.1)
def cumbre(k,p,m,big=1):
    x,y,_=pt(k,m,'cumbre'); y=max(y,10); n=m=='n'
    nub='<g style="filter:blur(6px)">'+''.join(f'<ellipse cx="{x+dx:.0f}" cy="{y+dy:.0f}" rx="{a}" ry="{b}" fill="{"#6a5a62" if n else "#d9d0ca"}" opacity=".62" class="e3s" style="mix-blend-mode:normal;animation-duration:{6+i}s;animation-delay:-{i*1.5:.1f}s"/>' for i,(dx,dy,a,b) in enumerate(((-34,-2,60,12),(30,2,66,13),(0,-8,80,10),(-8,12,44,8))))+'</g>'
    return nub+halo(p,x,y,96*big if n else 62,'e3g','g')+halo(p,x,y+2,40)+smoke(p,x-6,y-4,4,1.3)
ox,oy,_=pt('becerro3','d','oro')
S3['becerro3']=scene('becerro3','ic',cumbre('becerro3','ic','d')+halo('ic',ox,oy,50)+mo(62,n=8),cumbre('becerro3','ic','n')+halo('ic',ox,oy,56)+mo(62,'#ffb45a',14,(60,190)),'48% 62%',alt='El pueblo danza ante el becerro de oro y Moisés levanta las tablas',fh=1.15)
cx,cy,_=pt('sinai3','n','cumbre')
S3['sinai3']=scene('sinai3','id',cumbre('sinai3','id','d')+f'<g class="e3l">{bolt(int(cx-70),int(max(cy,8)),2,1)}</g>'+mo(63,n=6),cumbre('sinai3','id','n',1.3)+bolt(int(cx-70),int(max(cy,8)),2,1)+bolt(int(cx+60),int(max(cy,8)),5,1)+mo(63,'#ffb45a',10),'44% 58%',alt='Moisés con las tablas de la ley al pie del Sinaí que humea',fh=1.1)
S3['amalec3']=scene('amalec3','ie',birds(20,.4,6,3)+mo(64,n=8),mo(64,'#ffcf86',8),'50% 60%',alt='Aarón y Hur sostienen las manos de Moisés mientras Israel pelea contra Amalec',fh=1.1)
nx,ny,_=pt('moisesnilo3','d','nino')
S3['moisesnilo3']=scene('moisesnilo3','if',birds(22,.5,3)+shimmer(9,20,580,112,140,4,'#f2fbf8',(8,22))+mo(65,n=7),shimmer(9,20,580,112,140,4,'#ffd9c0',(8,22))+lu(66),'48% 66%',alt='La hija de Faraón encuentra a Moisés en la canastilla junto al río',fh=1.1)
S3['faraon3']=scene('faraon3','ig',rays('ig',-10,10,520,7,6,38,4,.05)+mo(67,'#fff0c4',14,(50,190)),mo(68,'#ffc777',14,(60,190)),'52% 62%',rgrad('igr',-10,10,500,'#ffedc4',.28),alt='Moisés y Aarón ante Faraón: Deja ir a mi pueblo',fh=1.15)
MAP={('exodo',2):('zarza3',[['Dios','3:5','r','left:2%;top:3%;max-width:36%'],['Dios','3:6','r','left:2%;top:3%;max-width:36%'],['Dios','3:14','r','left:2%;top:3%;max-width:36%']]),
('exodo',5):('pascua3',[['Jehová','12:13','l',L,None,1],['Un hijo','12:26','l',L],['El padre','12:27','l',L]]),
('exodo',16):('becerro3',[['El pueblo','32:1','l',L],['Moisés','32:26','l',L]]),
('exodo',10):('sinai3',[['Jehová','19:5','r',R_,None,1],['Dios','20:2','r',R_,None,1],['Dios','20:3','r',R_,None,1]]),('deuteronomio',1):('sinai3',[['Moisés','4:9','l','left:27%;top:3%;max-width:40%',None,1]]),
('exodo',8):('amalec3',[['Moisés','17:9','l','left:1%;top:3%;max-width:31%'],['Jehová','17:14','l','left:1%;top:3%;max-width:31%']]),
('exodo',1):('moisesnilo3',[['La hija de Faraón','2:6','l',L],['La hermana','2:7','r',R_],['La hija de Faraón','2:9','l',L]]),
('exodo',3):('faraon3',[['Moisés','5:1','l','left:20%;top:1%;max-width:42%',2],['Faraón','5:2','r','left:24%;top:1%;max-width:42%']])}
