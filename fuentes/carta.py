# carta.py: dorso 3D de las cartas de Memoria → site/img/jg/carta.webp
from guion import *
def carta():
    reset(); g=simple('#d9a640',.26,1.0); az=fabric('#123a63'); W,H=1.5,2.0;OZ=.09
    box((0,.10,OZ),(W,.10,H),az,.05)
    for x in (-W/2+.07,W/2-.07): box((x,.0,OZ),(.07,.14,H-.08),g,.03)
    for z in (-H/2+.07,H/2-.07): box((0,.0,z+OZ),(W-.08,.14,.07),g,.03)
    for x in (-W/2+.20,W/2-.20): box((x,.02,OZ),(.018,.07,H-.36),g,.006)
    for z in (-H/2+.20,H/2-.20): box((0,.02,z+OZ),(W-.36,.07,.018),g,.006)
    # libro abierto
    pg=simple('#f6ead0',.6); ta=simple('#6a2a1c',.5)
    for s in (-1,1):
        V=[];n=16
        for i in range(n+1):
            t=i/n; X=s*(.02+.42*t); Y=-.10-.10*math.sin(math.pi*min(1,t*1.25)*.8)*(1-.55*t)
            V+= [(X,Y,-.34+.03*t),(X,Y,.22+.03*t)]
        mesh('pag%d'%s,V,[((2*i,2*i+2,2*i+3,2*i+1) if s>0 else (2*i,2*i+1,2*i+3,2*i+2)) for i in range(n)],pg)
        box((s*.235,.0,-.05),(.47,.05,.64),ta,.02)
        for j in range(6): box((s*.25,-.172,.13-.075*j),(.26,.012,.012),simple('#8a7350',.8),.002)
    # rayos y llama sobre el libro
    for i in range(9):
        a=math.radians(30+15*i); r0,r1=.20,.36 if i%2 else .44; x0,z0,x1,z1=r0*math.cos(a),r0*math.sin(a),r1*math.cos(a),r1*math.sin(a); tubo3([(x0,-.02,.40+z0),(x1,-.02,.40+z1)],lambda t:.014*(1-.7*t),g,8)
    lathe([(.085*(math.sin(math.pi*u)**.75)*(1.25-.75*u)+.0008,-.13+.33*u) for u in np.linspace(0,1,24)],(0,-.05,.42),simple('#ffb84a',.4,0,'#ff9a2a',2.2),32)
    for x in (-1,1):
        for z in (-1,1): lathe([(.001,.05),(.045,.03),(.05,0)],(x*(W/2-.2),-.03,z*(H/2-.2)+OZ),g,20)
    light('AREA',(-2.2,-3.2,2.6),(0,0,0),330,(1,.93,.80),1.6); light('AREA',(2.4,-2.6,-.6),(0,0,0),90,(.7,.82,1),1.4); light('AREA',(0,-1.4,2.6),(0,0,.3),50,(1,.85,.6),.6)
carta(); s=S(); cam((0,-7.4,.09),(0,0,.09),125,7.4,16); s.render.resolution_x=480; s.render.resolution_y=640; s.render.resolution_percentage=100
s.view_settings.view_transform='AgX'
go('carta_x',90)
