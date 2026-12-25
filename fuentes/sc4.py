from sc3 import *
def scroll(e,w=.34,open_=.30,col='#e6d3a6'):
    """rollo abierto entre las dos manos del actor"""
    ATT[0]=e.get('ii'); c=bpy.data.collections[e['c']]; bpy.context.view_layer.update(); L,R=Vector(c['wrist.L']),Vector(c['wrist.R']); m=(L+R)/2; f=Vector((m.x,m.y,0))-Vector((c['head'][0],c['head'][1],0)); f=Vector((0,-1,0)); p=m+f*.13+Vector((0,0,.05)); pa=plaster(col,.9,.8); wd=simple('#5a3520',.5); M=e.matrix_world@Matrix.Translation(p)@Matrix.Rotation(-.75,4,'X')
    q=grid(-open_/2,open_/2,-w/2,w/2,20,4,lambda X,Y:-.03*np.cos(X/open_*3.1),pa); q.data.transform(M); q.modifiers.new('s','SOLIDIFY').thickness=.003
    for s in (-1,1):
        o=lathe([(.001,-w/2),(.026,-w/2),(.026,w/2),(.001,w/2)],(0,0,0),pa,20); o.data.transform(M@Matrix.Translation((s*open_/2,0,.018))@Matrix.Rotation(1.5708,4,'X')); o=lathe([(.001,-w/2-.06),(.010,-w/2-.06),(.010,w/2+.06),(.001,w/2+.06)],(0,0,0),wd,12); o.data.transform(M@Matrix.Translation((s*open_/2,0,.018))@Matrix.Rotation(1.5708,4,'X'))
    ATT[0]=None
def staff(e,side='R',h=1.75,mat=None):
    c=bpy.data.collections[e['c']]; bpy.context.view_layer.update(); w=e.matrix_world@(Vector(c[f'wrist.{side}'])+Vector((0,-.085,0))); o=lathe([(.015,0),(.017,h*.5),(.020,h*.93),(.028,h*.97),(.012,h)],(w.x,w.y,e.location.z),mat or rock('#5a3d26','#7a5a3a',6,.2),12); return o
def crown(e,col='#d2a138',s=1):
    bpy.context.view_layer.update(); ATT[0]=e.get('ii')
    c=bpy.data.collections[e['c']]; bo=next(o for o in c.objects if '_body' in o.name); P_=np.array([v.co for v in bo.data.vertices]); hp=Vector(c['head']); q=P_[np.linalg.norm(P_-np.array(hp)-np.array([0,0,.09]),axis=1)<.17]; ey=np.array(c['eye']) if 'eye' in c else np.array(hp); cx,cy=(q[:,0].min()+q[:,0].max())/2,(q[:,1].min()+q[:,1].max())/2; tz=q[:,2].max(); z=tz-.085; n=48; V=[];F=[]
    for k in range(n):
        a=2*math.pi*k/n; hh=.045+.035*max(0,math.cos(a*8/2*2)); V+= [(cx+.098*math.cos(a),cy+.115*math.sin(a),z),(cx+.106*math.cos(a),cy+.123*math.sin(a),z+hh)]
    for k in range(n): F.append((2*k,2*((k+1)%n),2*((k+1)%n)+1,2*k+1))
    o=mesh('cr',V,F,simple(col,.28,.95)); o.modifiers.new('s','SOLIDIFY').thickness=.006; o.data.transform(e.matrix_world); ATT[0]=None; return o
