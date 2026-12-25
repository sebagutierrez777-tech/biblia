from sc18 import *
def texto(tx,c,sz,mt,ext=.012):
    cu=bpy.data.curves.new('t','FONT'); cu.font=bpy.data.fonts.load('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf' if not any('\u0590'<=q<='\u05ff' for q in tx) else '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',check_existing=True); cu.body=tx; cu.size=sz; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.extrude=ext; o=bpy.data.objects.new('t',cu); S().collection.objects.link(o); cu.materials.append(mt); o.matrix_world=Matrix.Translation(c)@Matrix.Rotation(1.5708,4,'X'); return o
def pared3(night=False):
    reset(); HAZE[0]=None; H=5.2
    if night: skynight(moon=(24,16),mst=.3,low='#2a4877',high='#070e22',stars=1.2)
    else: dusk(12); HAZE[0]=None
    bl=ashlar('#2a5688',.62,.26,.012,.5,var=.16); cr=plaster('#d3bd92'); gd=simple('#d2a138',.3,.95); fl=ashlar('#7d6a54',1.1,1.1,.008,.6,axis='xy',var=.1); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.16; grid(-10,10,-9,8,2,2,lambda X,Y:X*0,fl)
    box((0,5,H/2),(16,.5,H),cr,.02); box((0,4.72,.75),(16,.1,1.5),bl,.01); box((0,4.70,1.55),(16,.12,.10),gd,.01); box((0,4.70,4.75),(16,.12,.5),bl,.01); box((0,4.68,4.46),(16,.12,.08),gd,.01); [box((s*7,0,H/2),(.5,14,H),bl,.02) for s in(-1,1)]; box((0,0,H+.05),(16,14,.2),ashlar('#5a3a24',.5,9,.012,.45,axis='xy'),0)
    [column(x,3.6,H-.1,.34,bl,0,'ion',gd) for x in (-5.0,5.0)]; [box((-8+1.0*i,4.64,.75),(.5,.03,.5),gd,.02) for i in range(17)]
    # escritura y mano
    em=simple('#ffcf6a',.5,0,'#ffb43a',9); texto('מנא מנא תקל ופרסין'[::-1],(.35,4.72,3.55),.66,em); mark('letras',(.35,4.6,3.55)); [light('POINT',(x,4.1,3.5),e=46,col=(1,.72,.32),size=.4) for x in (-1.6,.5,2.4)]
    sk=skin('#d9a87c') if True else None; hx,hy,hz=-2.62,4.34,3.42
    def cap(a,b,r0,r1): a,b=Vector(a),Vector(b); d=b-a; o=lathe([(.001,-r0*.8),(r0*.8,-r0*.45),(r0,0),(r1,d.length),(r1*.75,d.length+r1*.6),(.001,d.length+r1*.9)],(0,0,0),sk,16); o.name='mano'; o.data.transform(Matrix.Translation(a)@d.to_track_quat('Z','Y').to_matrix().to_4x4())
    palm=boulder((hx-.32,hy-.02,hz-.10),(.25,.10,.19),sk,3,0,5,.05); palm.name='mano'
    for k,(dz,l1,l2,dn) in enumerate(((.13,.26,.24,.03),(.05,.20,.13,-.09),(-.04,.18,.12,-.10),(-.12,.15,.10,-.09))): a=(hx-.12,hy-.02,hz-.10+dz); b=(hx-.12+l1,hy+(.10 if k==0 else -.05),hz-.10+dz+dn*.4); cap(a,b,.060,.052); cap(b,(b[0]+(l2 if k==0 else -.03),b[1]+(.16 if k==0 else .10),b[2]+(dn if k==0 else -.05)),.052,.040)
    cap((hx-.30,hy-.08,hz+.02),(hx-.02,hy-.08,hz+.12),.062,.048); cap((hx-.86,hy-.05,hz-.22),(hx-.50,hy-.03,hz-.14),.10,.12); mark('mano',(hx-.2,hy,hz)); light('POINT',(hx-.1,hy-.9,hz+.3),e=20,col=(1,.86,.6),size=.2)
    # mesa del banquete con los vasos del templo
    tw=ashlar('#5a2f1c',2.4,.2,.01,.5,axis='xy'); box((1.1,2.35,.72),(6.4,1.0,.08),tw,.02); box((1.1,2.35,.765),(5.8,.86,.02),fabric('#6d1f2a'),.01); [box((1.1+a*3.0,2.35+b*.38,.35),(.12,.12,.7),tw,.01) for a in(-1,1) for b in(-1,1)]; [copa(-1.4+.62*i,2.2+.3*(i%2),.775,gd if i%4 else simple('#c8ccd2',.25,.95),1.25) for i in range(9)]; fruta((1.4,2.35,.80),44,('#7a2f5a','#d89a2a','#8a2a1a'),.04,3,(.6,.25,.09)); lathe([(.12,0),(.05,.05),(.04,.2),(.22,.34),(.24,.42),(.20,.42),(.001,.3)],(3.4,2.4,.775),gd,30)
    # rey, reina, grandes
    box((1.35,3.62,.62),(1.1,.9,.12),gd,.02); box((1.35,3.98,1.5),(1.1,.10,1.9),gd,.03); box((1.35,3.91,1.5),(.88,.03,1.6),fabric('#4a1f5a'),.01); e=who('raise',1.35,3.15,-6,.05,0,tunic='#6d2a66',belt='#d2a138',haircol='#120c09',tone='#a8744c',hd=.95); crown(e); mark('rey',(1.35,3.1,1.9))
    who('jreach',-1.05,.55,150,0,0,tunic='#e6dcc4',aba='#2f4f78',belt='#c9962e',haircol='#a39c90',tone='#a8744c',hd=.95) if False else who('orator',-1.05,.45,-146 if False else 34,0,0,tunic='#e6dcc4',aba='#2f4f78',belt='#c9962e',haircol='#a39c90',tone='#a8744c',hd=.95) if False else who('jspeak',-1.05,.45,42,0,0,tunic='#e6dcc4',aba='#2f4f78',belt='#c9962e',haircol='#a39c90',tone='#a8744c',hd=.95); mark('daniel',(-1.05,.45,1.7))
    C=('#8a2f3a','#2f5a6a','#b8862e','#5a2f6a','#3f6a4a')
    for i,(n,x,y,rz,k) in enumerate((('womA',2.35,3.3,-10,1),('manC',.15,3.25,6,7),('publican',3.35,3.2,-14,3),('raise',4.15,1.6,-40,4),('manC',3.05,.55,-46,5),('bow',2.2,-.15,-120,2),('womA',4.25,.35,-54,3),('manC',-2.75,.75,52,6),('womA',-3.55,1.35,44,2),('publican',-2.35,2.45,24,8),('raise',-4.35,.55,54,9))): who(n,x,y,rz,0,k,**(dict(tunic=C[i%5],belt='#d2a138') if n!='manC' else dict(aba=C[i%5],tunic='#e6d8b4',belt='#d2a138')))
    [guerrero(x,3.9,0,rz,1,i,'#a8803a',tun='#2f4f78',escudo=True,grebas=False) for i,(x,rz) in enumerate(((-4.0,20),(6.0,-24)))]; [brazier(x,2.7,0,1.35,200 if night else 130,1.15) for x in (-5.4,5.6)]
    lathe([(.24,0),(.18,.06),(.04,.14),(.032,1.7),(.06,1.76)],(-1.75,3.7,0),gd,26); [flame((-1.75+.16*k,3.7,1.80),.15,8 if k==0 else 0,light_=k==0) for k in (-2,-1,0,1,2)]; box((-1.75,3.7,1.76),(.75,.06,.05),gd,.01)
    light('AREA',(0,-6.5,3.6),(0,.6,1.2),250 if night else 330,(1,.78,.52),3); cam((.25,-8.2,1.9),(.25,0,1.98),40,9.6,6.3)
