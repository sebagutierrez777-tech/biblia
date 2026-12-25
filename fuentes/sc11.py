from fauna import *
def acostado(n,x,y,z,rz,k=0,s=1,alt=.17,**q):
    """actor de espaldas en el suelo; rz = hacia dónde apunta la cabeza"""
    e=who(n,0,0,0,0,k,s,**q); e.matrix_world=Matrix.Translation((x,y,z+alt))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Rotation(-1.5708,4,'X')@Matrix.Translation((0,0,-.85)); bpy.context.view_layer.update(); return e
def fruta(P_,n,cs,r0=.03,seed=2,sp=(.3,.2,.06)):
    r=np.random.RandomState(seed); ms=[simple(c,.35) for c in cs]
    for i in range(n): o=boulder((P_[0]+r.normal(0,sp[0]*.5),P_[1]+r.normal(0,sp[1]*.5),P_[2]+abs(r.normal(0,sp[2]))),(r0,)*3,ms[i%len(ms)],i,0,3,.1); o.name='fruta'
def arbusto(x,y,z,s=1,seed=1,leaf='#5f7a36',leaf2='#94a85a',n=11000): tree((x,y,z-.1),1.6*s,1.7*s,seed,leaf=leaf,leaf2=leaf2,leaves=n,ls=.055,tw=.4,gnarl=.7,lw=.3)
def eden3(night=False):
    reset(); HAZE[0]=HZ(night,'#cfe0dc','#1c3352',150,.72)
    if night: w=skynight(moon=(26,-126),mst=1.2,low='#2d5080',high='#070e22',stars=1.4,milky=.5); moon(w,(.20,1,.13),.99988,5); glow(w,(.20,1,.13),'#a9c4f2',300,.6)
    else: w,*_=skyday(elev=24,rot=-32,cloud=.45,sun=4.8,scol=(1,.86,.62),seed=6.8); glow(w,(-.45,1,.12),'#ffe6b0',14,.7)
    mark('luna',(200,1000,130)); f=lambda X,Y:(fbm(X*.3+5,Y*.3,3,6)-.5)*.5-1.05*np.exp(-((X-1.6-1.6*np.sin(Y*.16))/(1.5+.05*np.clip(Y,0,60)))**2)*np.clip((Y+7)/3,0,1)+np.clip((Y-40)/40,0,1)*3; grid(-50,50,-9,110,480,520,f,earth('#5f6a34','#8a8a4a','#5f8232',.75,.6)); z=seat(f); grid(-50,50,-8,110,300,460,lambda X,Y:-.42+.02*(fbm(X,Y*2,4,4)-.5)+X*0,water('#3f8a80' if not night else '#163a50',.04,2.4,.4,.05,(1,2,1)))
    grass(6500,(-12,12,-6,16),f,'#5f8a34',.17,5,col2='#a8b858',mask=(lambda x,y:abs(x-1.6-1.6*math.sin(y*.16))>1.35) if False else None); flores(f,1500,('#d84a4a','#f2e6f0','#f0c83a','#c06ad0','#ff9a5a'))
    # árbol de la vida al centro
    tree((-1.35,3.6,z(-1.35,3.6)-.1),5.2,4.6,9,leaf='#4f7a30',leaf2='#a3bf5a',bark='#6a5038',leaves=70000,ls=.075,tw=.4,gnarl=.55,lw=.28); fruta((-1.35,2.35,1.75),60,('#d8402a','#e8a02a'),.05,3,(1.15,.35,.55)); light('AREA',(-1.35,.6,6.5),(-1.35,3.4,3.2),420 if not night else 260,(1,.92,.66),1.6); mark('vida',(-1.35,3.4,3.2))
    for i,(x,y,s) in enumerate(((-7.2,5.5,1.2),(6.6,6.5,1.25),(-10.5,11,1.5),(10.5,12,1.6),(4.8,15,1.4),(-5,17,1.5))): tree((x,y,z(x,y)-.1),5.0*s,3.8*s,20+i,leaf=('#4f7434','#5f8a3a','#6f8f3f')[i%3],leaf2='#9ab45e',leaves=26000,ls=.10,tw=.5,gnarl=.4,lw=.26)
    palm3(8.2,3.4,4.2,z(8.2,3.4)-.1); palm3(-8.8,3.0,4.6,z(-8.8,3)-.1)
    for x,y,s,k in ((-4.2,-.9,.75,1),(4.9,-.8,.8,2),(-6.1,.8,1.0,3),(5.9,1.5,1.0,4)): arbusto(x,y,z(x,y),s,k)
    # animales en paz
    fiera('leon',-3.05,.35,z(-3,.3),-60,1,.5); rebano([(-1.95,-.75,70,.95,0),(-2.35,-1.25,120,.8,1)],f); fiera('ciervo',.05,.25,z(0,.2),-75,1.05,.4); fiera('ciervo',-.55,1.35,z(-.5,1.3),-40,.9,.3); fiera('jirafa',4.3,7.5,z(4.3,7.5),-58,.92,.4); fiera('elefante',6.9,9.0,z(6.9,9),-50,.9,.4); animal('caballo',3.7,1.2,z(3.7,1.2),-68,.92,'#efe6d8',.3,'#d8cbb4'); fiera('camello',-5.0,4.2,z(-5,4.2),60,.95,.4); fiera('leon',3.85,-.75,z(3.8,-.7),62,.95,.2,melena=False)
    for i,(x,y,zz,s,rz) in enumerate(((.9,1.2,2.15,.30,40),(2.4,2.0,2.55,.28,-30),(-3.6,1.0,2.4,.26,20))): paloma((x,y,zz),s,rz,1.0)
    hm=lambda X,Y:-4+fbm(X*.012+4,Y*.012,5,8,True)**1.5*52*np.clip((Y-110)/90,0,1); grid(-320,320,90,460,360,200,hm,earth('#6f7a4a','#9aa06a','#5f7a3a',.6,.05))
    light('AREA',(0,-7,3.6),(0,0,.9),110 if night else 260,(.8,.88,1) if night else (1,.94,.82),4)
    cam((0,-8.6,1.65),(.1,0,1.52),40,9.4,6.3)
