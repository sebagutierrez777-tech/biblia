from sc13 import *
def saulo3(night=False):
    reset(); HAZE[0]=HZ(night,'#d2c3a6','#24345a',280,.68)
    if night: w=skynight(moon=(26,-130),mst=.8,low='#3a4f80',high='#080e22',stars=1.2)
    else: w,*_=skyday(elev=58,rot=-120,cloud=.5,sun=5,scol=(1,.92,.76),seed=5.1)
    sd=(.10,1,.20); glow(w,sd,'#fff2cc',26,1.4 if not night else 1.0); h=lambda X,Y:(fbm(X*.25+5,Y*.25,3,6)-.5)*.5*np.clip(abs(X-.1)/2.4-.4,0,1)+(fbm(X*1.5,Y*1.5,7,4)-.5)*.07; grid(-46,46,-9,110,440,480,h,earth('#a38658','#cdb07c','#7f7c44',.14,.8)); z=seat(h); rocks(160,(-10,10,-5,10),h,rock('#8a7c68','#c0b096',1.1,.2),(.03,.3),5); grass(1300,(-12,12,-6,12),h,'#8a8444',.15,5,col2='#c9ae5c')
    V=[];F=[]
    for i in range(110): y=-8+i*.95; cx=.1+1.5*math.sin(y*.08); V+=[(cx-1.7,y,z(cx-1.7,y)+.045),(cx,y,z(cx,y)+.06),(cx+1.7,y,z(cx+1.7,y)+.045)]
    F=[(3*i+a,3*i+a+1,3*i+a+4,3*i+a+3) for i in range(109) for a in (0,1)]; mesh('senda',V,F,earth('#bfa274','#dfc798','#8a7a4a',.0,1.4))
    # Damasco
    wl=ashlar('#c9b086',2.4,1.1,.03,.5); r=np.random.RandomState(5); cs=[plaster('#d8c39c'),plaster('#c4aa80')]; box((4,92,3.2),(76,3,7.4),wl,0); [box((x,91,4.6),(6,6,11),wl,0) for x in (-32,-14,4,22,40)]; box((9.5,90,2.6),(4.2,3,5.2),simple('#2a1c12',.9),0); [box((x,y,3+s*.6),(s,s,s*1.3),cs[i%2],0,r.uniform(-7,7)) for i in range(60) for x,y,s in [(r.uniform(-32,40),r.uniform(97,130),r.uniform(4,7))]]; [palm3(x,86,6,z(x,86)) for x in (-22,-8,16,30)]; hm=lambda X,Y:-6+fbm(X*.012+4,Y*.012,5,8,True)**1.4*60*np.clip((Y-140)/70,0,1); grid(-340,340,120,460,360,200,hm,earth('#9a8258','#bca274','#66703c',.1,.04))
    e=who('caido',-.35,.25,62,z(-.3,.2),0,tunic='#c9b48c',aba='#6a2f3a',belt='#4a2f1c',haircol='#2a1a10',tone='#a06c48',hd=.95); mark('saulo',(-.3,.2,.8)); light('AREA',(.7,-.6,7.5),(-.35,.2,.4),900 if not night else 700,(1,.96,.82),1.0); mark('cielo',(2.0,20,14)); 
    animal('caballo',1.75,1.15,z(1.7,1.1),-128,.95,'#5a3a24',.55); 
    for n,x,y,rz,k in (('guerrero',-1.95,1.05,40,0),('manC',2.95,.35,-60,3),('manB',3.75,1.3,-54,5),('guerrero',-3.0,.35,56,1),('manC',-3.95,1.2,60,7)):
        if n=='guerrero': guerrero(x,y,z(x,y),rz,1,k,'#8d9096',tun='#7a4a34',grebas=False)
        else: who(n,x,y,rz,z(x,y),k)
    animal('asno',-5.0,2.2,z(-5,2.2),70,.82,'#8a8078',.4,'#2a2420')
    if night: torchpole(-1.45,1.6,z(-1.4,1.6),1.9,80); torchpole(3.4,-.35,z(3.4,-.3),1.9,80)
    light('AREA',(-3,-7,3.6),(0,0,.9),120 if night else 220,(.9,.92,1),3)
    cam((0,-8.4,1.6),(0,0,1.40),40,8.8,6.3)