def ester3(night=False):
    reset(); HAZE[0]=None; H=5.2
    if night: skynight(moon=(24,16),mst=.3,low='#2a4877',high='#070e22',stars=1.2)
    else: skyday(elev=40,rot=-66,st=.15,cloud=.3,sun=7,scol=(1,.88,.66),ang=.01)
    mb=ashlar('#e0d4b8',9,9,0,.8,plain=True,var=.03); gd=simple('#d2a138',.3,.95); fl=ashlar('#9a5a4a',.8,.8,.010,.6,axis='xy',var=.30); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.16; grid(-12,12,-9,14,2,2,lambda X,Y:X*0,fl)
    [column(x,y,H,.30,mb,0,'ion',gd) for x in (-5.6,-2.5,2.5,5.6) for y in (4.0,7.2)]; box((0,4,H+.18),(15,.7,.4),mb,.03); box((0,7.2,H+.18),(15,.7,.4),mb,.03); box((0,3.6,H+.18),(15,.06,.14),gd,.01)
    [linen(a,4.5,b,4.5,4.9,fabric(c)) for a,b,c in ((-5.4,-4.2,'#efe8d8'),(-4.2,-2.8,'#2f6f8a'),(2.8,4.2,'#2f6f8a'),(4.2,5.4,'#efe8d8'))]; [box((s*7.2,2,H/2),(.5,16,H),plaster('#d3bd92'),.02) for s in (-1,1)]
    HAZE[0]=HZ(night,'#cfd6d2',a=200,s=.7); grid(-60,60,8.5,160,60,60,lambda X,Y:X*0-.05,earth('#8a9a5a','#b0a870','#6b7a3e',.6,.3)); [olivo(x,y,0,1.3,i) for i,(x,y) in enumerate(((-3.4,13),(.8,15),(3.6,12.5)))]; montes(H=60,y0=90); HAZE[0]=None
    box((0,1.6,.012),(7.2,4.2,.02),fabric('#6d1f2a'),.004); box((0,1.6,.022),(6.6,3.6,.02),fabric('#a5753f'),.004); box((0,1.6,.032),(6.2,3.2,.02),fabric('#6d1f2a'),.004)
    # lecho del rey y mesa
    box((1.65,2.2,.34),(2.0,.95,.22),gd,.04); box((1.65,2.2,.50),(1.9,.86,.16),fabric('#5c2a62'),.06); [boulder((2.45,2.2+.2*k,.70),(.20,.17,.16),fabric('#c9862e'),k+3,0,4,.1) for k in (-1,1)]; e=who('sitspeak',1.45,1.72,-38,.12,0,tunic='#e6d8b4',aba='#5c2a62',belt='#d2a138',haircol='#120c09',tone='#a8744c',hd=.95); crown(e); mark('rey',(1.45,1.7,1.5))
    q=who('womA',.05,.95,34,.03,1,tunic='#d8b060',veil='#f0e6cf',belt='#7a1f3a',haircol='#1a100a',tone='#c08a62',hd=.95) if False else who('debora',-.35,.55,-34,.03,1,tunic='#c8983a',veil='#f0e6cf',belt='#7a1f3a',haircol='#1a100a',tone='#c08a62',hd=.95); crown(q,'#d2a138',.92); mark('ester',(-.35,.55,1.6))
    who('kneelpray',-1.75,-.10,58,.03,0,tunic='#3a3f4a',aba='#5a1f24',belt='#d2a138',haircol='#1d130c',tone='#a06c48',hd=.95) if False else who('bowup',-1.80,-.05,62,.03,0,tunic='#3a3f4a',aba='#5a1f24',belt='#d2a138',haircol='#1d130c',tone='#a06c48',hd=.95); mark('aman',(-1.8,0,1.1))
    tw=ashlar('#6a3a20',2.4,.2,.01,.5,axis='xy'); box((.75,.85,.50),(1.1,.6,.05),gd,.02); [box((.75+a*.48,.85+b*.24,.25),(.05,.05,.5),gd,.01) for a in(-1,1) for b in(-1,1)]; [copa(.45+.22*i,.8+.1*(i%2),.525,gd,.95) for i in range(3)]; fruta((1.05,.85,.56),20,('#7a2f5a','#d89a2a','#8a2a1a'),.03,3,(.2,.16,.06))
    for x,y,rz,k in ((-3.4,1.6,48,0),(-4.3,.75,56,1),(4.2,1.5,-46,2),(3.9,3.0,-20,3)): guerrero(x,y,0,rz,1,k,'#b08a3a',tun=('#2f6f8a','#c9862e')[k%2],escudo=k!=0,grebas=False)
    for n,x,y,rz,k,t,v in (('womA',.35,3.1,4,2,'#c9d6d0','#8a4a5a'),('womA',-1.15,2.6,18,4,'#d8c0a0','#4f7a78'),('womA',3.15,.75,-52,3,'#d9c8b0','#7a3b52')): who(n,x,y,rz,.03,k,tunic=t,veil=v)
    who('publican',4.75,.55,-58,0,6,tunic='#e6d8b4',aba='#2f5a6a'); who('manC',-3.0,.35,58,0,8,tunic='#e6d8b4',aba='#8a5a2a'); [brazier(x,3.3,0,1.35,200 if night else 60,1.1) for x in (-2.5,2.65)]
    if night: light('AREA',(-.5,-6.5,3.6),(0,.6,1),330,(1,.76,.48),3.4)
    else: light('AREA',(-6.5,-3,4),(0,1,1),260,(1,.9,.72),3); light('AREA',(0,-7,3.6),(0,.6,1),330,(1,.94,.84),4)
    cam((0,-7.8,1.65),(0,0,1.45),41,8.6,6.3)