def altar(x,y,z,st,seed=1,leña=True):
    for i in range(3): [boulder((x-.42+.42*j+.08*(i%2),y,z+.14+.24*i),(.27,.40,.16),st,seed*30+i*5+j,0,4,.4) for j in range(3)]
    if leña: [lathe([(.045,-.55),(.04,.55)],(0,0,0),rock('#5a3d26','#7a5a3a',6,.2),10).data.transform(Matrix.Translation((x+(-.25+.17*q),y,z+.83+.05*(q%2)))@Matrix.Rotation(1.5708,4,'X' if q%2 else 'Y')) for q in range(4)]
def cainabel3(night=False):
    reset(); HAZE[0]=HZ(night,'#c9c3b4',a=300,s=.68)
    if night: w=dusk(-24); HAZE[0]=('#8a6a70',300,.6,.6)
    else: w,*_=skyday(elev=26,rot=-118,cloud=.7,cs=.8,sun=4.6,scol=(1,.85,.62),seed=5.3,cdark='#6a7078')
    h=ladera(.35,8,5,6); z=seat(h); st=rock('#80746a','#b0a594',1.4,.25)
    ax,ay=-2.15,.75; altar(ax,ay,z(ax,ay),st,1); zz=z(ax,ay)+.92; [flame((ax+dx,ay-.05,zz-.05),hh,1,light_=False) for dx,hh in ((-.22,.45),(0,.62),(.22,.48))]; light('POINT',(ax,ay-.3,zz+.5),e=150 if night else 70,col=(1,.55,.2),size=.3); mark('humoA',(ax,ay,zz+.6)); light('AREA',(ax-.8,ay-1,8),(ax,ay,.8),260,(1,.94,.76),1.0); mark('cielo',(ax-2,20,16))
    bx,by=2.15,.75; altar(bx,by,z(bx,by),st,2); z2=z(bx,by)+.90; fruta((bx,by-.05,z2),46,('#d8a02a','#a8382a','#6f8a34','#7a3a6a'),.06,4,(.62,.36,.10)); mark('humoB',(bx,by,z2+.1))
    r=np.random.RandomState(4); V=[];F=[]
    for i in range(150): a=r.normal(0,.5); p=np.array([bx+.45+r.normal(0,.05),by-.1+r.normal(0,.05),z2+.02]); d=np.array([math.sin(a)*.4,r.normal(0,.15),1]); d/=np.linalg.norm(d); i0=len(V); q=np.array([.006,0,0]); V+=[p-q,p+q,p+d*.42]; F.append((i0,i0+1,i0+2))
    mesh('trigo',V,F,simple('#d9b45a',.7),False)
    who('raise',-1.05,.15,-118,z(-1,.1),0,tunic='#d8c49a',belt='#5a3a24',haircol='#4a2e1a',tone='#b07c54',hd=.95) if False else who('bowup',-.95,.05,-108,z(-.95,.05),0,tunic='#d8c49a',aba='#c9b48c',belt='#5a3a24',haircol='#4a2e1a',tone='#b07c54',hd=.95)
    who('guerrero',.95,.0,-62,z(.95,.0),0,tunic='#7a4a34',belt='#2a1a10',haircol='#15100c',tone='#9a6440',hd=.95)
    rebano([(-3.9,-.15,60,1,0),(-4.6,.8,40,1,0),(-3.5,-1.05,95,.85,0),(-5.3,-.1,70,1,1),(-4.9,2.2,30,1,0)],h)
    for i in range(700 if False else 0): pass
    V=[];F=[]; r=np.random.RandomState(6)
    for i in range(1500): x,y=r.uniform(3.3,9.5),r.uniform(1.0,9); zz=z(x,y); hh=r.uniform(.6,.9); a,b=r.normal(0,.08,2); i0=len(V); V+=[(x-.008,y,zz),(x+.008,y,zz),(x+a,y+b,zz+hh),(x+a-.022,y+b,zz+hh-.02),(x+a+.022,y+b,zz+hh-.02),(x+a*1.3,y+b*1.3,zz+hh+.16)]; F+=[(i0,i0+1,i0+2),(i0+3,i0+4,i0+5)]
    mesh('g',V,F,simple('#d4ae58',.7),False); olivo(-7.4,4.6,z(-7.4,4.6),1.1,5); hm=lambda X,Y:-22+fbm(X*.012+4,Y*.012,5,8)**1.4*62*np.clip((Y-90)/80,0,1); grid(-320,320,60,440,360,200,hm,earth('#8a7c50','#a8985f','#66763a',.45,.05))
    light('AREA',(0,-7,3.6),(0,0,.9),130 if night else 240,(1,.88,.72),4)
    cam((0,-8.8,1.6),(0,0,1.36),41,9.2,6.3)