def etiope3(night=False):
    reset(); HAZE[0]=HZ(night,'#d2c6ac',a=260,s=.68)
    if night: w=dusk(-44); HAZE[0]=('#9a7a80',260,.62,.6)
    else: w,*_=skyday(elev=36,rot=-126,cloud=.42,sun=5,scol=(1,.89,.68),seed=8.4)
    f=lambda X,Y:(fbm(X*.25+5,Y*.25,3,6)-.5)*.4-1.0*np.exp(-(((X-4.6)/2.6)**2+((Y-3.4)/1.7)**2)**1.4)+(fbm(X*1.5,Y*1.5,7,4)-.5)*.07; grid(-46,46,-9,90,460,440,f,earth('#a08458','#cbae7c','#74803a',.18,.8)); z=seat(f); mesh('estanque',[(4.6+3.6*math.cos(a),3.4+2.6*math.sin(a),-.30) for a in np.linspace(0,6.283,49)[:-1]],[tuple(range(48))],water('#3f7a70' if not night else '#3a4a66',.04,3,.3,.03)); juncos([(3.0,4.9,-.3,.4),(6.6,4.4,-.3,.4),(7.4,3.0,-.2,.3)],70,1.4); rocks(130,(-10,10,-5,8),f,rock('#8a7c68','#c0b096',1.1,.2),(.03,.28),5); grass(1600,(-12,12,-6,10),f,'#7f8440',.15,5,col2='#c9ae5c'); palm3(6.9,5.6,4.4,z(6.9,5.6)-.1); palm3(-7.2,4.6,4.8,z(-7.2,4.6)-.1); palm3(8.6,8,5.2,z(8.6,8)-.1)
    # carro del eunuco
    s=1.08; x0,y0,rz=-.55,.75,68; zz=z(x0,y0)
    for i,sx in enumerate((-.36,.36)): q=Matrix.Rotation(math.radians(rz),4,'Z')@Vector((sx*s,-1.75*s,0)); animal('caballo',x0+q.x,y0+q.y,z(x0+q.x,y0+q.y),rz,s*.93,('#efe8dc','#6a4426')[i],.25 if i else -.2,('#d0c6b4','#1a120c')[i])
    M=Matrix.Translation((x0,y0,zz))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Scale(s,4); wd=ashlar('#7a4a28',2,.14,.01,.5); gd=simple('#c9962e',.3,.9); pr=fabric('#6a2450')
    for sx in (-1,1):
        for yy in (-.25,1.25): rueda(M@Matrix.Translation((sx*.72,yy,.46)),.46,simple('#5a3720',.6),8)
    def B(c,q,m,bv=.02): o=box(c,q,m,bv); o.data.transform(M); return o
    B((0,.5,.62),(1.15,2.1,.10),wd); [B((sx*.58,.5,.86),(.06,2.1,.44),wd) for sx in (-1,1)]; [B((sx*.60,.5,1.09),(.05,2.14,.05),gd) for sx in (-1,1)]; B((0,1.52,.98),(1.15,.06,.66),wd); B((0,1.0,.80),(1.0,.62,.26),pr,.05); [B((sx*.54,yy,1.75),(.05,.05,1.45),gd,.01) for sx in (-1,1) for yy in (-.45,1.48)]
    o=grid(-.72,.72,-.72,1.75,40,60,lambda X,Y:2.50+.10*np.cos(X*2.2)-.05*np.sin((Y+.7)*2.6)**2+.012*np.sin(X*18),pr,'tent'); o.data.transform(M); o=lathe([(.035,0),(.03,2.3)],(0,0,0),wd,10); o.data.transform(M@Matrix.Translation((0,-.35,.62))@Matrix.Rotation(1.5708+.14,4,'X'))
    q=M@Vector((0,.80,.68)); e=who('sitking',q.x,q.y,rz-34,q.z,0,.97,tunic='#efe6d0',belt='#c9962e',haircol='#0c0807',tone='#4a2c1c',hd=.9); scroll(e,.34,.34); mark('eunuco',(q.x,q.y,q.z+1.2))
    who('orator',-2.30,-.05,104,z(-2.3,0),0,tunic='#d8cbae',aba='#4f6a5a',belt='#5a3a26',haircol='#2e1c10',tone='#a8744c',hd=.95); who('manA',2.75,1.35,-80,z(2.7,1.3),3,tunic='#efe6d0',aba='#8a4a2a',tone='#4a2c1c',haircol='#0c0807'); who('manC',-3.45,1.0,70,z(-3.4,1),1,tunic='#e8dcc0',aba='#3a4a7a',tone='#5a3622',haircol='#0c0807',belt='#c9962e')
    for i,(x,y) in enumerate(((-4.4,2.0),(-5.6,2.7))): fiera('camello',x,y,z(x,y),76,.92,.4 if i else -.4); 
    hm=lambda X,Y:-4+fbm(X*.012+7,Y*.012,5,8)**1.4*34*np.clip((Y-90)/70,0,1); grid(-340,340,80,460,360,200,hm,earth('#ad9264','#d0b684','#7a7a44',.08,.04))
    if night: torchpole(-1.95,2.1,z(-1.9,2),1.9,110); torchpole(2.35,.35,z(2.3,.3),1.9,110); light('AREA',(0,-7,3.6),(0,0,1),140,(1,.8,.6),3)
    else: light('AREA',(-1,-7,3.6),(0,0,1.1),280,(1,.94,.82),4)
    cam((.1,-8.8,1.75),(.1,0,1.42),39,9.4,6.3)