def calavera(x,y,z,rz,s=1,mt=None,ng=None,tilt=0):
    M=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Rotation(tilt,4,'X')@Matrix.Scale(s,4)
    for c,q,m in (((0,.02,.10),(.078,.095,.082),mt),((0,-.055,.045),(.052,.045,.055),mt),((-.032,-.085,.075),(.021,.018,.020),ng),((.032,-.085,.075),(.021,.018,.020),ng),((0,-.100,.040),(.011,.010,.016),ng),((0,-.085,.005),(.036,.022,.012),ng)): o=boulder((0,0,0),q,m,2,0,3,.03); o.data.transform(M@Matrix.Translation(c)); o.name='hueso'
def huesos3(night=False):
    reset(); w=cielo(night,20,-128,.75,9.1,'#c9b8a0',scol=(1,.82,.56)); h=lambda X,Y:(fbm(X*.3+5,Y*.3,3,6)-.5)*.35+(fbm(X*1.5,Y*1.5,7,4)-.5)*.08+np.clip((np.abs(X)-9)/14,0,1)**1.4*9*np.clip(Y/12,0,1); grid(-46,46,-9,70,460,420,h,earth('#8a7050','#bc9e74','#7a6a4a',.03,.8)); z=seat(h); rocks(120,(-10,10,-5,7),h,rock('#7c6a58','#b09a80',1.1,.2),(.04,.24),5); montes(('#7a6250','#a88a6c','#7a6a4a'),.02,80,z0=-2,s=9); glow(w,(.05,1,.16),'#ffe0a8',12,.8 if not night else .3)
    bn=plaster('#e2d8bf'); ng=simple('#1c1410',.95); r=np.random.RandomState(8)
    def hueso(x,y,L,rd,rz,ti=0,dz=0):
        o=lathe([(.001,-L*.52),(rd*1.9,-L*.5),(rd*1.7,-L*.44),(rd,-L*.34),(rd*.9,0),(rd,L*.34),(rd*1.8,L*.44),(rd*2,L*.5),(.001,L*.52)],(0,0,0),bn,10); o.name='hueso'; o.data.transform(Matrix.Translation((x,y,z(x,y)+rd*1.4+dz))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(1.5708+ti,4,'X'))
    def torax(x,y,rz):
        M=Matrix.Translation((x,y,z(x,y)+.13))@Matrix.Rotation(rz,4,'Z')
        for k in range(8):
            q=.135*(.7+.3*math.sin(math.pi*(k+1.5)/9))
            for s in (-1,1): o=tubo3([(s*q*math.sin(a),-.26+.065*k,.02-q*math.cos(a)*.85) for a in np.linspace(.15,2.75,12)],lambda t:.0095,bn,6,'hueso'); o.data.transform(M@Matrix.Rotation(3.1416,4,'Y'))
        for k in range(13): o=boulder((0,-.34+.055*k,.13),(.022,.026,.022),bn,k,0,2,.1); o.data.transform(M); o.name='hueso'
    for i in range(210): x,y=r.uniform(-7,7),r.uniform(-2.4,4.6)**1; hueso(x,y,r.uniform(.2,.46),r.uniform(.011,.02),r.uniform(0,6.28),r.uniform(-.15,.15))
    for i in range(30): x,y=r.uniform(-6,6),r.uniform(-1.9,3.4); calavera(x,y,z(x,y),r.uniform(-70,70),r.uniform(1.15,1.35),bn,ng,r.uniform(-.3,.25))
    [torax(r.uniform(-5.4,5.4),r.uniform(-1.7,2.8),r.uniform(0,6.28)) for i in range(13)]; [calavera(x,y,z(x,y),rz,1.6,bn,ng,-.1) for x,y,rz in ((.9,-1.55,-20),(-.55,-1.75,28),(2.35,-1.35,14))]
    e=who('raise',-2.05,.10,64,z(-2,.1),0,tunic='#d8cbae',aba='#4a5a78',belt='#4a2f1c',haircol='#8f887c',tone='#a06c48',hd=.95) if False else who('jopen',-2.15,.10,58,z(-2.1,.1),0,tunic='#d8cbae',aba='#4a5a78',belt='#4a2f1c',haircol='#8f887c',tone='#a06c48',hd=.95); mark('ezequiel',(-2.15,.1,1.7))
    # los que ya se levantan: un ejército
    for i,(n,x,y,rz) in enumerate((('jfold',.55,1.15,-18),('raise',1.75,.75,-30),('kneelpray',2.75,-.05,-60),('jpray',3.35,1.15,-44),('sitraise' if False else 'kneelpray',.95,-.35,-74),('jfold',4.35,.45,-56))): who(n,x,y,rz,z(x,y),i,tunic=('#cbbd9c','#b8a27c','#d8ccb0')[i%3],aba='#8a7a5a',haircol=('#20130b','#3a2416')[i%2],hd=.95); 
    for i in range(34): x=-1.6+.62*(i%12)+.3*(i//12); y=4.2+1.5*(i//12)+r.uniform(-.2,.2); guerrero(x,y,z(x,y),r.uniform(-12,12)-8,1,i,'#8d9096',lo=True,escudo=i%2==0,grebas=False)
    mark('viento',(1.2,2.5,1.4)); mark('luz',(.6,40,12)); light('AREA',(1.5,2.6,6.5),(1.2,.8,.6),260 if night else 240,(1,.92,.74),1.6)
    frente(night,240,190,(1,.90,.74)); cam((.2,-8.2,1.75),(.2,0,1.28),41,9.0,6.3)
def ninive3(night=False):
    reset(); HAZE[0]=HZ(night,'#d2bf9f',a=200,s=.7)
    if night: w=dusk(-34); HAZE[0]=('#9a7480',200,.65,.6)
    else: w,*_=skyday(elev=34,rot=-126,cloud=.5,sun=5,scol=(1,.88,.64),seed=3.3)
    fl=ashlar('#b0946a',.95,.72,.018,.45,axis='xy',var=.14); grid(-24,24,-9,50,320,300,lambda X,Y:(fbm(X*1.1,Y*1.1,5,5)-.5)*.05,fl); br=ashlar('#c0935e',.7,.3,.02,.45,var=.16); bl=ashlar('#2f5f8a',.5,.24,.014,.5,var=.16); gd=simple('#d2a138',.3,.95); st=ashlar('#cbb48a',9,9,0,.8,plain=True,var=.05); Y=7.5
    for s in (-1,1):
        box((s*3.15,Y,3.7),(2.6,3.0,7.4),br,.04); [box((s*3.15+a,Y-1.3,7.65),(.5,.45,.6),br,.03) for a in np.arange(-1,1.2,.68)]; box((s*3.15,Y-1.53,6.7),(2.7,.08,.5),bl,.01); box((s*3.15,Y-1.53,3.4),(2.7,.08,.22),bl,.01); box((s*9,Y+.5,2.7),(9.4,2,5.4),br,.04); [box((s*(4.9+.95*i),Y-.4,5.65),(.55,.4,.55),br,.03) for i in range(9)]; box((s*9,Y-.53,4.7),(9.4,.06,.35),bl,.01)
        # toro alado: cuerpo de toro, alas y corona
        x=s*2.55; yy=Y-2.05; box((x,yy,.18),(1.5,.9,.36),st,.03); animal('buey',x,yy+.1,.36,-s*18,1.02,'#c9b48c',.0); 
        for k in range(9): t=k/8; o=boulder((0,0,0),(.62-.03*k,.05,.085),st,k,0,4,.05); o.data.transform(Matrix.Translation((x+s*(.55+.03*k),yy-.05,1.75+.13*k))@Matrix.Rotation(-s*(.30+.05*k),4,'Y'))
    def arco():
        R0=1.85; V=[];F=[];n=30
        for i in range(n): a=math.pi*i/(n-1); V+=[(R0*math.cos(a),Y-1.55,3.9+R0*math.sin(a)*.9),((R0+.45)*math.cos(a),Y-1.55,3.9+(R0+.45)*math.sin(a)*.9)]
        F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)]; o=mesh('arco',V,F,bl); o.modifiers.new('s','SOLIDIFY').thickness=.2
    arco(); box((0,Y+.2,6.95),(3.9,2.4,1.6),br,.03); r=np.random.RandomState(5); cs=[plaster('#c9a878'),plaster('#b08a60')]; [box((x,y,s*.5),(s,s,s*1.1),cs[i%2],0,r.uniform(-8,8)) for i in range(40) for x,y,s in [(r.uniform(-16,16),r.uniform(16,46),r.uniform(3,5.5))] if abs(x)>1.8]; [box((0,48,2+3*i),(16-3.4*i,14-3*i,3),br,.05) for i in range(5)]; [palm3(x,y,q) for x,y,q in ((-11,4.6,5.2),(11.5,4.4,5.6))]
    who('jopen',-.15,.35,-4,0,0,tunic='#b9a27a',aba='#5a6a5a',belt='#4a2f1c',haircol='#3a2c22',tone='#a06c48',hd=.95); mark('jonas',(-.15,.35,1.7))
    sk=('#6a5a48','#7a6850','#5a4c3e','#80705a')
    for i,(n,x,y,rz,k) in enumerate((('kneelpray',1.15,.15,-76,1),('womkneel',2.05,-.35,-72,2),('bow',2.95,.35,-86,3),('jpray',2.35,1.25,-56,4),('womkneel',3.7,-.35,-78,5),('kneelpray',4.4,.55,-74,6),('kneelpray',-1.45,.05,78,7),('womkneel',-2.3,-.45,74,8),('bow',-3.1,.35,88,1),('jpray',-2.05,1.25,54,2),('kneelpray',-3.85,-.35,76,3),('womA',-4.5,.7,64,4),('womkneel',-.95,2.3,20,5),('kneelpray',.9,2.5,-14,6),('jpray',3.5,1.9,-46,7),('womA',-3.35,1.9,44,8),('childA',1.75,.75,-60,2),('childB',-1.75,.65,60,3))): who(n,x,y,rz,0,k,**({} if n.startswith('child') else dict(tunic=sk[i%4],**({'veil':sk[(i+1)%4]} if n.startswith('wom') else {'aba':sk[(i+2)%4]}))))
    # el rey, bajado de su trono, sobre ceniza
    e=who('sitblind',5.15,-.05,-70,.03,0,tunic='#6a5a48',belt='#4a3a2a',haircol='#120c09',tone='#a8744c',hd=.95); boulder((5.15,.05,.03),(.85,.6,.07),simple('#8a8680',1),4,0,5,.4); mark('rey',(5.15,0,1)); boulder((4.55,-.75,.07),(.3,.2,.07),fabric('#5c2a62'),4,0,5,.5)
    rebano([(-5.3,.2,70,.9,0),(-5.0,-.75,84,.9,1)],lambda X,Y:X*0)
    for i in range(14): x,y=-2.3+.36*i,5.0+.6*(i%3); who(('manA','womA','raise')[i%3],x,y,(-1)**i*12,0,i,lo=True,tunic=sk[i%4])
    if night: torchpole(-1.35,3.3,0,2.3,140); torchpole(1.5,3.4,0,2.3,140)
    frente(night,270,190,(1,.92,.78)); cam((.2,-8.8,1.8),(.2,0,1.90),39,9.8,6.3)