def casco_arca(M,L=15,W=4.2,H=4.6):
    wd=ashlar('#7a5232',2.4,.24,.014,.35,axis='xz',var=.22); V=[];F=[]; nu,nv=90,20
    for i in range(nu):
        t=-1+2*i/(nu-1); w=W*(1-abs(t)**5)**.45+.02; b=.55*abs(t)**4*H
        for j in range(nv): a=math.pi*j/(nv-1); c=math.cos(a); V.append((t*L,w*np.sign(c)*abs(c)**.38,H-(H-b)*math.sin(a)**.45))
    F=[(i*nv+j,(i+1)*nv+j,(i+1)*nv+j+1,i*nv+j+1) for i in range(nu-1) for j in range(nv-1)]; o=mesh('hull',V,F,wd); o.data.transform(M); o.modifiers.new('s','SOLIDIFY').thickness=.12
    def B(c,s,m=None,bv=.03): o=box(c,s,m or wd,bv); o.data.transform(M); return o
    B((0,0,H-.05),(2*L*.93,2*W*.93,.12)); dk=ashlar('#5a3a22',2,.2,.014,.4,axis='xz',var=.2)
    for k in range(3): B((0,-W*1.0,1.35+1.35*k-.02*0),(2*L*.80,.16,.16),dk)
    B((0,0,H+1.0),(2*L*.74,W*1.35,2.1)); 
    for i in range(11): B((-L*.68+L*1.36*i/10,-W*.69,H+1.3),(.62,.10,.62),simple('#1a100a',.9),0); B((-L*.68+L*1.36*i/10,-W*.70,H+.93),(.8,.14,.10),dk)
    for s in (-1,1): o=box((0,s*W*.42,H+2.5),(2*L*.80,W*1.02,.12),ashlar('#6a4a30',.5,.34,.02,.45,axis='xy',var=.25),0); o.data.transform(M@Matrix.Translation((0,s*W*.42,H+2.5))@Matrix.Rotation(-s*.42,4,'X')@Matrix.Translation((0,-s*W*.42,-H-2.5)))
    return wd,dk