def filipos3(night=False):
    reset(); HAZE[0]=None
    skynight(moon=(30,-16),mst=.9 if night else 1.8,low='#2a4877' if night else '#4a6294',high='#070e22' if night else '#16224e',stars=1.2)
    st=ashlar('#7d7364',.95,.46,.024,.42,var=.2); fl=ashlar('#6f675a',.8,.6,.02,.45,axis='xy',var=.16); grid(-9,9,-9,6,240,200,lambda X,Y:(fbm(X*2,Y*2,5,4)-.5)*.05,fl); ir=simple('#4a4c52',.4,.9); wd=ashlar('#5a3d24',.24,9,.012,.4,var=.2)
    box((-4.4,3.9,2.2),(5.0,.6,4.4),st,.03); box((4.9,3.9,2.2),(4.4,.6,4.4),st,.03); box((.35,3.9,3.7),(4.8,.6,1.4),st,.03); [box((s*7.0,0,2.2),(.6,9,4.4),st,.03) for s in (-1,1)]; box((0,0,4.4),(15,10,.3),st,0)
    # puertas abiertas por el temblor
    for x,a in ((-1.75,-1.15),(2.45,1.05)): o=box((0,0,0),(1.75,.10,2.9),wd,.02); s=-1 if x<0 else 1; o.data.transform(Matrix.Translation((x,3.6,1.45))@Matrix.Rotation(-a,4,'Z')@Matrix.Translation((-s*.88,0,0))); [ (lambda b:b.data.transform(Matrix.Translation((x,3.6,1.45))@Matrix.Rotation(-a,4,'Z')@Matrix.Translation((-s*.88,0,0))))(box((0,-.06,q),(1.7,.04,.10),ir,.01)) for q in (-.9,.9)]
    r=np.random.RandomState(4); bloques([(r.uniform(-5,5),r.uniform(1.6,3.3),.09,r.uniform(.12,.34),r.uniform(.12,.3),r.uniform(.1,.24)) for _ in range(44)],st,6); 
    jeru(True,26,90,-45,45,-5,70,8,muro=False,templo=False,cols=('#8a8070','#7a7060','#968a76'))
    p1=who('raise',-1.95,.35,30,0,0,tunic='#d0c2a2',belt='#5a3a24',haircol='#4a3a30',tone='#a06c48',hd=.95); p2=who('orator',-.95,.75,12,0,1,tunic='#c9b48c',aba='#7b3b2c',belt='#4a2f1c',haircol='#30211a',tone='#a8744c',hd=.95); mark('pablo',(-1.4,.5,1.8))
    # cepo y cadenas sueltas
    box((-2.7,-.45,.14),(1.5,.30,.24),wd,.02); [lathe([(.001,0),(.075,0),(.075,.31),(.001,.31)],(0,0,0),simple('#120c08',.9),16).data.transform(Matrix.Translation((-3.05+.35*i,-.60,.15))@Matrix.Rotation(-1.5708,4,'X')) for i in range(3)]
    for (cx,cy) in ((-1.35,-.55),(.15,-.85),(3.2,.2)):
        for i in range(12): V=[];a0=i*.45; V=[((.045+.011*math.cos(v))*math.cos(u)*1.35,(.045+.011*math.cos(v))*math.sin(u),.011*math.sin(v)) for u in np.linspace(0,6.283,13)[:-1] for v in np.linspace(0,6.283,7)[:-1]]; F=[(q*6+v,((q+1)%12)*6+v,((q+1)%12)*6+(v+1)%6,q*6+(v+1)%6) for q in range(12) for v in range(6)]; o=mesh('ch',V,F,ir); o.data.transform(Matrix.Translation((cx+.085*i,cy+.10*math.sin(a0),.04))@Matrix.Rotation(1.2*(i%2),4,'X'))
    e=who('kneelpray',.55,.20,-66,0,2,tunic='#8a2f28',aba='#5a4438',belt='#4a2f1c',haircol='#1d130c',tone='#a8744c',hd=.95); mark('carcelero',(.55,.2,1.2)); g=guerrero(1.75,1.05,0,-40,1,1,'#8d9096',tun='#7a2f28',lanza=False); tea(g,'L',.6,(0,0),.24,60); g=guerrero(3.05,1.75,0,-30,1,2,'#8d9096',tun='#7a2f28')
    for n,x,y,rz,k in (('sitblind',-4.15,1.1,40,6),('manC',-3.45,1.9,30,3),('publican',4.5,.75,-46,9),('sitblind',3.95,-.35,-60,8),('manB',-5.0,2.2,40,5)): who(n,x,y,rz,0,k)
    lampobj((-3.2,3.55,1.9),2.2,True,40); box((-3.2,3.58,1.85),(.4,.3,.06),wd,.01); lampobj((4.6,3.55,1.9),2.2,True,40); box((4.6,3.58,1.85),(.4,.3,.06),wd,.01)
    light('AREA',(.4,5.2,3.4),(.3,.5,.6),150 if night else 330,(.66,.8,1),1.8); light('AREA',(0,-6.5,3.3),(0,.3,.9),95 if night else 190,(1,.80,.56),3); light('POINT',(1.4,.0,2.0),e=60,col=(1,.6,.28),size=.15)
    cam((0,-7.8,1.6),(0,0,1.36),41,8.4,6.3)