def naaman3(night=False):
    reset(); HAZE[0]=HZ(night,'#b9cbd0',a=180,s=.7)
    if night: w=dusk(-34); HAZE[0]=('#9a7a8a',180,.65,.6)
    else: w,*_=skyday(elev=36,rot=-126,cloud=.5,sun=4.8,scol=(1,.9,.7),seed=2.1)
    f=lambda X,Y:-1.6+1.75*np.clip((Y-3.6-.5*np.sin(X*.5))/1.6,0,1)**.8+(fbm(X*.4,Y*.4,3,6)-.5)*.5*np.clip((Y-3.4)/2,0,1)+np.clip((Y-9)/30,0,1)*1.2+(fbm(X*1.6,Y*1.6,7,4)-.5)*.10; grid(-40,40,-9,70,420,420,f,earth('#8d7650','#b89f70','#66763a',.45,.7)); z=seat(f); rocks(150,(-12,12,3.6,6.5),f,rock('#84786a','#b9ab96',1.1,.15),(.05,.35),5); grass(3400,(-14,14,5.2,15),f,'#6f7c38',.22,5,col2='#b5a65c')
    grid(-40,40,-9,5.4,520,240,lambda X,Y:(fbm(X*.7,Y*1.6,4,5)-.5)*.07+.035*np.sin(9*np.sqrt((X-.1)**2+(Y-.1)**2))*np.exp(-np.sqrt((X-.1)**2+(Y-.1)**2)/1.3),water('#24524c' if not night else '#22405a',.05,2.4,.40,.06,(1,2,1))); montes(H=56,z0=-4)
    who('raise',.10,.10,-6,-.98,0,tunic='#efe9da',belt='#c9962e',haircol='#20130b',tone='#b98a62',hd=.95); mark('naaman',(.1,.1,.75)); mark('agua',(.1,.0,.03)); light('AREA',(.4,-1.6,5.5),(.1,.1,.4),180,(1,.94,.78),.9)
    # siervos en la orilla con su ropa y armadura
    for n,x,y,rz,k in (('raise',-1.55,5.0,14,3),('manB',-2.35,5.3,18,5),('jspeak',1.55,5.0,-14,7),('manC',2.35,5.4,-18,1),('womA',-3.3,5.2,24,2),('manA',3.2,5.2,-22,8)): who(n,x,y,rz,z(x,y),k)
    carro(4.9,6.7,z(4.9,6.7),-62,1,('#7a2a24','#b8862e'),paso=.0,gente=False) if True else None; guerrero(-4.4,5.4,z(-4.4,5.4),28,1,2,'#a8803a',tun='#7a2a24',grebas=False); guerrero(-5.3,5.9,z(-5.3,5.9),30,1,3,'#a8803a',tun='#7a2a24',escudo=True,grebas=False); boulder((.35,4.75,z(.3,4.7)+.1),(.38,.24,.12),fabric('#7a2a3a'),4,0,5,.5); boulder((.0,4.6,z(0,4.6)+.12),(.16,.16,.14),simple('#a8803a',.3,.9),3,0,4,.05)
    for i,(x,y,s) in enumerate([(-7.6,8.0,1.2),(8.6,9.4,1.3),(-12.5,13,1.6),(14,15,1.6)]): tree((x,y,z(x,y)),5.0*s,3.6*s,4+i,leaf='#5f7a3c',leaf2='#93a75c',leaves=28000,ls=.085,tw=.5,gnarl=.4,lw=.26)
    juncos([(-5.0,2.9,-.5,.5),(5.2,3.0,-.5,.6),(-7.5,3.2,-.4,.7),(7.6,3.3,-.4,.7),(-3.0,3.6,-.3,.35),(3.3,3.5,-.3,.35)],100,1.6)
    if night: torchpole(-2.9,5.0,z(-2.9,5),1.8,150); torchpole(2.8,5.0,z(2.8,5),1.8,150)
    frente(night,230,180); cam((.05,-7.2,1.45),(.05,0,.98),41,7.8,6.3)