def noe3(night=False):
    reset(); HAZE[0]=HZ(night,'#8d99a3','#1b2a4a',190,.62)
    if night: w,*_=skyday(elev=16,rot=-130,cloud=.96,cs=.7,sun=1.6,scol=(.62,.76,1),grad=[(0,'#3a4f78'),(.16,'#1c2b50'),(1,'#060c1c')],ccol='#34466a',cdark='#0a1022',seed=2.7,cloudst=.85)
    else: w,*_=skyday(elev=26,rot=-128,cloud=.95,cs=.7,sun=4.0,scol=(1,.86,.62),grad=[(0,'#b9bfc2'),(.12,'#8a959f'),(.4,'#515d6b'),(1,'#2a333f')],ccol='#8f99a2',cdark='#353d48',seed=2.7,cloudst=.85)
    h=lambda X,Y:(fbm(X*.25+5,Y*.25,3,6)-.5)*.45+(fbm(X*1.5,Y*1.5,7,4)-.5)*.07; grid(-46,46,-9,70,440,400,h,earth('#7d6a48','#a08a5c','#66763a',.42,.7)); z=seat(h); grass(3000,(-13,13,-6,8),h,'#6f7c38',.15,5,col2='#b5a65c')
    M=Matrix.Translation((3.2,13.5,.15))@Matrix.Rotation(math.radians(-8),4,'Z'); wd,dk=casco_arca(M,14.5,4.0,4.5)
    # puerta lateral y rampa
    dx=-2.6; o=box((dx,-4.12,1.75),(2.5,.14,2.7),simple('#120b07',.95),0); o.data.transform(M); [q.data.transform(M) for q in (box((dx-1.35,-4.18,1.75),(.22,.22,2.9),dk,.02),box((dx+1.35,-4.18,1.75),(.22,.22,2.9),dk,.02),box((dx,-4.18,3.2),(2.95,.22,.22),dk,.02))]
    V=[(-1.15,0,0),(1.15,0,0),(1.15,-5.2,-.52),(-1.15,-5.2,-.52)]; o=mesh('rampa',[(a,b,c+.45) for a,b,c in V],[(0,1,2,3)],ashlar('#8a623c',.3,2.2,.02,.45,axis='xy',var=.2),False); o.modifiers.new('s','SOLIDIFY').thickness=.14; o.data.transform(M@Matrix.Translation((dx,-4.1,0))); p=M@Vector((dx,-4.1,1.8)); light('POINT',(p.x,p.y+.9,2.0),e=60,col=(1,.65,.3),size=.3); mark('puerta',tuple(p))
    # animales de dos en dos hacia la puerta
    q=lambda t:(p.x-6.6+6.6*t if False else p.x+(-7.4)*(1-t),p.y-5.2-4.6*(1-t)**1.2)
    fiera('elefante',p.x-1.2,p.y-5.4,z(0,4),-172,.80,.6); fiera('elefante',p.x+.75,p.y-6.6,z(0,3),172,.76,-.6)
    fiera('jirafa',p.x-4.6,p.y-5.6,z(-4,4),118,.74,.6); fiera('jirafa',p.x-6.0,p.y-5.0,z(-5,4),112,.70,-.6)
    fiera('leon',-1.6,.3,z(-1.6,.3),128,1,.7); fiera('leon',-2.9,.75,z(-2.9,.7),120,.92,-.7,melena=False); fiera('camello',2.9,2.2,z(2.9,2.2),-128,.88,.6); fiera('camello',4.4,2.9,z(4.4,2.9),-118,.84,-.6); fiera('ciervo',-3.95,-.35,z(-3.9,-.3),112,1.05,.7); fiera('ciervo',-4.75,.25,z(-4.7,.2),108,.95,-.7); fiera('oso',2.35,-.1,z(2.3,0),-134,.95,.6); fiera('oso',3.75,.35,z(3.7,.3),-126,.9,-.6); rebano([(.35,-.65,175,.95,0),(-.35,-.95,168,.9,0)],h); animal('caballo',5.6,.4,z(5.6,.4),-112,.9,'#6a4426',.6); animal('caballo',6.6,1.0,z(6.6,1),-108,.88,'#3a2a20',-.6)
    who('orator',.95,-.15,28,z(.9,-.1),0,tunic='#d8cbae',aba='#6a5a3a',belt='#4a3020',haircol='#b8b1a5',tone='#a8744c',hd=.95); who('womA',1.65,.75,-160,z(1.6,.7),1,tunic='#b99a7a',veil='#7a4a4a')
    for n,x,y,rz,k in (('walk',-.55,2.6,160,3),('womA',.35,3.1,165,2),('raise',5.0,-.75,-110,6)): who(n,x,y,rz,z(x,y),k)
    for i,(x,y,zz,s,rz) in enumerate(((-3.0,5,4.6,.42,-30),(-1.8,6,5.0,.42,-40),(4.4,5,4.9,.42,40))): paloma((x,y,zz),s,rz,.8)
    if night: torchpole(-.75,.9,z(-.7,.9),1.9,120); torchpole(2.0,1.3,z(2,1.3),1.9,120); light('AREA',(0,-7,4),(0,0,1.2),150,(1,.8,.58),3)
    else: light('AREA',(-2,-7,4),(0,1,1.2),300,(1,.92,.78),4)
    cam((0,-9.6,2.0),(0,0,2.15),38,11,6.3)