def naufragio3(night=False):
    reset(); HAZE[0]=('#5d6e78' if not night else '#152540',120,.8,.64 if not night else .5)
    if night: w,*_=skyday(elev=14,rot=-130,cloud=.98,cs=.6,sun=1.5,scol=(.6,.74,1),grad=[(0,'#3a4c70'),(.16,'#1a2747'),(1,'#050a18')],ccol='#2c3a58',cdark='#070c1a',seed=2.4,cloudst=.9)
    else: w,*_=skyday(elev=20,rot=-130,cloud=.98,cs=.6,sun=2.8,scol=(1,.86,.66),grad=[(0,'#c9b8a4'),(.10,'#8a939a'),(.4,'#46525e'),(1,'#1e2630')],ccol='#7a848c',cdark='#232a33',seed=2.4,cloudst=.9)
    glow(w,(.5,1,.06),'#ffe0b0' if not night else '#a9c0ea',18,.5 if not night else .2)
    f=oleaje(night,1.05,'#23505a',13); n0=set(bpy.context.scene.objects); barco(0,0,0,1.0,night,0)
    M=Matrix.Translation((1.2,9.5,-.35))@Matrix.Rotation(math.radians(-24),4,'Z')@Matrix.Rotation(-.20,4,'Y')@Matrix.Rotation(-.16,4,'X')
    for o in list(bpy.context.scene.objects):
        if o in n0 or o.type!='MESH': continue
        if o.name.split('.')[0]=='sail':
            # vela rasgada
            me=o.data; import bmesh; bm=bmesh.new(); bm.from_mesh(me); D=[fa for fa in bm.faces if mn.noise(fa.calc_center_median()*1.3)>.16 or fa.calc_center_median().z<4.2+1.6*mn.noise(Vector((fa.calc_center_median().x*1.5,3,1)))]; bmesh.ops.delete(bm,geom=D,context='FACES'); bm.to_mesh(me); bm.free()
        o.data.transform(M)
    for n,x,yy,rz,k in (('raise',-3.6,-.35,10,4),('pull',-2.2,-.2,30,3),('raise',2.2,-.3,-20,6),('manC',3.4,-.2,-24,7),('kneelpray',.9,-.4,0,8)): p=M@Vector((x,yy,1.1)); who(n,p.x,p.y,rz,p.z,k)
    who('orator',*(lambda p:(p.x,p.y,-8,p.z))(M@Vector((-.7,-.55,1.1))),0,tunic='#d0c2a2',aba='#7b3b2c',belt='#4a2f1c',haircol='#30211a',tone='#a8744c',hd=.95); mark('pablo',tuple(M@Vector((-.7,-.55,3.0))))
    # tablas y gente nadando
    pw=ashlar('#7a5232',2.2,.3,.012,.4,axis='xy',var=.2); r=np.random.RandomState(3); zf=lambda x,y:float(f(np.array(float(x)),np.array(float(y))))
    for i,(x,y,L,a) in enumerate(((-2.65,.35,2.3,.3),(2.05,.15,2.1,-.35),(4.3,2.0,2.2,.5),(-4.9,2.6,2.0,-.2),(.1,2.3,1.6,.9),(-.9,-1.2,1.3,-.5),(5.6,.4,1.4,.2))): o=box((0,0,0),(L,.36,.08),pw,.02); o.data.transform(Matrix.Translation((x,y,zf(x,y)+.10))@Matrix.Rotation(a,4,'Z')@Matrix.Rotation(r.uniform(-.12,.12),4,'Y'))
    for n,x,y,rz,k,dz in (('raise',-1.55,.25,30,2,-1.02),('jreach',-3.2,.05,-70,5,-1.0),('raise',2.35,-.35,-20,7,-1.05),('jreach',1.35,-.05,60,1,-1.0),('raise',4.5,1.5,-30,3,-1.05),('raise',-5.0,2.1,40,9,-1.05)): who(n,x,y,rz,zf(x,y)+dz,k)
    # playa de Malta
    hm=lambda X,Y:-3+26*np.clip((X-14)/40,0,1)**.8*np.clip((Y-34)/14,0,1)+fbm(X*.05,Y*.05,3,6)*7*np.clip((X-8)/20,0,1)*np.clip((Y-34)/10,0,1); grid(4,150,30,150,260,200,hm,rock('#5f6258','#9a9a84',.08,.2))
    light('AREA',(-4,-6,5),(-.4,1,1),320 if not night else 210,(1,.93,.82) if not night else (.74,.85,1),2.6)
    cam((0,-9.2,2.4),(0,0,2.05),37,12,6.3)