def silbo3(night=False):
    reset(); HAZE[0]=HZ(night,'#d8c0a8',a=300,s=.6)
    if night: w=skynight(moon=(24,-116),mst=1.1,low='#2f4d80',high='#070e22',stars=1.5,milky=.6)
    else: w,*_=skyday(elev=10,rot=-60,cloud=.5,sun=4.6,scol=(1,.76,.5),grad=[(0,'#ffd7a4'),(.10,'#f3bf9c'),(.32,'#a9b6cc'),(1,'#5a7cae')],ccol='#ffe0c0',cdark='#b098a0',seed=5.4)
    glow(w,(-.42,1,.12),'#ffdc9a',12,1.0 if not night else .25); mark('luz',(-420,1000,120))
    rk=rock('#6a5444','#a88a6c',.7,.35); h=lambda X,Y:(fbm(X*.4,Y*.4,3,6)-.5)*.30+(fbm(X*2,Y*2,7,4)-.5)*.06-np.clip((-1.9-X)/2.2,0,1)**1.3*5*np.clip((Y+4)/3,.4,1); grid(-30,9,-9,14,520,340,h,earth('#7a6048','#a88a68','#6d6440',.02,.9)); z=seat(h); rocks(130,(-2.2,8,-4,3),h,rk,(.04,.3),5)
    # boca de la cueva: pared rocosa con hueco
    cx,cz=2.3,1.45; hu=lambda X,Z:np.clip(1.12-np.sqrt(((X-cx)/1.55)**2+((Z-cz)/1.75)**2),0,.6)/.6
    o=wall(-1.6,10,-.6,8,lambda X,Z:(fbm(X*.5,Z*.5,11,7)-.5)*2.0+(fbm(X*2.2,Z*2.2,12,5,True)-.5)*.35+.30*np.clip(Z-3,0,9)*0+3.6*hu(X,Z)**.7+np.clip((.4-X)/1.6,0,1)**2*3.2,rk,620,420,2.0); light('POINT',(cx+.5,4.2,1.2),e=26,col=(1,.58,.26),size=.3)
    A=dict(tunic='#b09a70',aba='#5a4636',belt='#4a2f1c',haircol='#8f887c',tone='#9a6440',hd=.95); e=who('jpray',1.05,.35,-58,z(1,.3),0,**A) if False else who('bowup' if False else 'jpray',.95,.30,-52,z(.9,.3),0,veil='#5a4636',**A); mark('elias',(.95,.3,1.6)); staff(e,'L',1.75) if False else None
    # manto que le cubre la cabeza
    bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; hp=Vector(c['head']); ATT[0]=e['ii']; V=[];n=34
    for i in range(n):
        a=math.pi*(-.20+1.40*i/(n-1))
        for k in range(18): t=k/17; rr=(.128+.10*min(1,t*1.6)+.03*math.sin(a*5+t*3)*t); zz=.190-.62*t; q=min(1,t*4.5)**.5; V.append((hp.x+rr*math.cos(a)*q,hp.y+.02+rr*1.05*math.sin(a)*q,hp.z+zz))
    F=[(i*18+k,(i+1)*18+k,(i+1)*18+k+1,i*18+k+1) for i in range(n-1) for k in range(17)]; o=mesh('capa',V,F,fabric('#5a4636')); o.modifiers.new('s','SOLIDIFY').thickness=.012; o.modifiers.new('ss','SUBSURF').levels=1; o.data.transform(e.matrix_world); ATT[0]=None
    # valle y montes lejanos
    mt=rock('#6a4a38','#a07a5a',.035,.14); hs=lambda X,Y:-34+90*fbm(X*.011+2,Y*.011,8,9,True)*np.clip((Y-60)/140,0,1)*(1-.45*np.exp(-((X+95)/60)**2)); grid(-420,300,40,620,520,360,hs,mt)
    # restos del viento, terremoto y fuego
    bloques([(x,y,z(x,y)+.12,s,s*.8,s*.7) for x,y,s in ((-.75,.85,.42),(-1.15,.25,.3),(-.35,-.65,.26),(2.95,-.75,.34),(3.6,-.2,.5),(-.9,-.35,.2),(4.4,.4,.42))],rk,3); arbusto(-1.35,1.35,z(-1.3,1.3),.7,4,'#6a7a48','#a0a06a',5000); [flame((x,y,z(x,y)+.05),q,8,light_=q>.25) for x,y,q in ((3.35,-.95,.30),(3.62,-.85,.20),(3.15,-.88,.16))]; mark('humo',(3.35,-.9,.5)); [lathe([(.03,-.3),(.025,.3)],(0,0,0),simple('#1a100a',.95),8).data.transform(Matrix.Translation((3.38,-.9,z(3.3,-.9)+.05))@Matrix.Rotation(a,4,'Z')@Matrix.Rotation(1.45,4,'X')) for a in (.3,1.3,2.2)]
    light('AREA',(-6.5,-1.5,4.2),(1,.2,1.1),420 if not night else 240,(1,.84,.60) if not night else (.76,.86,1),2.2); light('AREA',(1,-7,3.4),(1,0,1),130 if night else 170,(.86,.9,1) if night else (1,.9,.8),4)
    cam((.35,-7.6,1.6),(.35,0,1.45),40,8.4,6.3)