def arcoiris3(night=False):
    reset(); HAZE[0]=HZ(night,'#b3c0c6','#1f3050',260,.68)
    if night: w,*_=skyday(elev=8,rot=-150,cloud=.8,cs=.8,sun=2.2,scol=(1,.62,.4),grad=[(0,'#8a5a6a'),(.14,'#40466e'),(.5,'#1a2550'),(1,'#080f26')],ccol='#7a6078',cdark='#1a2240',seed=7.2)
    else: w,*_=skyday(elev=24,rot=-152,cloud=.85,cs=.7,sun=5,scol=(1,.88,.64),grad=[(0,'#c9d3d6'),(.14,'#8fa3b4'),(.5,'#5a7390'),(1,'#33506e')],ccol='#b4bcc4',cdark='#4a5663',seed=7.2)
    h=ladera(.4,10,4.5,7); z=seat(h); st=rock('#80746a','#b0a594',1.4,.25)
    M=Matrix.Translation((11.5,46,-4.6))@Matrix.Rotation(math.radians(-26),4,'Z')@Matrix.Rotation(.05,4,'Y'); casco_arca(M,14.5,4.0,4.5)
    hm=lambda X,Y:-26+fbm(X*.012+7,Y*.012,5,8,True)**1.4*66*np.clip((Y-70)/90,0,1); grid(-340,340,60,460,380,220,hm,rock('#6a6a5a','#a0a088',.04,.14)); grid(-500,500,60,900,2,2,lambda X,Y:X*0-15,water('#4a7a8a' if not night else '#2a3a5a',.06,.3,.4,.2))
    ax,ay=-.55,1.1; altar(ax,ay,z(ax,ay),st,3); zz=z(ax,ay)+.92; [flame((ax+dx,ay-.05,zz-.05),hh,1,light_=False) for dx,hh in ((-.22,.42),(0,.58),(.22,.45))]; light('POINT',(ax,ay-.4,zz+.5),e=120 if night else 45,col=(1,.55,.2),size=.3); mark('humo',(ax,ay,zz+.5))
    for a,b,c in ((-26,60,0),(30,60,0)): mark('arco',(a,b,c))
    who('raise',.65,.45,150,z(.6,.4),0,tunic='#d8cbae',belt='#4a3020',haircol='#b8b1a5',tone='#a8744c',hd=.95)
    for n,x,y,rz,k in (('womkneelb',1.65,.05,160,1),('kneelpray',-1.95,.15,-160,4),('womA',-2.75,.55,-150,3),('raise',2.55,.55,166,6),('womkneelb',3.35,.0,168,2),('manC',-3.6,.05,-146,1),('womA',4.1,.75,172,5)): who(n,x,y,rz,z(x,y),k)
    fiera('ciervo',5.2,2.4,z(5.2,2.4),-60,1,.5); fiera('jirafa',7.2,11,z(7.2,11),-70,.8,.5); fiera('elefante',-7.4,10.5,z(-7.4,10.5),62,.8,.5); rebano([(-4.6,1.6,50,1,0),(-5.3,.9,70,1,0)],h); paloma((-1.9,1.5,2.75),.36,-40,.9); paloma((2.0,2.2,3.1),.32,30,.9)
    light('AREA',(-2,-7,3.6),(0,0,.9),150 if night else 260,(1,.86,.68),4)
    cam((0,-8.6,1.6),(0,0,1.62),40,9.2,6.3)