def nuevajer3(night=False):
    reset(); HAZE[0]=None
    if night: w=skynight(mst=.7,moon=(40,-120),low='#4a62a0',high='#0a1230',stars=1.7,milky=.9)
    else: w,*_=skyday(elev=26,rot=-126,cloud=.62,cs=.8,sun=4.6,scol=(1,.86,.66),grad=[(0,'#ffd9a0'),(.12,'#f0bd98'),(.30,'#9aa6d8'),(1,'#3f66b8')],ccol='#ffeeda',cdark='#b0a0bc',seed=4.4)
    glow(w,(0,1,.15),'#ffe2a0',34,.34 if not night else .30); glow(w,(0,1,.15),'#ffd68a',7,.08)
    e=earth('#6f6a50','#a89c74','#6f7f40',.45,.8); h=lambda X,Y:(fbm(X*.4+5,Y*.4,3,6)-.5)*.5+(fbm(X*1.6,Y*1.6,7,5)-.5)*.12-np.clip((Y-2.6)/5,0,3)**1.3*3.4-np.clip((abs(X)-6.5)/4,0,3)**1.4*1.5; grid(-18,18,-9,14,460,360,h,e); z=seat(h); rk=rock('#7c7468','#b5ab98',1.1,.25); rocks(220,(-9,9,-5,3.4),h,rk,(.04,.4),5); grass(2300,(-9,9,-5,3),h,'#7a8a40',.15,5); flores(h,420,('#f2e6f0','#f0c83a','#e87a6a')); boulder((-4.4,1.2,z(-4.4,1.2)+.3),(1.0,.7,.75),rk,3,20,5,.5); boulder((4.7,1.4,z(4.7,1.4)+.3),(1.1,.7,.85),rk,7,20,5,.5); olivo(-7.0,2.4,z(-7,2.4),.9,4)
    # valle y montes muy abajo
    HAZE[0]=('#e2c4a4' if not night else '#33467e',330,.75,.70); hm=lambda X,Y:-52+fbm(X*.007+3,Y*.007,5,8,True)**1.5*62*np.clip((Y-60)/160,0,1); grid(-560,560,40,700,420,300,hm,earth('#6f7a4a','#a8a46c','#5f7a3a',.6,.03)); HAZE[0]=None
    # la ciudad santa que desciende: oro como vidrio, en gradas, sobre nubes de luz
    def luz(b,em,f_,ro=.25,me=0): m=simple(b,ro,me,em,f_); return m
    f_=1 if not night else .85; g1=luz('#c98a2a','#ffc65a',.42*f_,.2,.4); g2=luz('#d8a040','#ffd98a',.62*f_,.2,.3); g3=luz('#e8c070','#fff0c4',.95*f_); js=luz('#bfe0d0','#d8f4e4',.36*f_); pe=luz('#ffffff','#fffaf0',1.5*f_); r=np.random.RandomState(6); Y0=520; ZB=28; W=104
    for q in range(12):
        c=['#3f8a5a','#2f5fae','#7ac0b8','#2f9a5a','#b86a3a','#c0383a','#d8b83a','#5aa8a0','#d8a83a','#7ab050','#3a78c0','#7a4ab0'][q]; box((-W+(2*W)*(q+.5)/12,Y0-1,ZB-1.6),(2*W/12*.985,8,3.2),luz(c,c,.45),.2)
    box((0,Y0,ZB+5.4),(2*W,7,10.8),js,.2); box((0,Y0-.4,ZB+11.2),(2*W+2,8,1.1),g3,.1)
    for x in (-70,0,70): pr=[(-6,0),(-6,8.0)]+[(-6*math.cos(t),8.0+6*math.sin(t)) for t in np.linspace(0,math.pi,24)][1:-1]+[(6,8.0),(6,0)]; box((x,Y0-2.4,ZB+7.6),(17,5,16),g2,.3); mesh('perla',[(x+a,Y0-5.1,ZB+b) for a,b in pr],[tuple(range(len(pr)))],pe,False)
    for k in range(14):
        q=k/13; ww=94*(1-q**1.25)+7; hh=15+7.4*k; n=max(5,int(ww/3.1))
        for i in range(n):
            x=-ww+2*ww*(i+.5)/n+r.uniform(-1,1); w_=2*ww/n*r.uniform(.42,.86); h_=hh*r.uniform(.86,1.10); y=Y0+14+k*7; m_=(g1,g1,g2,js,g2)[r.randint(5)]; box((x,y,ZB+h_/2),(w_,6,h_),m_,.25)
            if r.rand()<.5: box((x,y,ZB+h_+1.2),(w_*.6,4.5,2.6),g2,.2)
            [box((x+a*w_*.24,y-3.06,ZB+h_*.55+3),(w_*.10,.1,h_*.5),g3,0) for a in (-1,1)]
    cm,t,n,l=nt('nube'); p=P(n); p.inputs['Base Color'].default_value=lin('#fff4e4' if not night else '#8fa2d0'); p.inputs['Roughness'].default_value=1; p.inputs['Specular IOR Level'].default_value=0; p.inputs['Emission Color'].default_value=lin('#ffdca0'); p.inputs['Emission Strength'].default_value=.32 if not night else .30
    V=[];F=[]
    for i in range(70):
        x=r.normal(0,74); y=Y0-24+r.uniform(-16,14); s_=r.uniform(9,24)*(1.15-.4*min(1,abs(x)/150)); o=boulder((x,y,ZB-19+r.uniform(-7,3)),(s_*1.5,s_*.8,s_*.52),cm,i,0,4,1.0); o.name='nubes'
    mark('luz',(0,Y0,ZB+60)); mark('base',(0,Y0,ZB-6))
    who('jpray',-1.05,.35,170,z(-1,.3),0,tunic='#d8cbae',aba='#4a5a78',belt='#4a2f1c',haircol='#d8d2c6',tone='#a8744c',hd=.95); A=dict(tunic='#fffaf0',aba='#fff6e0',belt='#ffe2a0',haircol='#a06a34',tone='#f0c49c',hd=.8); who('orator',1.05,.55,-166,z(1,.5),4,**A); light('POINT',(1.05,-.6,2.0),e=26,col=(1,.94,.78),size=.3); light('AREA',(0,12,9),(0,.4,1.2),1100,(1,.84,.52),6)
    light('AREA',(0,-7,3.6),(0,.3,1.1),190 if not night else 120,(1,.92,.8),3)
    cam((0,-8.4,1.65),(0,0,1.98),38,40,8)