def sodoma3(night=False):
    reset(); HAZE[0]=HZ(night,'#8a5a48','#3a1f24',260,.75); w,*_=skyday(elev=12,rot=-140,cloud=.96,cs=.7,sun=1.2 if night else 2.2,scol=(1,.62,.4),grad=[(0,'#ff8a3a' if not night else '#b8481c'),(.10,'#9a4a34' if not night else '#5a2420'),(.35,'#4a3034' if not night else '#241720'),(1,'#1c1820')],ccol='#8a5a50' if not night else '#4a2c30',cdark='#1c1418',seed=7.7,cloudst=.9)
    glow(w,(.22,1,.04),'#ff7a20',8,1.1); h=lambda X,Y:(fbm(X*.3+5,Y*.3,3,6)-.5)*.35+(fbm(X*1.5,Y*1.5,7,4)-.5)*.09-np.clip((Y-7)/16,0,1)**1.1*9; grid(-60,60,-9,60,460,420,h,earth('#6a4e38','#a07a54','#5a5230',.08,.8)); z=seat(h); rocks(160,(-10,10,-5,6),h,rock('#6a5a4c','#a08c76',1.1,.25),(.04,.34),5); grass(500,(-10,10,-4,6),h,'#6a6236',.12,5)
    gl=lambda X,Y:-9.2+(fbm(X*.02,Y*.02,4,5)-.5)*2; grid(-340,340,44,560,200,200,gl,earth('#4a3428','#7a5a40','#4a4028',.03,.05)); r=np.random.RandomState(9); cs=[plaster('#6a4a34'),plaster('#50382a'),plaster('#86603f')]; ft=simple('#3a0f04',1,0,'#ff6a1a',5)
    for i in range(210): cl=i%3; x=r.normal((26,58,-34)[cl],(12,13,12)[cl]); y=r.uniform(*((90,130),(130,170),(150,190))[cl]); s=r.uniform(2.8,5.4); box((x,y,-9+s*.55),(s,s,s*1.2),cs[i%3],0,r.uniform(-12,12)); (box((x,y-s*.51,-9+s*.6),(s*.3,.05,s*.35),ft,0) if i%2 else None)
    for x,y,q in ((14,88,5),(22,92,8),(30,95,10),(38,96,7),(48,130,11),(60,134,9),(70,138,8),(-28,150,9),(-40,154,8),(-20,152,6),(8,98,5)): flame((x,y,-8),q,1,light_=False); mark('columna',(x,y,0))
    [light('POINT',(x,y,1),e=60000,col=(1,.42,.12),size=5) for x,y in ((26,84),(56,122),(-32,142))]
    # Lot, sus hijas y los ángeles que los apuran; la mujer convertida en sal
    who('walk',-.95,.05,-84 if False else -70,z(-.9,0),0,tunic='#c9b48c',aba='#4a5a6a',belt='#4a2f1c',haircol='#8f887c',tone='#a06c48',hd=.95); mark('lot',(-.95,.05,1.7))
    who('womA',-1.85,-.35,-66,z(-1.8,-.3),1,tunic='#a8624a',veil='#d9b98a',haircol='#20130b'); who('womA',-2.35,.55,-62,z(-2.3,.5),2,tunic='#5f7a78',veil='#c9a878',haircol='#20130b')
    V=dict(tunic='#fbf3e0',belt='#ffdf9a',haircol='#8a5a30',tone='#e0b088',hd=.85); who('jreach',-3.35,.05,64,z(-3.3,0),1,**V); mark('angel',(-3.35,0,1.7)); light('POINT',(-3.4,-1,2.1),e=34,col=(1,.92,.74),size=.3)
    sal=rock('#d8d4cc','#fbf9f4',5,.10); n0=set(bpy.context.scene.objects); e=who('womA',2.35,.85,-158,z(2.3,.8),4,tunic='#f2efe8',veil='#ece8e0',belt='#e6e2d8',haircol='#efece4',tone='#efebe2',hd=.2); bpy.context.view_layer.update(); mark('sal',(2.35,.85,1.3))
    boulder((2.35,.85,z(2.3,.8)+.10),(.55,.48,.22),sal,5,6,5,.5); [boulder((2.35+r.normal(0,.35),.7+r.normal(0,.25),z(2.3,.8)+.05),(r.uniform(.04,.12),)*3,sal,i,0,3,.5) for i in range(24)]
    light('AREA',(5,9,5),(0,.4,1.2),900,(1,.50,.20),3); light('AREA',(-1,-7,3.4),(0,0,1),150 if night else 230,(.92,.86,.95),4)
    cam((0,-8.0,1.65),(0,0,1.38),40,8.8,6.3)