def babel3(night=False):
    reset(); HAZE[0]=HZ(night,'#d2bfa2','#22335a',330,.7)
    if night: w=dusk(-28); HAZE[0]=('#9a727a',330,.6,.6)
    else: w,*_=skyday(elev=30,rot=-122,cloud=.55,sun=5,scol=(1,.86,.6),seed=4.2)
    h=lambda X,Y:(fbm(X*.25+5,Y*.25,3,6)-.5)*.35+(fbm(X*1.5,Y*1.5,7,4)-.5)*.07; grid(-46,46,-9,40,420,300,h,earth('#a38458','#c9aa78','#7c7a42',.05,.8)); z=seat(h); grid(-420,420,38,620,30,30,lambda X,Y:X*0-.3,earth('#a68a5c','#c9ad7a','#6f7a3c',.35,.03)); br=ashlar('#b0794a',2.2,1.1,.04,.42,var=.18); dk=simple('#2a1a12',.9)
    # torre escalonada redonda, a medio construir
    cx,cy=12,262; H0=0
    for i,(r_,hh) in enumerate(((46,15),(39,14),(32,13),(25.5,12),(19,10))):
        n=int(r_*2.2); pr=[(r_*1.02,0),(r_*1.0,.8),(r_*.965,hh-1.6),(r_*1.0,hh-1.2),(r_*1.0,hh)]
        if i==4: pr=[(r_*1.0,0),(r_*.97,hh*.7)]
        o=lathe(pr+[(.01,pr[-1][1])],(cx,cy,H0),br,120,smooth=False)
        for k in range(n):
            a=math.pi+math.pi*(k+.5)/n; c=(cx+r_*.985*math.cos(a),cy+r_*.985*math.sin(a),H0+hh*.45); o=box((0,0,0),(.62,1.2,hh*.42),dk,0); o.data.transform(Matrix.Translation(c)@Matrix.Rotation(a+math.pi/2,4,'Z')); o=lathe([(.001,0),(.31,0),(.31,.9),(.001,.9)],(0,0,0),dk,16); o.data.transform(Matrix.Translation((c[0],c[1],c[2]+hh*.21))@Matrix.Rotation(a+math.pi/2,4,'Z')@Matrix.Rotation(1.5708,4,'X')@Matrix.Translation((0,0,-.35)))
        H0+=hh
    r=np.random.RandomState(5); wd=simple('#5a4128',.8)
    for k in range(26): a=math.pi+math.pi*r.rand(); hh=r.uniform(1,5.5); o=box((cx+18*math.cos(a),cy+18*math.sin(a),H0-3+hh/2),(3.2,2.4,hh),br,0)
    for a in (3.6,4.3,5.1,5.8): x,y=cx+17*math.cos(a),cy+17*math.sin(a); lathe([(.35,0),(.25,15)],(x,y,H0-4),wd,8); o=box((x+3,y,H0+9.5),(11,.5,.5),wd,0); lathe([(.12,0),(.12,7)],(x+7.5,y,H0+2.6),wd,6); box((x+7.5,y,H0+2),(1.6,1.6,1.4),br,0)
    mark('cima',(cx,cy,H0+4)); cs=[plaster('#c9a878'),plaster('#b8946a')]
    for i in range(70): x,y=r.uniform(-120,130),r.uniform(90,330); s=r.uniform(5,9); (box((x,y,s*.35),(s,s,s*.8),cs[i%2],0,r.uniform(-9,9)) if abs(x-cx)>54 or y<150 else None)
    # obra en primer plano: ladrillos, horno, trabajadores
    lb=plaster('#b0703f'); 
    for bx,by,nx_,nz_ in ((-3.9,.9,6,4),(3.9,1.4,7,5)): [box((bx+.36*i+.10*(j%2),by,z(bx,by)+.10+.19*j),(.33,.24,.16),lb,.012,r.uniform(-3,3)) for j in range(nz_) for i in range(nx_-j)]
    for n,x,y,rz,k in (('pull',-1.55,.35,-70,3),('pull',.35,.2,-76,6),('orator',1.75,.35,-110,2),('orator',2.75,-.05,80,5),('manC',-2.7,-.2,60,7),('raise',4.9,.75,-120,4),('jose',-3.55,-.35,-120,1),('guerrero',-.75,1.7,-60,2),('pull',5.9,1.9,-100,9),('manA',-5.0,.9,66,8)): who('manA' if n=='orator' and k==5 else n,x,y,rz,z(x,y),k)
    o=box((-.55,.2,z(-.5,.2)+.42),(.95,.55,.42),lb,.02); [lathe([(.05,-.42),(.05,.42)],(0,0,0),rock('#5a3d26','#7a5a3a',6,.2),12).data.transform(Matrix.Translation((-.95+.4*i,.2,z(-.5,.2)+.10))@Matrix.Rotation(1.5708,4,'X')) for i in range(3)]; animal('asno',-6.0,2.6,z(-6,2.6),70,.8,'#8a8078',.4,'#2a2420'); fiera('camello',6.9,3.6,z(6.9,3.6),-60,.9,.4)
    for i in range(16): x,y=r.uniform(-16,18),r.uniform(14,30); who(('walk','pull','manA')[i%3],x,y,r.uniform(-90,90),z(x,y),i,lo=True)
    if night: torchpole(-2.0,1.35,z(-2,1.3),1.9,120); torchpole(3.2,.9,z(3.2,.9),1.9,120); light('AREA',(0,-7,3.6),(0,0,.9),130,(1,.8,.58),3)
    else: light('AREA',(0,-7,3.6),(0,0,.9),260,(1,.93,.8),4)
    cam((0,-9.0,1.7),(0,0,2.15),36,9.6,6.3)