def prodigo3(night=False):
    reset(); HAZE[0]=HZ(night,'#cfc6b0',a=280,s=.68)
    if night: w=dusk(-34); HAZE[0]=('#9a7480',280,.62,.6)
    else: w,*_=skyday(elev=28,rot=-120,cloud=.5,sun=5,scol=(1,.84,.6),seed=6.6)
    h=ladera(.45,12,6,5); z=seat(h); V=[];F=[]
    for i in range(60): y=-8+i*.6; cx=-.2-1.6*math.sin(y*.13); V+=[(cx-1.1,y,z(cx-1.1,y)+.045),(cx,y,z(cx,y)+.06),(cx+1.1,y,z(cx+1.1,y)+.045)]
    F=[(3*i+a,3*i+a+1,3*i+a+4,3*i+a+3) for i in range(59) for a in (0,1)]; mesh('senda',V,F,earth('#b89a6c','#d8be90','#8a7a4a',.0,1.4))
    # casa del padre
    A_=ashlar('#c8ae82',.95,.42,.016,.5); C_1=plaster('#d9c7a2'); house(6.0,5.2,7.2,5.4,3.6,A_,-1.7,-10,[(.6,2.4,.6,.8),(2.2,2.4,.6,.8)]); box((6.9,6.0,4.7),(4.4,3.6,2.2),C_1,.05,-10); box((3.2,2.35,1.5),(.14,.14,3.0),simple('#5a4128',.8),.01); box((7.2,1.65,1.5),(.14,.14,3.0),simple('#5a4128',.8),.01); o=grid(-2.4,2.4,-1.1,1.1,60,30,lambda X,Y:.10*np.sin(X*3.2)**2+.02*np.sin(Y*9),fabric('#a86a3a'),'tent'); o.data.transform(Matrix.Translation((5.2,2.75,2.95))@Matrix.Rotation(math.radians(-10),4,'Z')); jar(3.7,1.55,z(3.7,1.5),1.0); jar(4.25,1.35,z(4.2,1.3),.8,'#8a6a4a')
    hj=who('kneelpray',-.62,.05,82,z(-.6,0),2,tunic='#7a6a52',aba='#5f5240',belt='#3a2a1c',haircol='#2a1a10',tone='#a06c48',hd=.95); pd=who('abrazo',.22,.10,-86,z(.2,.1),0,tunic='#e6dcc4',aba='#7a2f3a',belt='#c9962e',haircol='#cfc8bc',tone='#a8744c',hd=.95); mark('padre',(.2,.1,1.8))
    ro=fabric('#c9a02e','#8a2a3a',6) if False else fabric('#b8862e'); e=who('orator' if False else 'jreach',1.75,.45,-84,z(1.7,.4),4,tunic='#d8ccb0',aba='#4a5a6a',belt='#4a3020',hd=.9); bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; q=e.matrix_world@Vector(c['wrist.R']); ATT[0]=e['ii']; V=[];F=[];nu,nv=50,60
    for i in range(nu):
        for j in range(nv): u=-1+2*i/(nu-1); v=-1+2*j/(nv-1); d=max(0,abs(v)-.22)/.78; V.append((.21*u*(1+.10*d)+.012*math.sin(v*9),(.075+.03*d)*math.sin(max(-1.57,min(1.57,v*4)))+.028*math.sin(u*13+v*3)*d,.045-.42*d-.035*math.sin(u*5+2)*d))
    F=[(i*nv+j,(i+1)*nv+j,(i+1)*nv+j+1,i*nv+j+1) for i in range(nu-1) for j in range(nv-1)]; o=mesh('ropa',V,F,ro); o.modifiers.new('s','SOLIDIFY').thickness=.012; o.data.transform(Matrix.Translation((q.x-.02,q.y,q.z+.02))@Matrix.Rotation(math.radians(8),4,'Z')); ATT[0]=None
    for n,x,y,rz,k,kw in (('womA',2.65,.95,-80,3,{}),('manA',3.0,-.15,-86,2,{}),('raise',-3.3,1.9,60,5,dict(lo=True)),('manC',5.4,1.05,-76,7,dict(tunic='#c9b48c',aba='#3f5a4a',haircol='#2a1a10')),('childA',2.15,-.45,-90,2,{})): who(n,x,y,rz,z(x,y),k,**kw)
    animal('buey',-5.4,3.4,z(-5.4,3.4),54,.9,'#a06a42'); rebano([(-4.2,1.5,70,1,0),(-6.2,2.0,50,1,0)],h); olivo(-6.9,5.6,z(-6.9,5.6),1.2,5); arbusto(8.0,1.6,z(8,1.6),.9,4)
    r=np.random.RandomState(6); hm=lambda X,Y:-16+fbm(X*.012+4,Y*.012,5,8)**1.4*52*np.clip((Y-60)/80,0,1); grid(-320,320,56,440,380,240,hm,earth('#8f8050','#b4a064','#6b7a3e',.42,.05))
    if night: torchpole(-1.45,.95,z(-1.4,.9),1.9,110); torchpole(2.65,1.75,z(2.6,1.7),1.9,110); light('AREA',(0,-7,3.6),(0,0,1),140,(1,.8,.58),3)
    else: light('AREA',(0,-7,3.6),(0,0,1),250,(1,.92,.78),4)
    cam((.5,-8.2,1.55),(.5,0,1.30),41,8.6,6.3)
