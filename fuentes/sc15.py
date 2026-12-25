from sc14 import *
def cuarto(night,pl='#bfa078',fl='#9a7d58',vent=(),Y=4.4,X=6.8,H=4.3,puerta=None,vista=True,rug=.36,mad=True):
    """habitación hebrea: muros, ventanas (x0,x1,z0,z1), piso y vigas"""
    p_=plaster(pl); st=ashlar('#c4a77e',.8,.38,.014,.5); f_=ashlar(fl,.75,.75,.014,.5,axis='xy',var=.1); P(f_.node_tree.nodes).inputs['Roughness'].default_value=rug; grid(-9,9,-9,7,2,2,lambda X_,Y_:X_*0,f_); xs=-X-2
    for (a,b,c,d) in sorted(vent):
        box(((xs+a)/2,Y,H/2),(a-xs,.5,H),p_,.02); box(((a+b)/2,Y,c/2),(b-a,.5,c),p_,.02) if c>.05 else None; box(((a+b)/2,Y,(d+H)/2),(b-a,.5,H-d),p_,.02)
        [box(((a+b)/2+s*((b-a)/2+.07),Y-.28,(c+d)/2),(.14,.12,d-c),st,.01) for s in (-1,1)]; box(((a+b)/2,Y-.28,d+.07),(b-a+.4,.12,.18),st,.01); (box(((a+b)/2,Y-.1,c+.03),(b-a+.2,.7,.08),st,.02) if c>.05 else None); xs=b
    box(((xs+X+2)/2,Y,H/2),(X+2-xs,.5,H),p_,.02); [box((s*X,0,H/2),(.4,14,H),p_,.02) for s in (-1,1)]
    if mad: wd=ashlar('#54371f',.32,9,.02,.4,var=.12); [box((x,0,H-.28),(.24,12,.26),wd,.02) for x in np.arange(-X+.8,X,1.5)]; box((0,0,H-.08),(2*X+1,13,.12),ashlar('#6a4a2e',.24,9,.012,.4,axis='xy'),0)
    if vista: jeru(night,30,115,-60,60,-6,110,5,muro=False,templo=False)
    return p_,st