def isaac3(night=False):
    reset(); HAZE[0]=HZ(night,'#c3c6c6',a=280,s=.68)
    if night: w=dusk(-24); HAZE[0]=('#8a6a78',280,.6,.6)
    else: w,*_=skyday(elev=28,rot=-120,cloud=.65,cs=.8,sun=4.8,scol=(1,.86,.62),seed=9.1)
    e=earth('#85704e','#b39c70','#6f7a40',.25,.8); h=lambda X,Y:(fbm(X*.3+5,Y*.3,3,6)-.5)*.45+(fbm(X*1.6,Y*1.6,7,5)-.5)*.12-np.clip((Y-4.6)/14,0,1)**.9*15; grid(-46,46,-9,60,460,420,h,e); rk=rock('#7c7468','#b5ab98',1.1,.25); rocks(200,(-9,9,-5,4.6),h,rk,(.04,.36),5); grass(1700,(-10,10,-5,5),h,'#7a8040',.15,5); z=seat(h)
    hm=lambda X,Y:-32+fbm(X*.012+4,Y*.012,5,8,True)**1.4*76*np.clip((Y-70)/90,0,1); grid(-340,340,56,460,380,220,hm,earth('#8a7a54','#a8986a','#66703c',.3,.04))
    st=rock('#80746a','#b0a594',1.4,.25); ax,ay=.75,.75; altar(ax,ay,z(ax,ay),st,5); altar(ax+.62,ay+.1,z(ax,ay),st,6); zz=z(ax,ay)+.90
    who('childsit',ax+.35,ay-.05,-8,zz-.02,0,1.12,tunic='#e4d8bc',haircol='#3a2416',tone='#b07c54',hd=.95)
    e=who('abram',-.85,.30,-6,z(-.85,.3),0,tunic='#d8cbae',aba='#5a4a6a',belt='#4a3020',haircol='#c9c2b6',tone='#a8744c',hd=.95); mark('abram',(-.85,.3,1.6)); light('AREA',(-2.6,-1,8),(-.3,.4,1),330,(1,.94,.78),1.2); mark('cielo',(-9,30,17))
    arbusto(3.45,1.15,z(3.4,1.1),1.1,4,n=14000); arbusto(2.45,.05,z(2.4,0),.62,9,n=7000); arbusto(4.4,1.7,z(4.4,1.7),1.2,6,n=13000); carnero(3.1,.5,z(3.1,.5),-62,None,1.08)
    kn=simple('#b8bdc2',.25,.95); o=box((-.35,-.55,z(-.3,-.5)+.03),(.34,.05,.012),kn,.004); lathe([(.001,0),(.10,0),(.14,.10),(.13,.10),(.09,.02),(.001,.02)],(-1.75,-.15,z(-1.7,-.1)),plaster('#a5633a'),30); flame((-1.75,-.15,z(-1.7,-.1)+.06),.26,8)
    olivo(-5.2,2.6,z(-5.2,2.6),1.1,7); 
    for n,x,y,rz,k in (('manA',-9.5,17,40,3),('walk',-8.4,17.6,30,5)): who(n,x,y,rz,z(x,y),k,lo=True)
    animal('asno',-10.8,17.4,z(-10.8,17.4),60,.9,'#8a8078',.2,'#2a2420')
    light('AREA',(1,-7,3.6),(0,0,.9),130 if night else 240,(1,.88,.72),4)
    cam((.55,-8.2,1.6),(.55,0,1.36),41,8.6,6.3)