def samaritano3(night=False):
    reset(); HAZE[0]=HZ(night,'#d0bfa0',a=240,s=.68)
    if night: w=dusk(-30); HAZE[0]=('#9a7480',240,.62,.6)
    else: w,*_=skyday(elev=36,rot=-118,cloud=.42,sun=5,scol=(1,.87,.64),seed=7.8)
    h=lambda X,Y:(fbm(X*.25+5,Y*.25,3,6)-.5)*.5+(fbm(X*1.5,Y*1.5,7,4)-.5)*.09+np.clip((abs(X+.2)-4.5)/5,0,1.4)**1.2*2.6*np.clip((Y+1)/4,0,1); grid(-46,46,-9,100,460,460,h,earth('#9c7e54','#c9aa78','#7c7a42',.06,.8)); z=seat(h); rk=rock('#8a7560','#c4ab88',1.1,.25); rocks(260,(-11,11,-5,14),h,rk,(.04,.45),5); [boulder((x,y,z(x,y)+.3),(s,s*.8,s*.8),rk,i,0,5,.5) for i,(x,y,s) in enumerate(((-4.6,2.0,1.1),(4.9,2.4,1.2),(-6.8,4.5,1.8),(7.2,5.5,1.9)))]
    V=[];F=[]
    for i in range(100): y=-8+i*.95; cx=.3+1.8*math.sin(y*.09+.4); V+=[(cx-1.4,y,z(cx-1.4,y)+.045),(cx,y,z(cx,y)+.06),(cx+1.4,y,z(cx+1.4,y)+.045)]
    F=[(3*i+a,3*i+a+1,3*i+a+4,3*i+a+3) for i in range(99) for a in (0,1)]; mesh('senda',V,F,earth('#bfa274','#dfc798','#8a7a4a',.0,1.4)); hm=lambda X,Y:-6+fbm(X*.012+9,Y*.012,5,8,True)**1.3*64*np.clip((Y-70)/60,0,1); grid(-320,320,60,440,400,240,hm,rock('#8a6e50','#c4a47c',.03,.14)); arbusto(-3.2,1.2,z(-3.2,1.2),.6,4,'#7a7a44','#b0a85a',6000); arbusto(5.6,.6,z(5.6,.6),.7,6,'#7a7a44','#b0a85a',6000)
    e=who('caido',-1.15,.05,78,z(-1.1,0),4,tunic='#b8a27c',aba='#8a7a60',belt='#4a3020',haircol='#2a1a10',tone='#b07c58',hd=.95); mark('herido',(-1.1,0,.8)); bl=fabric('#efe6d2'); bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; hp=Vector(c['head']); ATT[0]=e['ii']; o=lathe([(.094,.085),(.102,.105),(.098,.130)],(0,0,0),bl,36); o.data.transform(e.matrix_world@Matrix.Translation((hp.x,hp.y+.012,hp.z-.02))@Matrix.Diagonal((1,1.16,1,1))); ATT[0]=None
    s=who('jwash',.02,.0,-82,z(0,0),0,tunic='#b8623c',belt='#d2a138',haircol='#241409',tone='#8f5c3a',hd=.95); mark('sama',(0,0,1.3)); jar(.45,-.55,z(.4,-.5),.42,'#8a5a3a'); jar(.68,-.40,z(.6,-.4),.34,'#a5633a'); o=box((.15,-.72,z(.1,-.7)+.04),(.40,.26,.05),bl,.02)
    animal('asno',1.95,.75,z(1.9,.7),-104,.84,'#8a8078',.15,'#2a2420'); cl=fabric('#8a3a30'); M=Matrix.Translation((1.95,.75,z(1.9,.7)))@Matrix.Rotation(math.radians(-104),4,'Z')@Matrix.Scale(.84,4); o=box((0,0,1.44),(.52,.62,.06),cl,.03); o.data.transform(M); [ (lambda b:b.data.transform(M))(boulder((s_*.36,.0,1.15),(.13,.26,.24),fabric('#a07a4a'),4+s_,0,5,.3)) for s_ in (-1,1)]
    who('walk',3.6,9.5,178,z(3.6,9.5),1,tunic='#f0eadb',aba='#28406e',lo=True); who('walk',2.0,17,180,z(2,17),3,tunic='#e6dcc4',aba='#5a3a5a',lo=True); r=np.random.RandomState(3); [box((x,y,z(x,y)+.08),(.16,.12,.02),plaster('#a5633a'),.004,r.uniform(0,90)) for x,y in ((-2.0,-.55),(-2.3,-.2),(-.75,-.8))]
    if night: torchpole(-1.85,1.05,z(-1.8,1),1.7,100); torchpole(1.05,1.35,z(1,1.3),1.8,100); light('AREA',(0,-7,3.4),(0,0,.8),140,(1,.8,.58),3)
    else: light('AREA',(-1,-7,3.4),(0,0,.8),250,(1,.92,.8),4)
    cam((.25,-7.4,1.45),(.25,0,1.12),41,7.8,6.3)