def pillar(cx,cy,H,r0,r1,col,layers=4,alpha=1,em=None,tw=1.2,z0=0,sc=1.1):
    """columna de nube o de fuego"""
    for L in range(layers):
        k=.55+.5*L/ max(1,layers-1)*1.25; V=[];F=[];nz,na=110,90
        for i in range(nz):
            t=i/(nz-1); r=(r0+(r1-r0)*t**1.6)*k
            for j in range(na): a=2*math.pi*j/na; q=1+.42*mn.fractal(Vector((math.cos(a)*1.5,math.sin(a)*1.5,t*6+L*7)),1,2,5); V.append((cx+r*q*math.cos(a)+.4*r0*math.sin(t*5),cy+r*q*math.sin(a),z0+H*t))
        for i in range(nz-1):
            for j in range(na): F.append((i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j))
        m,t_,n,l=nt('pil'); p=P(n); p.inputs['Base Color'].default_value=lin(col); p.inputs['Roughness'].default_value=1; p.inputs['Specular IOR Level'].default_value=0
        if em: p.inputs['Emission Color'].default_value=lin(em[0]); p.inputs['Emission Strength'].default_value=em[1]
        g=n.new('ShaderNodeTexCoord').outputs['Object']; r=ramp(n,l,noise(n,l,sc/max(r0,.3),10,.62,g,tw).outputs[0],[(.30,.0),(.66,1.)]); lw=n.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.4; iv=n.new('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1; l.new(lw.outputs[1],iv.inputs[1]); pw=n.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=1.6; l.new(iv.outputs[0],pw.inputs[0]); m1=n.new('ShaderNodeMath'); m1.operation='MULTIPLY'; l.new(r.outputs[0],m1.inputs[0]); l.new(pw.outputs[0],m1.inputs[1]); m2=n.new('ShaderNodeMath'); m2.operation='MULTIPLY'; m2.use_clamp=True; m2.inputs[1].default_value=alpha*(1.2-.22*L); l.new(m1.outputs[0],m2.inputs[0]); l.new(m2.outputs[0],p.inputs['Alpha']); o=mesh('pil',V,F,m); o.visible_shadow=False
def coast(night,rot=-120,elev=16,seed=1.5,grad=None):
    if night: w=skynight(moon=(32,-130),mst=1.1,low='#2c4a7c',high='#070e22',stars=1.2); moon(w,(-.12,1,.125),.99976,5); glow(w,(-.12,1,.125),'#8fb0e8',240,.6); light('AREA',(-19,160,20),(0,0,0),2600,(.75,.86,1),9); mark('luna',(-120,1000,125))
    else: w,*_=skyday(elev=elev,rot=rot,st=.12,cloud=.55,sun=4.6,scol=(1,.82,.58),seed=seed)
    return w
def sand(h=None,y1=7.2,col=('#b08d62','#d6b98c')):
    h=h or (lambda X,Y:(fbm(X*.3,Y*.3,3,6)-.5)*.35+(fbm(X*2.2,Y*2.2,5,4)-.5)*.05-np.clip((Y-1.5)/6,0,2)**1.4*.75); grid(-34,34,-9,16,560,380,h,earth(*col,'#8d7a50',.0,.9)); return h
def sea(z=-.42,y0=3,night=False,col='#1c5a66'):
    m=water(col if not night else '#0b2438',.07,1.1,.5,.16,(1,2.2,1)); f=lambda X,Y:z+(fbm(X*.35,Y*.8,4,5)-.5)*.30*np.clip((Y-y0)/6,.12,1); grid(-60,60,y0,70,520,420,f,m); mesh('fs',[(-5000,68,z-.05),(5000,68,z-.05),(5000,8000,z-.05),(-5000,8000,z-.05)],[(0,1,2,3)],m,False)
    fo=simple('#f3f5f2',.7); 
def maria(night=False):
    reset(); HAZE[0]=('#a9c0d2' if not night else '#1a2c50',420,.6,.75 if not night else .5); coast(night,-128,20,2.2); h=sand(); sea(-.42,2.8,night)
    hm=lambda X,Y:-14+fbm(X*.007+1,Y*.007,5,8,True)**2*70*np.clip((Y-420)/160,0,1); grid(-700,700,420,900,320,120,hm,rock('#7a5e4c','#a8876a',.03,.1))
    rocks(70,(-9,9,-5,2.5),h,rock(),(.03,.24),5); z=seat(h); sk=simple('#e2c79a',.6); wd=simple('#7a4326',.5); gd=simple('#d6a83e',.3,.9)
    def D(x,y,r,k,**q):
        e=who('dance',x,y,r,z(x,y),k,**q); ATT[0]=e['ii']; c=bpy.data.collections[e['c']]; bpy.context.view_layer.update()
        p=e.matrix_world@(Vector(c['wrist.L'])+Vector((.02,-.05,.13))); M=Matrix.Translation(p)@Matrix.Rotation(math.radians(r),4,'Z')@Matrix.Rotation(1.25,4,'X'); o=lathe([(.001,0),(.135,0)],(0,0,0),sk,36); o.data.transform(M); o=lathe([(.135,-.028),(.142,-.028),(.142,.028),(.135,.028)],(0,0,0),wd,36); o.data.transform(M)
        for i in range(8): a=i*.785; o=lathe([(.001,-.004),(.018,-.002),(.018,.002),(.001,.004)],(0,0,0),gd,12); o.data.transform(M@Matrix.Translation((.146*math.cos(a),.146*math.sin(a),0))@Matrix.Rotation(1.57,4,'X'))
        ATT[0]=None
    for i,(x,y,r) in enumerate([(-.55,-.75,18),(-1.75,.15,-30),(.75,.25,40),(1.95,-.5,-20),(-2.95,-.55,35),(3.1,.35,15)]): D(x,y,r,i,tunic=['#e9dcc0','#c98f6a','#8fa6a0','#d9b55e','#b98aa0','#cdbf9f'][i],veil=['#a23b36','#d8c9a8','#7a3b52','#3f6474','#d8a93f','#5b7a4a'][i],belt=['#d2a138','#4a3020','#c96a3a'][i%3])
    m=who('raise',4.35,-.45,-48,z(4.35,-.45),0,tunic='#d5c8ab',aba='#6d3a2a',haircol='#a9a196',hd=.9)
    for n,x,y,r,k in [('raise',-4.2,.35,50,4),('womA',-3.75,1.6,40,3),('raise',2.6,1.9,-20,7),('manC',1.3,2.4,-10,2),('womA',-.6,2.2,5,1),('raise',-1.9,2.3,20,9),('childA',-.05,.75,0,5),('childB',4.95,.9,-40,2)]: who(n,x,y,r,z(x,y),k)
    if night: torchpole(-2.35,-1.5,z(-2.35,-1.5),1.8,110); torchpole(3.75,-1.5,z(3.75,-1.5),1.8,110)
    cam((0,-10,1.55),(0,0,1.45),44,9.6,6.3)
def pacto(night=False):
    reset(); HAZE[0]=('#b5b0ac' if not night else '#241f2c',420,.6,.65 if not night else .45)
    if night: skynight(moon=(34,-130),mst=.95,low='#2b3f68',high='#080c1c')
    else: skyday(elev=30,rot=-122,st=.12,cloud=.75,sun=4.6,scol=(1,.86,.64),seed=3.7)
    e=earth('#8a6a4a','#b8956c','#6d6440',.0,.8); h=lambda X,Y:(fbm(X*.18+2,Y*.18,3,6)-.5)*.8+(fbm(X*1.4,Y*1.4,7,5)-.5)*.13; grid(-40,40,-9,90,480,460,h,e); rk=rock('#7a5a44','#a8825f',1.1,.2); rocks(260,(-10,10,-5,14),h,rk,(.03,.3),5)
    r2=rock('#5d4334','#8f6b50',.035,.12); hs=lambda X,Y:-6+62*np.exp(-(((X-14)/115)**2+((Y-330)/90)**2)*1.15)*(.55+.75*fbm(X*.014,Y*.014,8,9,True))+(fbm(X*.05,Y*.05,3,6,True)-.5)*16*np.clip((Y-110)/60,0,1); grid(-330,360,90,520,560,360,hs,r2)
    # nube y fuego sobre la cumbre
    HAZE[0]=None; light('POINT',(14,285,56),e=420000 if night else 260000,col=(1,.5,.18),size=6); mark('cumbre',(14,320,48))
    z=seat(h); al=ashlar('#9a8468',.42,.24,.03,.35,var=.2); box((-.2,1.2,z(-.2,1.2)+.5),(1.9,1.25,1.05),al,.05); 
    for i in range(12): x=-5.6+i*1.02; y=3.5+.9*math.sin(i*.55)*0+.12*(i-5.5)**2*.35; boulder((x,y,z(x,y)+.62),(.23,.20,.82),rk,i+3,i*31,4,.45)
    for a in range(9): q=lathe([(.05,-.6),(.045,.6)],(0,0,0),simple('#3a2618',.9),8); q.data.transform(Matrix.Translation((-.2+(a%3-1)*.34,1.2,z(-.2,1.2)+1.07+.05*(a//3)))@Matrix.Rotation(a*.9,4,'Z')@Matrix.Rotation(1.5708,4,'X'))
    flame((-.2,1.15,z(-.2,1.2)+1.1),.75,150 if night else 60); mark('humo',(-.2,1.2,z(-.2,1.2)+1.9))
    e=who('reader',-1.75,-.25,42,z(-1.75,-.25),0,tunic='#d8cbae',aba='#6d3a2a',haircol='#b5aea3',tone='#9a6846',hd=.9); scroll(e)
    for n,x,y,r,k in [('raise',1.55,-.3,-62,3),('womA',2.35,.35,-60,1),('manC',3.05,-.35,-72,6),('kneelpray',2.2,-1.15,-75,8),('raise',3.85,.4,-68,9),('manB',4.55,-.3,-78,5),('womA',-3.35,.25,55,4),('raise',-4.1,-.35,62,7),('bow',-2.9,-1.2,70,2),('manA',5.2,.6,-75,2)]: who(n,x,y,r,z(x,y),k)
    cam((-.05,-10.2,1.65),(0,0,1.95),42,9.8,6.3)
def linen(x0,y0,x1,y1,h,m,n=None,z=0):
    L=math.hypot(x1-x0,y1-y0); k=int(L*26); t=np.linspace(0,1,k); s=np.linspace(0,1,14); d=np.array([x1-x0,y1-y0])/L; nn=np.array([-d[1],d[0]]); V=[];F=[]
    for i,a in enumerate(t):
        for b in s: w=.055*math.sin(a*L*7.5+math.sin(b*3)*.6)*(1.15-.6*b)+.02*math.sin(a*L*2.1); p=np.array([x0,y0])+d*a*L+nn*w; V.append((p[0],p[1],z+.05+(h-.05)*b-(.05*math.sin(a*L/1.5*math.pi)**2 if b==1 else 0)))
    for i in range(k-1):
        for j in range(13): F.append((i*14+j,(i+1)*14+j,(i+1)*14+j+1,i*14+j+1))
    return mesh('li',V,F,m)
def tabernaculo(night=False):
    reset(); HAZE[0]=('#c6b8a4' if not night else '#22304e',380,.65,.75 if not night else .5)
    if night: w=skynight(moon=(34,-140),mst=.5,low='#25406e',high='#060b1c',stars=1.3)
    else: w,*_=skyday(elev=34,rot=-125,st=.12,cloud=.3,sun=4.8,scol=(1,.88,.68),seed=1.1)
    e=earth('#a58258','#cfae7e','#8d7a50',.0,.7); h=lambda X,Y:(fbm(X*.25+2,Y*.25,3,6)-.5)*.22+(fbm(X*1.8,Y*1.8,7,4)-.5)*.05; grid(-60,60,-9,130,460,460,h,e)
    hm=lambda X,Y:-8+fbm(X*.008,Y*.008,12,8,True)**2*62*np.clip((Y-140)/140,0,1); grid(-420,420,130,640,360,240,hm,rock('#7a5642','#b08a68',.05,.1))
    li=fabric('#ece5d4',weave=.4); br=simple('#a86a30',.35,.9); sv=simple('#c9ccd2',.3,.95); gd=simple('#d2a138',.3,.9)
    # atrio: 5 codos de alto (2.3 m); lado este abierto hacia la cámara
    for (a,b,c,d) in ((-9,4,-9,27),(9,4,9,27),(-9,27,9,27),(-9,4,-3.6,4),(3.6,4,9,4)):
        linen(a,b,c,d,2.3,li); L=math.hypot(c-a,d-b); n=int(L/2.2)+1
        for i in range(n+1): t=i/n; x,y=a+(c-a)*t,b+(d-b)*t; lathe([(.13,0),(.13,.12),(.055,.14),(.05,2.35),(.08,2.38),(.08,2.46),(.02,2.5)],(x,y,0),br,14); lathe([(.06,2.25),(.06,2.34)],(x,y,0),sv,14)
    # santuario
    gt=fabric('#5a4030'); rm=fabric('#7d2f28'); X,Y0,Y1,H=2.35,15.5,26,4.2
    def top(m,dx,dz): V=[(-X-dx-1.3,Y0,1.0),(-X-dx,Y0,H+dz),(X+dx,Y0,H+dz),(X+dx+1.3,Y0,1.0)]; V=V+[(a,Y1,c) for a,b,c in V]; o=mesh('tp',V,[(0,1,5,4),(1,2,6,5),(2,3,7,6)],m,False); o.modifiers.new('s','SOLIDIFY').thickness=.06
    top(gt,.12,.12); top(rm,.0,.0); box((-X+.1,(Y0+Y1)/2,H/2),(.12,Y1-Y0,H),gd,.0); box((X-.1,(Y0+Y1)/2,H/2),(.12,Y1-Y0,H),gd,.0)
    vm,t_,n_,l_=nt('velo'); p=P(n_); tc=n_.new('ShaderNodeTexCoord').outputs['Object']; sx=n_.new('ShaderNodeSeparateXYZ'); l_.new(tc,sx.inputs[0]); mu=n_.new('ShaderNodeMath'); mu.operation='FRACT'; md=n_.new('ShaderNodeMath'); md.operation='MULTIPLY'; md.inputs[1].default_value=1.05; l_.new(sx.outputs[0],md.inputs[0]); l_.new(md.outputs[0],mu.inputs[0]); r=ramp(n_,l_,mu.outputs[0],[(0,'#2b4a8a'),(.33,'#6a2a6e'),(.66,'#a02c34'),(.94,'#d9b04a')]); r.color_ramp.interpolation='CONSTANT'; l_.new(r.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.8
    linen(-X+.15,Y0+.15,X-.15,Y0+.15,H-.1,vm); [lathe([(.16,0),(.16,.2),(.09,.22),(.085,H-.2),(.14,H-.1),(.14,H)],(x,Y0-.05,0),gd,18) for x in np.linspace(-X+.1,X-.1,5)]
    # altar de bronce y fuente
    box((0,8.2,.72),(2.2,2.2,1.35),br,.04); [box((a*1.02,8.2+b*1.02,1.5),(.2,.2,.32),br,.04) for a in(-1,1) for b in(-1,1)]; [lathe([(.04,-1.6),(.04,1.6)],(0,0,0),br,12).data.transform(Matrix.Translation((s*1.22,8.2,.75))@Matrix.Rotation(1.5708,4,'X')) for s in (-1,1)]; flame((0,8.2,1.42),.95,260 if night else 90); mark('humo',(0,8.2,2.2)); lathe([(.35,0),(.3,.1),(.12,.3),(.12,.7),(.55,1.0),(.62,1.05),(.5,1.0),(.001,.95)],(2.4,12.2,0),br,36)
    HAZE[0]=None
    if night: pillar(0,20,30,1.7,4.6,'#ff9a4a',4,.9,('#ff5a12',1.5),z0=H-.3); light('POINT',(0,19,9),e=5200,col=(1,.55,.22),size=2); light('POINT',(0,12.5,7),e=900,col=(1,.6,.28),size=1.5)
    else: pillar(0,20,30,1.9,5.6,'#fbf7ee',5,1.0,('#fff4e0',.35),z0=H-.4)
    mark('columna',(0,20,8)); mark('cima',(0,20,16))
    for n,x,y,r,k,q in [('raise',-1.55,1.2,155,0,dict(tunic='#f0eadb',aba='#2f4f8a',belt='#a02c34',haircol='#8f887c')),('kneelpray',1.45,1.0,-160,1,{}),('bow',-3.3,.7,160,2,{}),('raise',3.1,1.5,-155,3,{}),('womkneel',-4.6,1.6,150,4,{}),('womA',4.55,1.0,-140,5,{}),('bow',2.35,-.4,-150,6,{}),('childB',5.15,.65,-150,7,{}),('raise',-5.5,.7,145,8,{}),('publican',-2.3,2.6,170,9,{}),('manC',1.7,6.3,175,3,dict(tunic='#efe9da',aba='#efe9da')),('publican',-1.9,8.4,95,1,dict(tunic='#efe9da',belt='#a02c34'))]: who(n,x,y,r,0,k,**q)
    if night: light('AREA',(-3,-7,5),(0,2,1),240,(.6,.74,1),4)
    cam((-.2,-9.6,2.1),(0,4,2.5),32,12,8)
def esdras(night=False):
    reset(); HAZE[0]=('#b8c6d6' if not night else '#1a2a4e',260,.55,.7 if not night else .5)
    if night: skynight(moon=(44,-130),mst=1.3,low='#2a4877',high='#070e22')
    else: skyday(elev=26,rot=-126,st=.12,cloud=.42,sun=5,scol=(1,.84,.6),seed=5.5)
    fl=ashlar('#b89f76',1.1,.8,.02,.45,axis='xy',var=.14); grid(-24,24,-9,40,420,420,lambda X,Y:(fbm(X*1.1,Y*1.1,5,5)-.5)*.06,fl); wl=ashlar('#c6ac80',1.5,.62,.016,.5,var=.14)
    # Puerta de las Aguas
    for s in (-1,1): box((s*11.4,11,3.6),(17,2.2,7.2),wl,.05); box((s*4.1,10.4,4.8),(3.6,3.4,9.6),wl,.06); [box((s*4.1+x,8.95,9.9),(.8,.5,.75),wl,.04) for x in (-1.3,0,1.3)]; [box((s*(7+i*1.6),10.1,7.5),(.85,.5,.75),wl,.04) for i in range(9)]
    box((0,11,6.4),(4.8,2.2,2.6),wl,.05); wdm=ashlar('#5a3a22',.3,9,.012,.4,var=.12); box((0,12.0,2.55),(4.7,.2,5.1),wdm,.02)
    # púlpito de madera
    wd=ashlar('#8a5f38',3,.16,.010,.45,var=.16); wt=ashlar('#94683e',.2,4,.010,.45,axis='xy',var=.14); box((0,2.2,.62),(4.6,2.0,1.24),wd,.02); box((0,2.2,1.28),(4.9,2.2,.09),wt,.015); [box((2.75+.35*i,2.2,.62-.31*i+.0),(.36,1.2,1.24-.31*i*1.0 if i<4 else .2),wd,.015) for i in range(0)]; [box((x,1.15,1.65),(.08,.08,.75),wd,.01) for x in (-2.4,-1.3,1.3,2.4)]; box((-1.85,1.15,2.0),(1.15,.09,.08),wd,.01); box((1.85,1.15,2.0),(1.15,.09,.08),wd,.01)
    e=who('reader',0,1.75,0,1.325,0,tunic='#efe7d4',aba='#39507a',belt='#7a2f3a',haircol='#c4beb2',hd=.9); scroll(e,.42,.44)
    for n,x,k,r in [('manC',-1.05,2,18),('manB',1.0,5,-16),('publican',-1.85,7,24),('orator',1.9,6,-24)]: who(n if n!='orator' else 'manA',x,2.3,r,1.325,k)
    i=0; L=[('raise',-1.6,-1.0,150),('womA',-2.6,-.35,140),('bow',-.55,-.9,172),('raise',-3.7,-.9,130),('manB',-4.5,.1,115),('kneelpray',.75,-.75,-168),('raise',1.75,-1.05,-150),('womkneel',2.75,-.35,-140),('raise',3.65,-.95,-128),('womA',4.55,.05,-115),('childB',-2.05,.35,150),('childA',2.05,.35,-150),('raise',-3.35,1.1,115),('womA',3.4,1.15,-115),('manC',5.2,1.3,-105),('raise',-5.3,1.3,105),('bow',-1.45,.55,165),('womkneel',1.35,.55,-165)]
    for i,(n,x,y,r) in enumerate(L): who(n,x,y,r,0,i)
    if night: torchpole(-3.1,3.0,0,2.6,170); torchpole(3.1,3.0,0,2.6,170); light('AREA',(0,-6,4),(0,1,1.6),110,(1,.74,.46),3)
    cam((0,-9.6,1.85),(0,1,1.95),44,11,6.3)
def danielora(night=False):
    reset(); HAZE[0]=None
    if night: skynight(moon=(24,28),mst=1.7,low='#2c4a7c',high='#070e22')
    else: skyday(elev=17,rot=32,st=.14,cloud=.4,sun=6.5,scol=(1,.72,.42),seed=2.2)
    pl=plaster('#b98f62'); br=ashlar('#b98a5c',.42,.14,.012,.5,var=.14); fl=ashlar('#a8825a',.7,.7,.012,.5,axis='xy',var=.12); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.4; grid(-9,9,-9,6,2,2,lambda X,Y:X*0,fl)
    # pared con ventanas abiertas hacia Jerusalén
    y=3.2; W=[(-.2,1.5),(3.1,1.5)]; edges=[-8,-.95,.55,2.35,3.85,8]
    for a,b in ((-8,-.95),(.55,2.35),(3.85,8)): box(((a+b)/2,y,2.1),(b-a,.5,4.2),br,.02)
    for a,b in ((-.95,.55),(2.35,3.85)): box(((a+b)/2,y,.42),(b-a,.5,.84),br,.02); box(((a+b)/2,y,3.65),(b-a,.5,1.1),br,.02); box(((a+b)/2,y-.05,.88),(b-a+.2,.7,.09),pl,.02); sh=ashlar('#5a3820',.14,9,.01,.4); q=box((a-.33,y-.45,1.98),(.7,.05,2.1),sh,.01); 
    bl=egmat([(0,'#7a5030'),(.02,'#274a78'),(.20,'#d0a040'),(.215,'#b98a5c'),(.86,'#d0a040'),(.875,'#274a78'),(.93,'#d0a040')],'#b98a5c',4.2); box((-6.2,1,2.1),(.5,9,4.2),bl,.02); box((6.6,1,2.1),(.5,9,4.2),bl,.02); cm=ashlar('#5a3a24',.34,9,.03,.35,axis='xy'); box((0,-1,4.35),(14,10,.3),cm,.02)
    hm=lambda X,Y:-22+fbm(X*.01,Y*.01,12,7)*22; HAZE[0]=('#e8b888' if not night else '#22365e',300,.75,.7 if not night else .5); grid(-300,300,8,600,120,160,hm,earth('#8f7a50','#b89f6e','#6a6f3a',.4,.05)); r=np.random.RandomState(2); cs=[plaster('#c9a272'),plaster('#b58a5c')]; [box((x,yy,-8+hh/2),(s,s,hh),cs[i%2],0) for i in range(70) for x,yy,s,hh in [(r.uniform(-60,60),r.uniform(40,120),r.uniform(4,8),r.uniform(4,12))]]; [box((14,150,-10+7*k+3.5),(46-8*k,46-8*k,7),cs[0],.1) for k in range(5)]; HAZE[0]=None
    rg=fabric('#7a2f36','#c9a24c',5,weave=1); box((-.55,.55,.012),(3.0,1.9,.02),rg,.005)
    who('kneelpray',-.75,.6,105,.02,0,tunic='#dcd0b4',aba='#3a4a7a',belt='#c9a24c',haircol='#8a8378',hd=.9)
    # Gabriel: varón de luz
    m=who('jspeak',2.05,.85,-62,.0,0,tunic='#fffaf0',aba='#fff6e2',belt='#e2b64a',haircol='#8a5a2c',tone='#c79a70',hd=.8)
    for o in bpy.data.collections[m['c']].objects:
        if o.name.split('.')[0].endswith(('tunic','aba')): p=P(o.data.materials[0].node_tree.nodes); p.inputs['Emission Color'].default_value=lin('#ffe6b0'); p.inputs['Emission Strength'].default_value=.10 if not night else .16
    light('POINT',(2.0,.55,1.5),e=32,col=(1,.86,.6),size=.5); light('AREA',(2.6,1.8,3.2),(1.6,.3,.8),70,(1,.88,.64),1.2); mark('angel',(2.05,.85,1.2))
    # mesa con rollos y lámpara
    wd=ashlar('#6a4428',2,.2,.01,.5); box((-3.6,1.7,.72),(1.7,.8,.07),wd,.015); [box((-3.6+a*.75,1.7+b*.32,.35),(.07,.07,.7),wd,.01) for a in(-1,1) for b in(-1,1)]; pa=plaster('#e0cb9c',.9)
    for i in range(5): q=lathe([(.001,-.2),(.035,-.2),(.035,.2),(.001,.2)],(0,0,0),pa,18); q.data.transform(Matrix.Translation((-3.95+i*.17,1.72+.05*(i%2),.80+.06*(i==2)))@Matrix.Rotation(.2*i,4,'Z')@Matrix.Rotation(1.5708,4,'X'))
    lampobj((-3.05,1.55,.76),1.7,True,34 if night else 12); lathe([(.05,0),(.12,.05),(.16,.2),(.13,.36),(.06,.44),(.07,.5),(.05,.5)],(-4.6,1.0,0),plaster('#a5623a'),32)
    light('AREA',(-1,-6.5,3.4),(-.3,1,1),75 if night else 120,(.75,.84,1) if night else (1,.9,.78),4)
    cam((-.1,-7.4,1.5),(-.05,0,1.42),40,7.4,6.3)
def goldactor(n,M,s=1):
    e=actor(n,(0,0,0),0,1,hd=.02); g=simple('#d6a63c',.24,.96)
    for o in bpy.data.collections[e['c']].objects: o.data.materials.clear(); o.data.materials.append(g)
    e.matrix_world=M@Matrix.Scale(s,4); return e
def arkmodel(c,rz=0,s=1):
    g=simple('#d6a63c',.24,.96); M=Matrix.Translation(c)@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Scale(s,4); B=[]
    def b(p,q,bv=.012): o=box(p,q,g,bv); o.data.transform(M); return o
    b((0,0,.42),(1.12,.68,.62)); b((0,0,.10),(1.2,.76,.07)); b((0,0,.74),(1.22,.78,.06)); b((0,0,.79),(1.12,.68,.05))
    for x in np.linspace(-.42,.42,5): b((x,-.345,.42),(.03,.02,.5),.005)
    for y in (-.40,.40): o=lathe([(.028,-1.35),(.028,1.35)],(0,0,0),g,16); o.data.transform(M@Matrix.Translation((0,y,.22))@Matrix.Rotation(1.5708,4,'Y'))
    for sx in (-1,1):
        goldactor('bow',M@Matrix.Translation((sx*.40,0,.815))@Matrix.Rotation(math.radians(-90*sx),4,'Z'),.40)
        for sy in (-1,1):
            V=[];F=[]
            for k in range(9):
                t=k/8; a=.25+1.0*t; L=.50-.20*t; i=len(V); p0=np.array([sx*(.36-.03*t),sy*.05,1.10+.03*t]); d=np.array([-sx*math.cos(a)*.95,sy*.22,math.sin(a)*.75]); u=np.array([-sx*math.sin(a)*-.9,0,math.cos(a)])*.045; V+=[p0-u*.5,p0+u*.5,p0+d*L*.8+u,p0+d*L,p0+d*L*.8-u]; F.append((i,i+1,i+2,i+3,i+4))
            o=mesh('w',V,F,g,False); o.data.transform(M); o.modifiers.new('s','SOLIDIFY').thickness=.008
def pactodavid(night=False):
    reset(); HAZE[0]=None
    if night: skynight(mst=0,low='#24406e',high='#070e22')
    else: skyday(elev=40,rot=-120,st=.10,cloud=.2,sun=0)
    fl=fabric('#8a5a3a','#5a3024',7); grid(-9,9,-9,7,2,2,lambda X,Y:X*0,earth('#a58258','#c9a878','#8d7a50',0,1)); box((0,1,.012),(7.5,6.5,.02),fabric('#6d2a30'),.004); box((0,1,.02),(6.9,5.9,.02),fabric('#a5753f'),.004); box((0,1,.028),(6.5,5.5,.02),fabric('#6d2a30'),.004)
    li=fabric('#d9c8a4',weave=.5); bl=fabric('#2f4778',weave=.6); pu=fabric('#5c2a62',weave=.6); rd=fabric('#6d2a30',weave=.6)
    for x0,x1,m in ((-7,-4.2,li),(-4.2,-2.4,bl),(-2.4,-.9,li),(-.9,.9,pu),(.9,2.4,li),(2.4,4.2,rd),(4.2,7,li)): linen(x0,4.6,x1+.05,4.6,4.4,m)
    linen(-6.2,-3,-6.2,4.6,4.4,li); linen(6.2,4.6,6.2,-3,4.4,li)
    gt=fabric('#8a6a48'); f=lambda X,Y:4.55-.16*np.sin(X*1.0)**2-.12*np.sin(Y*.9)**2; grid(-7,7,-6,5,80,70,f,gt); gd=simple('#d2a138',.3,.9); [lathe([(.14,0),(.14,.12),(.07,.15),(.06,4.2),(.11,4.3),(.11,4.45)],(x,4.2,0),gd,20) for x in (-4.2,-.95,.95,4.2)]
    box((.9,2.2,.10),(2.6,1.6,.16),ashlar('#c9b086',.9,.5),.02); arkmodel((.9,2.2,.18),0,1.15); light('POINT',(.9,1.7,2.15),e=60,col=(1,.85,.6),size=.35); light('AREA',(.9,2.6,3.9),(.9,2.0,.6),110,(1,.86,.6),1.0); mark('arca',(.9,2.2,1.45))
    e=who('job',-1.25,.15,128,.03,0,tunic='#d8c49a',aba='#5a2a5e',belt='#c9a24c',haircol='#5a2f18',tone='#b07c52',hd=1); crown(e)
    for x,y in ((-2.65,2.9),(4.0,2.4)):
        lathe([(.2,0),(.16,.05),(.03,.12),(.025,1.35),(.05,1.4),(.12,1.45)],(x,y,.03),gd,24); lampobj((x,y,1.47),1.8,True,60 if night else 45,gd,20)
    q=box((-2.9,.75,.45),(.05,.05,.05),gd,.01) if False else None
    # arpa apoyada
    wd=simple('#7a4a26',.4); T=[(-3.35,1.3,.05),(-3.2,1.3,.55),(-3.3,1.3,1.05),(-3.05,1.3,1.18),(-2.65,1.3,.85),(-2.8,1.3,.45),(-3.35,1.3,.05)]
    cu=bpy.data.curves.new('h','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.035; sp=cu.splines.new('NURBS'); sp.points.add(len(T)-1); [setattr(sp.points[i],'co',(*t,1)) for i,t in enumerate(T)]; sp.use_endpoint_u=True; cu.materials.append(wd); link(bpy.data.objects.new('h',cu)); [lathe([(.004,0),(.004,.72-.07*i)],(-3.15+.07*i,1.3,.42-.0*i),simple('#e6d8b0',.4),6) for i in range(6)]
    light('AREA',(-2.5,-6,3.6),(-.3,.8,.9),70 if night else 150,(1,.78,.52),3)
    if not night: light('AREA',(-5.5,-5,4.2),(0,2,1),260,(1,.93,.82),3)
    cam((0,-7.6,1.55),(0,0,1.42),40,7.8,6.3)