def turbante(e,col='#e8dcc0',g='#c9962e'):
    bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; bo=next(o for o in c.objects if '_body' in o.name); V=np.array([v.co for v in bo.data.vertices]); hp=np.array(c['head']); q=V[np.linalg.norm(V-hp-[0,0,.09],axis=1)<.17]; t=q[:,2].max(); cx,cy=(q[:,0].min()+q[:,0].max())/2,(q[:,1].min()+q[:,1].max())/2; m=fabric(col); ATT[0]=e['ii']
    for i in range(5):
        z=t-.080+.019*i; r=.106-.010*i*(i>1); o=lathe([(r-.03,-.022),(r+.012,-.012),(r+.022,.004),(r+.008,.022),(r-.03,.026)],(0,0,0),m,40); o.data.transform(e.matrix_world@Matrix.Translation((cx,cy,z))@Matrix.Rotation(.20*(-1)**i,4,'X')@Matrix.Rotation(.16*(-1)**(i//2),4,'Y')@Matrix.Diagonal((1,1.14,1,1)))
    o=boulder((0,0,0),(.098,.108,.060),m,3,0,4,.1); o.data.transform(e.matrix_world@Matrix.Translation((cx,cy,t+.005))); o=boulder((0,0,0),(.018,.012,.024),simple(g,.2,.9),1,0,3,.05); o.data.transform(e.matrix_world@Matrix.Translation((cx,cy-.135,t-.02))); ATT[0]=None
def cofre(e,col='#d2a138',s=1,tapa=True,dz=0):
    """cofre pequeño en las manos"""
    bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; w=(Vector(c['wrist.L'])+Vector(c['wrist.R']))/2+Vector((0,-.13,-.02+dz)); g=simple(col,.28,.9); ATT[0]=e['ii']; M=e.matrix_world@Matrix.Translation(w)@Matrix.Scale(s,4)
    o=box((0,0,0),(.24,.16,.13),g,.012); o.data.transform(M); o=box((0,-.082,0),(.05,.012,.05),simple('#7a2438',.3),.004); o.data.transform(M)
    if tapa: o=lathe([(.001,-.12),(.08,-.12),(.08,.12),(.001,.12)],(0,0,0),g,24); o.data.transform(M@Matrix.Translation((0,0,.065))@Matrix.Rotation(1.5708,4,'Y')@Matrix.Diagonal((.6,1,1,1)))
    ATT[0]=None
def guirnalda(x0,x1,y,z,n=12,e=6,seed=1):
    wd=simple('#6a7a3a',.7); r=np.random.RandomState(seed); V=[];F=[]
    for i in range(420): t=r.rand(); p=np.array([x0+(x1-x0)*t,y+r.normal(0,.03),z-.55*math.sin(math.pi*t)+r.normal(0,.05)]); d=r.normal(0,1,3); d/=np.linalg.norm(d); u=np.cross(d,[.2,.1,1]); u=u/np.linalg.norm(u)*.02; i0=len(V); V+=[p-d*.05,p-u,p+d*.06,p+u]; F.append((i0,i0+1,i0+2,i0+3))
    mesh('fr',V,F,wd,False); fl=[simple(c,.5) for c in ('#e8d0d8','#d8505a','#f0d060')]
    for i in range(26): t=r.rand(); o=boulder((x0+(x1-x0)*t,y-.04,z-.55*math.sin(math.pi*t)+r.normal(0,.04)),(.035,.03,.035),fl[i%3],i,0,2,.5); o.name='flor'
def magos3(night=False):
    reset(); HAZE[0]=HZ(True,n='#22365e',a=240,s=.5)
    if night: w=skynight(moon=(34,-128),mst=.8,low='#2a4877',high='#070e22',stars=1.6,milky=.5)
    else: w=dusk(-24); HAZE[0]=('#8a6a80',240,.6,.55)
    sd=(-.30,1,.155); glow(w,sd,'#bcd2ff',800,.5); mark('estrella',(-300,1000,155)); h=lambda X,Y:(fbm(X*.4,Y*.4,3,6)-.5)*.10+(fbm(X*2,Y*2,7,4)-.5)*.03; grid(-34,34,-9,60,360,320,h,earth('#8f7450','#b8996c','#6d6440',.06,.9)); z=seat(h); pl=plaster('#c4a577'); st=ashlar('#b89a6c',.8,.38,.018,.45,var=.16); wd=ashlar('#5a3d24',.22,9,.012,.4,var=.16)
    # casa abierta: muro del fondo, muro lateral y techo de vigas
    box((3.9,3.4,1.6),(6.6,.4,3.2),pl,.03); box((7.0,.4,1.6),(.4,6.4,3.2),pl,.03); box((.62,3.35,1.6),(.32,.5,3.2),st,.03); box((.62,-.9,1.6),(.26,.26,3.2),wd,.02) if False else None; [box((x,.9,3.22),(.18,5.6,.2),wd,.02) for x in np.arange(.8,7,.85)]; box((3.9,.9,3.40),(6.8,5.8,.16),pl,.02); box((3.7,-1.05,3.18),(6.8,.24,.26),wd,.02); box((3.9,.9,.03),(6.6,5.0,.06),ashlar('#a58c64',.7,.5,.016,.45,axis='xy',var=.12),.01)
    lampobj((5.5,3.1,1.75),2.4,True,90); box((5.5,3.12,1.70),(.5,.3,.07),wd,.01); lampobj((1.5,3.1,1.75),2.2,True,60); box((1.5,3.12,1.70),(.5,.3,.07),wd,.01); jar(6.2,2.6,.06,1.0); jar(5.7,2.85,.06,.75,'#8a6a4a'); box((3.15,1.35,.26),(1.0,.62,.42),wd,.03)
    who('womsit',3.15,1.12,-34,.09,0,tunic='#c9a7a0',aba='#3f5f94',belt='#e2d3b0',haircol='#241409',tone='#b98660',hd=.95) if False else who('sitspeak' if False else 'womsit',3.15,1.12,-34,.09,0,tunic='#4f6f9e',belt='#e2d3b0',haircol='#241409',tone='#b98660',hd=.95)
    who('childA',2.42,.72,-58,.06,0,.70,tunic='#f2ead6',haircol='#4a2e1a',tone='#c08e68',hd=.9); light('POINT',(2.2,.1,1.5),e=26,col=(1,.84,.56),size=.2); mark('nino',(2.42,.7,.75)); who('manC',4.25,1.75,-40,.06,0,tunic='#b39a6e',aba='#5f4a36',belt='#3f2c1c',haircol='#2a1a10',tone='#a06f4a',hd=.95)
    for n,x,y,rz,k,t,a,col,g in (('kneelpray',1.15,.10,74,1,'#e8dcc0','#7a2450','#f0e4c8','#d2a138'),('bowup',-.05,-.30,72,2,'#d8c49a','#2f5a6a','#d9a93a','#7ab0c8'),('jreach',-1.05,.45,70,4,'#efe2c4','#8a5a1e','#8a2f3a','#e8e0d0')):
        e=who(n,x,y,rz,z(x,y) if x<.6 else .06,k,tunic=t,aba=a,belt='#c9962e',haircol=['#2a1a10','#8a8074','#120c08'][k%3],tone=['#a8744c','#b88a62','#5a3622'][k%3],hd=.95); turbante(e,col); cofre(e,('#d2a138','#b8bdc2','#c98a3a')[k%3],1.1)
    o=box((1.95,-.35,.14),(.42,.28,.22),simple('#d2a138',.28,.9),.02); fruta((1.95,-.35,.27),40,('#f0c850','#e0b030'),.022,3,(.30,.18,.03))
    for x,y,rz,p_,c in ((-2.9,1.9,64,.2,'#b58d5c'),(-4.4,2.7,58,-.2,'#a87c4c'),(-5.9,1.6,70,.3,'#c49a68')):
        M=fiera('camello',x,y,z(x,y),rz,1.05,p_,c); o=boulder((0,0,0),(.36,.55,.10),fabric(('#7a2450','#2f5a6a','#8a5a1e')[int(-x)%3],'#d2a138',4) if False else fabric(('#7a2450','#2f5a6a','#8a5a1e')[int(-x)%3]),3,0,4,.2); o.data.transform(M@Matrix.Translation((0,-.42,1.70)))
    who('manA',-3.55,.35,80,z(-3.5,.3),6,tunic='#c9b083',aba='#4a3a2a'); hm=lambda X,Y:-4+fbm(X*.012+4,Y*.012,5,8)**1.4*38*np.clip((Y-60)/70,0,1); grid(-320,320,50,440,340,200,hm,earth('#7d6b48','#a08c60','#5a6438',.3,.05)); r=np.random.RandomState(5); cs=[plaster('#c9b08a'),plaster('#b59a70')]
    for i in range(34): x,y=r.uniform(-46,2),r.uniform(44,78); s=r.uniform(3.4,5.6); box((x,y,s*.38),(s,s,s*.86),cs[i%2],0,r.uniform(-10,10)); (box((x,y-s*.52,s*.60),(.6,.12,.8),simple('#000000',1,0,'#ffb45a',6),0) if i%2 else None)
    light('AREA',(.8,-7,3.8),(1.2,0,1),130 if night else 190,(1,.80,.58),3); light('AREA',(-7,-4,5),(-2,1,1),150 if night else 120,(.70,.83,1),2.6)
    cam((.55,-8.6,1.65),(.55,0,1.50),39,9.2,6.3)
def anunciacion3(night=False):
    reset(); HAZE[0]=None
    if night: skynight(moon=(24,16),mst=.6,low='#2a4877',high='#070e22',stars=1.3)
    else: skyday(elev=30,rot=-42,st=.14,cloud=.4,sun=6,scol=(1,.88,.66),seed=3.8)
    pl,st=cuarto(night,'#cdb288','#a58a62',[(-3.1,-1.5,1.35,2.9)],X=5.6,H=3.7); wd=ashlar('#5a3d24',.22,9,.012,.4,var=.16)
    e=who('womA',1.55,.35,-46,0,0,tunic='#d8b8b0',veil='#4a6f9e',belt='#e2d3b0',haircol='#241409',tone='#b98660',hd=.95) if False else who('womkneel',1.45,.20,-62,0,0,tunic='#d8b8b0',veil='#4a6f9e',belt='#e2d3b0',haircol='#241409',tone='#b98660',hd=.95); mark('maria',(1.45,.2,1.1)); box((1.5,.2,.012),(1.6,1.2,.02),fabric('#7a3a44'),.005)
    A=dict(tunic='#fffaf0',aba='#fff3d8',belt='#ffdf9a',haircol='#a87038',tone='#f0c49c',hd=.85); who('jose',-1.05,.55,56,.05,0,**{k:v for k,v in A.items() if k!='aba'}); mark('angel',(-1.05,.55,1.45)); light('POINT',(-.75,-.45,2.0),e=95,col=(1,.93,.74),size=.35); light('POINT',(-1.25,1.7,1.7),e=230,col=(1,.93,.74),size=.4)
    # telar, rueca, cántaros
    [lathe([(.045,0),(.045,2.2)],(x,3.35,0),wd,12) for x in (2.7,4.1)]; o=lathe([(.045,-.85),(.045,.85)],(0,0,0),wd,12); o.data.transform(Matrix.Translation((3.4,3.35,2.1))@Matrix.Rotation(1.5708,4,'Y')); grid(2.85,3.95,0,1,60,40,lambda X,Y:X*0,fabric('#a83a3a','#e8d8b0',6) if False else fabric('#a8483a'),'tela').data.transform(Matrix.Translation((0,3.33,.95))@Matrix.Rotation(1.5708,4,'X')); [lathe([(.004,0),(.004,.9)],(2.9+.1*i,3.33,.12),simple('#e8dcc0',.8),5) for i in range(11)]
    jar(4.6,2.3,0,1.0); jar(-4.3,2.6,0,1.05,'#8a6a4a'); jar(-3.75,2.95,0,.75); box((2.65,1.25,.28),(.62,.62,.5),wd,.03); [boulder((2.6+.1*i,1.2+.05*i,.60),(.09,.09,.09),fabric(('#c9b48c','#a8483a','#4a6f9e')[i]),i,0,4,.1) for i in range(3)]; box((-4.4,.9,.28),(1.5,.8,.5),wd,.03); box((-4.4,.9,.58),(1.45,.76,.12),fabric('#c9b48c'),.05); lampobj((4.3,4.02,1.75),2.2,True,60 if night else 24); box((4.3,4.05,1.70),(.5,.3,.07),wd,.01)
    light('AREA',(0,-6.4,3.2),(.2,.3,.9),150 if night else 420,(1,.88,.70),3.4)
    cam((.1,-7.2,1.45),(.1,0,1.28),41,7.6,6.3)
def cana3(night=False):
    reset(); HAZE[0]=HZ(night,'#cfd0c6',a=220,s=.62)
    if night: w=dusk(-34); HAZE[0]=('#9a7484',220,.6,.6)
    else: w,*_=skyday(elev=36,rot=-124,cloud=.4,sun=5,scol=(1,.89,.68),seed=6.3)
    fl=ashlar('#bba27a',.9,.7,.016,.45,axis='xy',var=.14); grid(-20,20,-9,40,300,260,lambda X,Y:(fbm(X*1.1,Y*1.1,5,5)-.5)*.03,fl); A_=ashlar('#cbb288',.95,.42,.016,.5); C_1=plaster('#dac8a4'); house(-6.6,5.6,5.4,4.6,3.7,C_1,1.4,8,[(-.6,2.5,.6,.8)]); house(6.9,5.8,5.6,4.6,3.5,A_,-1.5,-8,[(.7,2.4,.6,.8)]); box((0,7.4,1.1),(9,.4,2.2),A_,.04); wd=ashlar('#5a3d24',.22,9,.012,.4,var=.16)
    [lathe([(.07,0),(.06,3.1)],(x,y,0),wd,12) for x in (-3.6,0,3.6) for y in (2.0,5.4)]; [box((x,3.7,3.1),(.10,4.4,.10),wd,.01) for x in np.arange(-3.9,4,.65)]; [box((0,y,3.0),(8.2,.12,.12),wd,.01) for y in (2.0,5.4)]; [guirnalda(a,b,1.92,3.0,seed=i) for i,(a,b) in enumerate(((-3.6,0),(0,3.6)))]
    for x in (-2.9,-1.0,1.0,2.9): lampobj((x,1.95,2.62),1.8,True,30 if night else 6)
    # seis tinajas de piedra
    sm=rock('#a89a84','#d8ccb6',2.2,.10); 
    for i,(x,y) in enumerate(((-2.95,.55),(-2.25,.95),(-1.55,.55),(-3.55,1.05),(-2.85,1.45),(-1.35,1.35))):
        lathe([(.001,0),(.17,0),(.20,.05),(.30,.30),(.34,.52),(.31,.72),(.24,.84),(.25,.90),(.29,.92),(.29,.95),(.23,.95),(.21,.88),(.21,.80)],(x,y,0),sm,44); mesh('agua',[(x+.215*math.cos(a),y+.215*math.sin(a),.87) for a in np.linspace(0,6.283,25)[:-1]],[tuple(range(24))],water('#5a1420' if i<3 else '#5a8a92',.04,6,.3,.01))
    mark('tinaja',(-2.2,.6,1.0))
    e=who('pull',-1.95,-.25,150,0,3,tunic='#c9a878'); bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; q=e.matrix_world@((Vector(c['wrist.L'])+Vector(c['wrist.R']))/2+Vector((0,-.18,-.12))); ATT[0]=e['ii']; o=jar(0,0,0,.62,'#a5633a'); 
    o.data.transform(Matrix.Translation(q)); ATT[0]=None
    e=who('jspeak',-.35,.0,78,0,0,**JES) if False else who('jspeak',-.62,-.05,66,0,0,**JES); mark('jesus',(-.6,0,1.5)); who('womA',.65,.35,48,0,0,tunic='#c9a7a0',veil='#3f5f94',belt='#e2d3b0',haircol='#5a4a3a',tone='#b98660',hd=.95); e=who('pull',-3.65,-.05,96,0,6,tunic='#b89a68')
    # mesa de los novios
    tw=ashlar('#6a4426',2.4,.2,.01,.5,axis='xy'); box((1.6,3.35,.74),(4.6,.9,.07),tw,.02); box((1.6,3.35,.76),(4.65,.94,.05),fabric('#f0e8d4'),.02); [box((1.6+a*2.1,3.35+b*.35,.36),(.09,.09,.72),tw,.01) for a in(-1,0,1) for b in(-1,1)]
    for i in range(8): x=-.4+.56*i; lathe([(.001,.0),(.05,0),(.055,.012),(.02,.03),(.02,.06),(.06,.09),(.065,.15),(.058,.15),(.05,.09),(.001,.08)],(x,3.2+.2*(i%2),.79),simple('#c9962e',.3,.85),22); boulder((x+.28,3.4-.1*(i%2),.83),(.13,.11,.045),plaster('#c08a4c'),i,0,4,.4)
    n1=who('womA',1.15,4.05,-2,.12,1,tunic='#f6efe0',veil='#f2dfe0',belt='#d2a138',haircol='#241409',hd=.9); n2=who('manA',2.05,4.05,-4,.12,2,tunic='#efe2c4',aba='#7a2450',belt='#d2a138',haircol='#1d130c',hd=.9); crown(n2,'#d2a138',.9)
    for n,x,y,rz,k in (('manC',3.05,4.0,-14,7),('womA',.15,4.1,10,3),('raise',-.75,4.3,14,5),('womA',3.85,4.4,-20,5),('dance',2.15,1.15,-24,2),('dance',3.35,.65,-34,4),('raise',4.35,1.35,-44,6),('manC',4.75,.15,-58,1),('childA',2.75,-.25,-60,2),('dance',4.05,-.75,-70,0),('womA',-4.6,1.4,56,4),('manB',5.5,1.8,-50,3)): who(n,x,y,rz,0,k)
    if night: torchpole(-4.45,.3,0,1.9,120); torchpole(1.35,1.75,0,1.9,100); light('AREA',(0,-7,3.8),(0,0,1.1),190,(1,.79,.55),3)
    else: light('AREA',(-1,-7,3.8),(0,0,1.1),270,(1,.94,.82),4)
    cam((0,-8.6,1.9),(0,0,1.55),39,9.6,6.3)
def bienav3(night=False):
    reset(); w=galilea(night,-122,26,4.1); h=lambda X,Y:(fbm(X*.2+5,Y*.2,14,6)-.5)*.6+(fbm(X*1.5,Y*1.5,7,4)-.5)*.09+1.25*np.exp(-((X/3.4)**2+((Y-3.6)/2.0)**2))-np.clip((Y-6)/30,0,1)**1.2*20; grid(-46,46,-9,62,460,420,h,earth('#6f6a3c','#a09650','#5f7a30',.65,.8)); z=seat(h); grass(5200,(-12,12,-6,10),h,'#6f8a38',.16,16,col2='#b5b45c'); flores(h,1500,('#c8372e','#f0e4ee','#e8c03a','#a86ac0')); rk=rock('#84786a','#b9ab96',1.1,.15); rocks(70,(-10,10,-5,8),h,rk,(.04,.26),6)
    boulder((0,3.55,z(0,3.5)+.16),(.72,.52,.34),rk,3,20,5,.4); who('sitspeak',0,3.25,-3,z(0,3.4)+.14,0,**JES); mark('jesus',(0,3.2,z(0,3.4)+1.2)); light('AREA',(-1.6,.4,6.4),(0,3.2,1.8),330 if not night else 260,(1,.94,.78),1.0)
    L=[('sitblind',-1.75,2.35,40,6),('kneelpray',-2.45,2.95,50,8),('manC',-3.05,3.65,48,7),('womkneel',1.7,2.35,-40,1),('sitblind',2.45,2.85,-46,3),('womA',3.0,3.6,-46,3),('bowup',-3.4,2.3,56,2),('publican',3.75,2.55,-54,9),('womkneelb',-.95,.10,172,2),('kneelpray',.35,-.25,-178,4),('womkneelb',1.35,.25,-166,3),('kneelpray',-2.15,.35,160,8),('childsit',-.25,1.15,170,2),('manB',-3.35,.55,146,5),('raise',2.55,.35,-154,6),('womA',3.65,.85,-146,4),('womkneelb',2.05,-.75,-168,1),('kneelpray',-1.45,-.85,170,5),('manC',-4.45,1.15,120,1),('orator',4.75,1.55,-110,2),('childA',.95,1.35,-160,3),('womA',-4.9,2.6,70,2),('manA',5.2,3.1,-66,3)]
    for i,(n,x,y,rz,k) in enumerate(L): who('manA' if n=='orator' else n,x,y,rz,z(x,y),k)
    for i in range(16): x,y=(-1)**i*(3.8+.55*(i//2)),5.2+.35*(i%5); who(('manA','womA','raise','manC')[i%4],x,y,-50 if x>0 else 50,z(x,y),i,lo=True)
    olivo(-6.9,3.6,z(-6.9,3.6),1.15,4); olivo(7.2,3.9,z(7.2,3.9),1.2,8)
    if night: torchpole(-1.35,3.55,z(-1.3,3.5),1.9,120); torchpole(1.55,3.7,z(1.5,3.7),1.9,120); light('AREA',(0,-7,4),(0,1,1),150,(.78,.86,1),3)
    else: light('AREA',(-1,-7,4),(0,1,1),230,(1,.95,.84),4)
    cam((0,-8.4,2.25),(0,0,1.85),40,11,6.3)
def sembrador3(night=False):
    reset(); HAZE[0]=HZ(night,'#d2cbb0',a=280,s=.66)
    if night: w=dusk(-26); HAZE[0]=('#a07880',280,.62,.6)
    else: w,*_=skyday(elev=20,rot=-118,cloud=.5,sun=5,scol=(1,.82,.56),seed=5.9)
    su=lambda X,Y:.07*np.sin(Y*7.2+.25*np.sin(X*.8))*np.clip((X+2.9)/.6,0,1)*np.clip((9-Y)/4,0,1); h=lambda X,Y:(fbm(X*.2+5,Y*.2,3,6)-.5)*.45+(fbm(X*1.7,Y*1.7,7,4)-.5)*.07+su(X,Y); grid(-46,46,-9,70,620,560,h,earth('#6a4c30','#94704a','#6f6a38',.10,.8)); z=seat(h)
    # camino
    V=[];F=[]
    for i in range(90): y=-8+i*.8; cx=-4.1-.05*y+.5*math.sin(y*.2); V+=[(cx-.95,y,z(cx-.95,y)+.05),(cx,y,z(cx,y)+.07),(cx+.95,y,z(cx+.95,y)+.05)]
    F=[(3*i+a,3*i+a+1,3*i+a+4,3*i+a+3) for i in range(89) for a in (0,1)]; mesh('senda',V,F,earth('#c0a272','#dcc496','#8a7a4a',.0,1.4)); rocks(190,(-2.7,-.9,1.2,6.5),h,rock('#8a7e6e','#bfb29c',1.1,.2),(.06,.32),5)
    # espinos y trigo
    [arbusto(x,y,z(x,y),s,k,'#7a7a48','#a89f60',4200) for x,y,s,k in ((1.7,3.6,.55,3),(2.5,4.4,.6,5),(1.1,4.7,.5,7),(2.0,5.6,.62,9))]; r=np.random.RandomState(6)
    def trigo(n,x0,x1,y0,y1,hh0=.75):
        V=[];F=[]
        for i in range(n): x,y=r.uniform(x0,x1),r.uniform(y0,y1); zz=z(x,y); hh=r.uniform(.85,1.15)*hh0; a,b=r.normal(0,.07,2); i0=len(V); V+=[(x-.008,y,zz),(x+.008,y,zz),(x+a,y+b,zz+hh),(x+a-.024,y+b,zz+hh-.02),(x+a+.024,y+b,zz+hh-.02),(x+a*1.4,y+b*1.4,zz+hh+.17)]; F+=[(i0,i0+1,i0+2),(i0+3,i0+4,i0+5)]
        mesh('g',V,F,simple('#d8b050',.7),False)
    trigo(5200,3.5,12,.9,12); trigo(3200,-2,14,12,24,.9)
    e=who('siembra',-.55,.0,58,z(-.5,0),0,tunic='#c9b48c',belt='#5a3a24',haircol='#2a1a10',tone='#a06c48',hd=.95); bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; w_=e.matrix_world@(Vector(c['wrist.R'])+Vector((-.05,-.08,0))); mark('mano',tuple(w_)); hp=Vector(c['wrist.L']); ATT[0]=e['ii']; bg=boulder((0,0,0),(.17,.12,.20),fabric('#a88a5a'),4,0,5,.4); bg.data.transform(e.matrix_world@Matrix.Translation((.14,-.17,.98))); o=grid(-.02,.02,-.62,.62,3,40,lambda X,Y:X*0,fabric('#8a6a44'),'correa'); o.data.transform(e.matrix_world@Matrix.Translation((.0,-.165,1.2))@Matrix.Rotation(.55,4,'Y')@Matrix.Rotation(1.5708,4,'X')); ATT[0]=None
    # aves en el camino
    for i,(x,y) in enumerate(((-3.9,.5),(-3.45,.95),(-4.4,1.3),(-3.8,1.9),(-4.7,.3))): paloma((x,y,z(x,y)+.22),.26,r.uniform(-90,90),.0) if False else None
    for i,(x,y) in enumerate(((-3.75,.25),(-3.35,.95),(-4.3,1.2),(-3.9,2.1),(-4.85,.35),(-4.5,2.8))): paloma((x,y,z(x,y)+.16+(.55 if i in(1,4) else 0)),.30,r.uniform(-120,120),.35)
    olivo(-7.4,4.2,z(-7.4,4.2),1.2,5); hm=lambda X,Y:-14+fbm(X*.012+4,Y*.012,5,8)**1.4*50*np.clip((Y-60)/80,0,1); grid(-320,320,56,440,380,240,hm,earth('#8f8050','#b4a064','#6b7a3e',.45,.05)); cs=[plaster('#d6c096'),plaster('#c4aa7e')]; [box((x,y,float(hm(np.array(x),np.array(y)))+s*.4),(s,s,s*.85),cs[i%2],0,r.uniform(-9,9)) for i in range(22) for x,y,s in [(r.uniform(-24,-2),r.uniform(92,112),r.uniform(3.4,5.2))]]
    if night: light('AREA',(0,-7,3.6),(0,0,1),190,(1,.80,.62),3)
    else: light('AREA',(-1,-7,3.6),(0,0,1),250,(1,.92,.78),4)
    cam((.1,-8.4,1.75),(.1,0,1.36),40,8.8,6.3)
def sicomoro3(night=False):
    reset(); HAZE[0]=HZ(night,'#cdd0c4',a=220,s=.64)
    if night: w=dusk(-40); HAZE[0]=('#9a7484',220,.6,.6)
    else: w,*_=skyday(elev=38,rot=-126,cloud=.42,sun=5,scol=(1,.89,.68),seed=7.1)
    h=lambda X,Y:(fbm(X*.3+5,Y*.3,3,6)-.5)*.14+(fbm(X*1.5,Y*1.5,7,4)-.5)*.05; grid(-34,34,-9,60,400,360,h,earth('#a68a5e','#ccb282','#7c7a42',.08,.8)); z=seat(h); A_=ashlar('#cbb288',.95,.42,.016,.5); C_1=plaster('#dac8a4'); house(-7.4,5.4,5.4,5,3.8,C_1,1.4,10,[(-.7,2.6,.6,.8)]); house(7.8,5.8,5.6,5,4.2,A_,-1.4,-10,[(.7,2.8,.6,.8)]); house(-4.6,14,5,5,4.6,A_,.6,4,[(-1,3.2,.6,.8)]); house(5.2,15,5.4,5,4.0,C_1,-.8,-4,[(1,2.8,.6,.8)]); [palm3(x,y,s,z(x,y)-.1) for x,y,s in ((-10,11,5.4),(10.5,12,6),(1.2,22,6.4),(-1.8,26,7))]
    # sicómoro con rama a la izquierda
    bk=rock('#7a6650','#a8947a',3,.4); tx,ty=1.75,1.55; tree((tx,ty,z(tx,ty)-.1),5.8,5.6,12,leaf='#55752f',leaf2='#92ab55',bark='#8a7660',leaves=90000,ls=.066,tw=.36,gnarl=.6,lw=.42)
    def palo(a,b,r0,r1): a,b=Vector(a),Vector(b); d=b-a; o=lathe([(r0,0),((r0+r1)/2*1.06,d.length*.5),(r1,d.length)],(0,0,0),bk,18); o.data.transform(Matrix.Translation(a)@d.to_track_quat('Z','Y').to_matrix().to_4x4())
    zz=z(tx,ty); palo((tx,ty-.1,zz-.1),(tx-.1,ty-.2,zz+1.9),.42,.30); palo((tx-.05,ty-.2,zz+1.55),(tx-1.25,ty-1.35,zz+1.98),.24,.17); palo((tx-1.25,ty-1.35,zz+1.98),(tx-2.7,ty-1.85,zz+2.42),.17,.03); palo((tx,ty-.2,zz+1.7),(tx+1.3,ty,zz+2.7),.24,.12)
    e=who('sitspeak',tx-1.30,ty-1.62,-28,zz+1.60,2,.86,tunic='#e8dcc0',aba='#2f6a5a',belt='#d2a138',haircol='#2a1a10',tone='#a8744c',hd=.95); turbante(e,'#d9b25a'); mark('zaqueo',(tx-1.3,ty-1.6,zz+2.7))
    who('abram',-1.15,.15,58,z(-1.1,.1),0,**{**JES,'hd':.95}) if False else who('jspeak',-1.05,.15,62,z(-1,.1),0,**JES); mark('jesus',(-1.05,.1,1.6))
    for n,x,y,rz,k in (('manB',-2.05,.65,64,5),('manC',-2.75,.05,66,7),('womA',-3.35,.85,62,3),('publican',-3.95,.15,64,9),('raise',-2.45,1.65,56,4),('manA',-4.6,1.25,66,2),('womA',3.05,.35,-62,1),('manC',3.75,.95,-60,1),('raise',4.45,.25,-66,6),('manB',5.15,1.05,-64,3),('childA',2.45,-.35,-40,2),('childB',-1.75,-.65,60,2),('womkneel',.75,-.45,-50,3)): who(n,x,y,rz,z(x,y),k)
    if night: torchpole(-1.55,1.35,z(-1.5,1.3),2.1,120); torchpole(4.0,1.75,z(4,1.7),2.1,110); light('AREA',(0,-7,3.8),(0,.4,1.4),190,(1,.80,.56),3)
    else: light('AREA',(-1.5,-7,3.8),(0,.4,1.5),330,(1,.94,.82),4)
    cam((0,-8.8,1.75),(.05,0,1.72),39,9.6,6.3)
def mercaderes3(night=False):
    reset(); HAZE[0]=HZ(night,'#cfd3d6',a=240,s=.6)
    if night: w=dusk(-44); HAZE[0]=('#9a7484',240,.58,.6)
    else: w,*_=skyday(elev=36,rot=-126,cloud=.42,sun=5.4,scol=(1,.88,.66),seed=4.6)
    ms=ashlar('#dccba6',9,9,0,.8,plain=True,var=.02); mr=plaster('#a8674a'); fl=ashlar('#cdb890',1.2,1.0,.012,.5,axis='xy',var=.12); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.42; grid(-24,24,-9,46,2,2,lambda X,Y:X*0,fl); portico(-13,13,8.2,5.4,11,ms,mr,r=.42,roofw=4); wl=ashlar('#cbb58c',1.5,.65,.012,.55,var=.1); box((0,12.4,3.2),(30,.5,6.4),wl,.02)
    # santuario al fondo a la derecha
    m=ashlar('#e8dec8',9,9,0,.85,plain=True); g=simple('#d2a138',.3,.9); box((6,62,12),(26,16,26),m,0); box((6,53.6,24.6),(27,1,1.6),g,0); [column(-1+4.7*i,53.2,19,1.1,m,2) for i in range(4)]; box((6,53.7,8.5),(5,.4,13),g,0)
    e=who('jspeak',-.35,.15,18,0,0,**JES); mark('jesus',(-.35,.1,1.6)); bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; w_=e.matrix_world@(Vector(c['wrist.R'])+Vector((0,-.06,.06))); ATT[0]=e['ii']; rp=rock('#a98a58','#cbb07c',9,.1)
    for k in range(3):
        V=[];F=[]
        for i in range(24):
            t=i/23; p=w_+Vector((-.10*t-.55*t*t*(.7+.3*k),-.10*math.sin(t*3+k),.22*math.sin(t*3.2)-.30*t*t)); 
            for j in range(5): a=j/5*6.283; V.append((p.x+.011*math.cos(a),p.y+.011*math.sin(a),p.z+.006*math.sin(a)))
        F=[(i*5+j,i*5+(j+1)%5,(i+1)*5+(j+1)%5,(i+1)*5+j) for i in range(23) for j in range(5)]; mesh('azote',V,F,rp)
    ATT[0]=None
    # mesas volcadas y monedas
    tw=ashlar('#7a5232',.3,1.6,.01,.45,axis='xy',var=.2); r=np.random.RandomState(4)
    def mesa(x,y,rx,rz,ry=0):
        M=Matrix.Translation((x,y,0))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Rotation(ry,4,'Y')@Matrix.Rotation(rx,4,'X')
        for c_,s_ in [((0,0,.74),(1.35,.75,.06))]+[((a*.58,b*.30,.36),(.07,.07,.72)) for a in(-1,1) for b in(-1,1)]: o=box(c_,s_,tw,.012); o.data.transform(M)
    mesa(-1.95,1.35,1.25,16); mesa(1.55,1.25,-1.15,-14); mesa(3.3,2.6,0,-6); mesa(-4.3,2.6,0,8); cm=simple('#d2a138',.25,.95); cp=simple('#c4c8cc',.25,.95)
    for i in range(190):
        q=i%3; x,y=((-1.75,.45),(1.45,.35),(.3,.75))[q]; a,b=r.normal(0,.55),r.normal(0,.30); zz=.012 if i<130 else r.uniform(.15,1.15); o=lathe([(.001,-.004),(.030,-.004),(.030,.004),(.001,.004)],(0,0,0),cm if i%3 else cp,12); o.data.transform(Matrix.Translation((x+a,y+b,zz))@Matrix.Rotation(r.uniform(-1,1) if zz>.1 else 0,4,'X')@Matrix.Rotation(r.uniform(-1,1) if zz>.1 else 0,4,'Y')); o.name='moneda'
    # jaulas y palomas, ovejas y bueyes
    cg=simple('#8a6a3a',.7)
    for x,y in ((2.6,.55),(-3.2,.75)): [box((x-.24+.06*i,y-.2,.24),(.012,.012,.44),cg,0) for i in range(9)]; [box((x,y,q),(.52,.42,.03),cg,.005) for q in (.02,.47)]; [box((x-.24+.06*i,y+.2,.24),(.012,.012,.44),cg,0) for i in range(9)]
    for i,(x,y,zz,s,rz) in enumerate(((.95,.9,2.45,.40,40),(-1.5,1.4,2.75,.38,-30),(2.4,1.9,2.9,.38,60),(-2.9,2.2,2.4,.34,-60),(.1,2.8,3.2,.36,10))): paloma((x,y,zz),s,rz,.7)
    animal('buey',4.6,1.15,0,-104,.86,'#8a5a3a',.55); animal('buey',5.7,2.2,0,-96,.86,'#b08a60',-.5); rebano([(-3.95,-.35,-70,1,0),(-4.7,.35,-80,1,0),(-3.35,.15,-60,.9,0),(-5.5,-.1,-86,1,1)],lambda X,Y:X*0)
    for n,x,y,rz,k,kw in (('raise',1.05,.35,-24,3,{}),('jreach',2.25,-.05,44,4,{}),('raise',-2.55,.95,60,6,{}),('jreach',-1.75,-.15,-44,2,{}),('walk',3.6,.25,-110,5,{}),('walk',-4.6,1.35,96,1,{}),('manC',-3.6,3.0,24,7,dict(aba='#28406e')),('manC',2.9,3.3,-24,1,dict(aba='#28406e')),('manB',3.9,3.6,-28,5,{}),('womA',-5.4,2.2,60,3,{}),('pull',5.2,.55,-80,9,{})): who(n,x,y,rz,0,k,**kw)
    if night: brazier(-2.9,3.9,0,1.3,150,1.1); brazier(2.0,3.9,0,1.3,150,1.1); light('AREA',(0,-7,3.8),(0,.3,1.1),200,(1,.80,.56),3)
    else: light('AREA',(-1,-7,3.8),(0,.3,1.1),260,(1,.94,.84),4)
    cam((0,-8.8,1.8),(0,0,1.62),39,9.4,6.3)