def escalera3(night=False):
    reset(); HAZE[0]=HZ(True,n='#22365e',a=260,s=.5)
    w=skynight(moon=(24,-128),mst=.9 if night else 1.5,low='#2c4a7c' if night else '#4a5f94',high='#070e22' if night else '#141c44',stars=1.6,milky=.9,mdir=(.4,.8,.4)); sd=(.16,1,.36); glow(w,sd,'#ffe9b8',22,.28); glow(w,sd,'#ffd890',120,.7)
    e=earth('#6f6248','#a3916a','#5f6a38',.2,.8); h=lambda X,Y:(fbm(X*.3+5,Y*.3,3,6)-.5)*.4+(fbm(X*1.6,Y*1.6,7,5)-.5)*.10; grid(-46,46,-9,70,440,400,h,e); rk=rock('#7c7468','#b5ab98',1.1,.25); rocks(200,(-10,10,-5,9),h,rk,(.04,.4),5); grass(1500,(-10,10,-5,7),h,'#6f7a40',.14,5); z=seat(h); hm=lambda X,Y:-6+fbm(X*.012+4,Y*.012,5,8)**1.4*44*np.clip((Y-60)/80,0,1); grid(-320,320,56,440,340,200,hm,earth('#6a6248','#8a8262','#5a6438',.3,.05))
    # escalera de luz
    HAZE[0]=None; lm,t,n,l=nt('luz'); p=P(n); p.inputs['Base Color'].default_value=lin('#f0dcb0'); p.inputs['Emission Color'].default_value=lin('#ffe6ae'); p.inputs['Emission Strength'].default_value=.20; p.inputs['Roughness'].default_value=.4; N=46; P0=Vector((1.15,2.2,z(1.1,2.2))); D=Vector((.155,.86,.40))
    for i in range(N): c=P0+D*i; ww=2.0+.05*i; box((c.x,c.y,c.z+.0),(ww,.92,.40),lm,.03)
    A=dict(tunic='#fffaf0',aba='#fff6e0',belt='#ffe2a0',haircol='#8a5a30',tone='#e8bc94',hd=.7)
    for i,(k,sx,sube) in enumerate(((2,-.52,1),(4,.55,0),(8,-.50,0),(12,.6,1),(17,-.7,1),(22,.75,0),(28,-.8,1),(34,.8,0))):
        c=P0+D*k; who(('jspeak','womA','raise','jbless','walk')[i%5] if not sube else ('walk','raise')[i%2],c.x+sx,c.y,(180 if sube else 0)+(-12 if sx>0 else 12),c.z+.20,i,**{**A,'veil':'#fff6e0'},lo=i>4)
    for i in (1,6,12): c=P0+D*i; light('POINT',(c.x,c.y-1.0,c.z+2.0),e=60+30*i,col=(1,.9,.68),size=.5)
    mark('cima',tuple(P0+D*40)); mark('base',tuple(P0))
    boulder((-3.05,.55,z(-3,.55)+.10),(.34,.26,.20),rk,3,20,5,.4); e_=acostado('jfold',-2.05,.50,z(-2,.5)+.02,90,0,1,.20,tunic='#c9b48c',belt='#4a3020',haircol='#2a1a10',tone='#a8744c',hd=.95); cl=fabric('#6a3a34'); X0,Y0=-1.55,.50
    o=grid(-.95,.95,-.52,.52,70,50,lambda X,Y:.02+.36*np.exp(-(Y/.30)**4)*(1-.25*(X+.95)/1.9)+.012*np.sin(X*16+Y*5),cl,'manta'); o.data.transform(Matrix.Translation((X0+.05,Y0,z(X0,Y0)+.02))); staff_=lathe([(.016,-.9),(.02,.9)],(0,0,0),rock('#5a3d26','#7a5a3a',6,.2),12); staff_.data.transform(Matrix.Translation((-2.0,-.25,z(-2,-.25)+.05))@Matrix.Rotation(1.5708,4,'Y')); boulder((-3.6,.35,z(-3.6,.3)+.12),(.22,.18,.16),fabric('#8a6a44'),5,0,5,.4)
    light('AREA',(-2,-7,3.6),(-1,0,.6),110 if night else 170,(.78,.86,1),3)
    cam((0,-8.6,1.75),(0,0,1.55),37,9.4,6.3)
