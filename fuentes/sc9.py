from sc8 import *
def barca(x,y,rz,s=.52,night=False,z=0,vela=True):
    """barca de pesca de Galilea: usa el casco grande a escala y mantiene la gente a tamaño real"""
    n0=set(bpy.context.scene.objects); M=barco(x,y,rz,s,night,z)
    if not vela:
        for o in list(bpy.context.scene.objects):
            if o not in n0 and o.name.split('.')[0]=='sail': bpy.data.objects.remove(o)
    return M
def ramos3(night=False):
    reset(); HAZE[0]=HZ(night,'#c3cdd6',a=360,s=.66)
    if night: w=dusk(-50)
    else: w,*_=skyday(elev=42,rot=-124,st=.12,cloud=.42,sun=5.2,scol=(1,.89,.68),seed=8.8)
    h=lambda X,Y:(fbm(X*.3+5,Y*.3,3,6)-.5)*.22*np.clip(abs(X)*.0+np.clip(Y-3.2,0,1),0,1)+(fbm(X*1.5,Y*1.5,7,4)-.5)*.05; grid(-34,34,-9,60,420,380,h,earth('#a58a60','#c4a878','#7c7a42',.12,.7)); z=seat(h); jeru(night,44,150,-80,80,-6,150,3); rocks(90,(-10,10,3,8),h,rock(),(.03,.3),5); grass(1500,(-13,13,3.6,11),h,'#7a7f40',.17,5)
    sv=[fabric(c) for c in ('#8a3a34','#3f5f7a','#c9a45c','#6a7a4a','#7a4a6a','#d8c9a8')]; r=np.random.RandomState(7)
    for i in range(13):
        x,y=-4.6+.72*i+r.uniform(-.1,.1),r.uniform(-.75,.35); a=r.uniform(-.5,.5); o=grid(-.55,.55,-.38,.38,34,24,lambda X,Y:.03+.018*np.sin(X*9+i)+.014*np.sin(Y*13+X*5),sv[i%6],'manto'); o.data.transform(Matrix.Translation((x,y,z(x,y)+.01))@Matrix.Rotation(a,4,'Z'))
    def rama(M,m=[None]):
        V=[];F=[]
        for k in range(26):
            t=k/25; p=np.array([0,-.28*t*t,.95*t]); 
            for a in (-1,1): L=.34*math.sin(.35+2.5*t)+.05; d=np.array([a*.85,-.15,.55]); i=len(V); V+=[p,p+d*L*.5+[0,0,.02],p+d*L,p+d*L*.5-[0,0,.02]]; F.append((i,i+1,i+2,i+3))
        mt=leafm; o=mesh('fr',V,F,mt,False); o.data.transform(M); return o
    leafm=simple('#6f8a34',.55)
    def con(e,lado='R'):
        bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; ATT[0]=e['ii']; w=e.matrix_world@(Vector(c['wrist.'+lado])+Vector((0,-.05,.07))); o=rama(Matrix.Translation(w)@Matrix.Rotation(r.uniform(-.5,.5),4,'Z')@Matrix.Rotation(r.uniform(-.25,.35),4,'Y')); o.name='palma'; ATT[0]=None
    animal('asno',.15,-.05,z(0,0),-78,.74,'#9a9088',.55,'#4a4038'); 
    j=who('jride',.16,-.03,-78,.20,0,tunic='#e9e2d0',aba='#7a2f2a',belt='#7a2f2a',haircol='#2e1c10',tone='#ad7a54',hd=.9); mark('jesus',(.1,0,1.8)); cl=fabric('#7a2f2a','#c9a24c',4) if False else fabric('#8a3a30')
    V=[];F=[];nu,nv=26,34
    for i in range(nu):
        for q in range(nv): u=-1+2*i/(nu-1); v=-1+2*q/(nv-1); a=v*1.75; V.append((v and .255*math.sin(max(-1.57,min(1.57,a)))+.02*np.sign(v)*max(0,abs(a)-1.57),.02+.36*u+.012*math.sin(v*9),1.035+.012*math.sin(u*3)-.20*(1-math.cos(max(-1.57,min(1.57,a))))-.95*max(0,abs(a)-1.57)+.01*math.sin(u*11)*abs(v)))
    F=[(i*nv+q,(i+1)*nv+q,(i+1)*nv+q+1,i*nv+q+1) for i in range(nu-1) for q in range(nv-1)]; o=mesh('silla',V,F,cl); o.modifiers.new('s','SOLIDIFY').thickness=.012; o.data.transform(Matrix.Translation((.15,-.05,z(0,0)))@Matrix.Rotation(math.radians(-78),4,'Z'))
    for i,(n,x,y,rz,k) in enumerate([('raise',-1.85,.95,58,4),('raise',-2.75,.35,66,9),('womA',-3.45,1.15,60,3),('raise',-4.2,.15,70,2),('raise',1.65,1.15,-50,6),('raise',2.55,.55,-64,1),('manB',3.3,1.25,-58,5),('raise',4.15,.35,-70,7),('raise',-.75,1.95,14,3),('womA',.55,2.1,-8,1),('raise',1.2,2.2,-20,0),('raise',-2.1,2.2,30,8),('raise',3.0,2.3,-40,2),('manC',-3.5,2.3,40,7),('raise',4.6,1.9,-52,4),('raise',-4.9,1.7,56,6),('childA',-1.35,-.15,58,2),('childB',1.55,-.35,-62,3)]):
        e=who(n,x,y,rz,z(x,y),k); (con(e,'R'),con(e,'L') if i%2 else None) if n=='raise' else None
    for x,y,rz,k in ((2.6,-.95,-92,2),(-2.4,-1.05,86,0)): who('bow',x,y,rz,z(x,y),k)
    for i in range(9): x,y=-3.8+1.0*i,r.uniform(-1.0,.2); o=rama(Matrix.Translation((x,y,z(x,y)+.05))@Matrix.Rotation(r.uniform(0,6.2),4,'Z')@Matrix.Rotation(1.5,4,'X')); o.name='suelo'
    palm3(-6.4,4.6,4.4,z(-6.4,4.6)-.1); palm3(6.6,5.0,5.0,z(6.6,5.0)-.1); palm3(-8.6,8.6,5.5,z(-8.6,8.6)-.1)
    if night: torchpole(-1.05,.85,z(-1,.8),2.2,110); torchpole(3.75,1.7,z(3.7,1.7),2.2,110); light('AREA',(0,-7,4),(0,0,1),170,(1,.78,.54),3)
    else: light('AREA',(-2,-7,4),(0,0,1.2),260,(1,.94,.84),4)
    cam((0,-8.9,1.7),(.05,0,1.42),42,9.2,6.3)
def pilato3(night=False):
    reset(); HAZE[0]=HZ(night,'#c3ccd6',a=260,s=.6)
    if night: w=dusk(-56)
    else: w,*_=skyday(elev=24,rot=-122,st=.12,cloud=.4,sun=5.4,scol=(1,.84,.6),seed=2.9)
    fl=ashlar('#c4b290',1.3,1.0,.012,.5,axis='xy',var=.12); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.4; grid(-24,24,-9,30,300,260,lambda X,Y:(fbm(X*1.1,Y*1.1,5,5)-.5)*.02,fl); mb=ashlar('#e6ddcc',9,9,0,.85,plain=True,var=.02); st=ashlar('#d3c09a',1.4,.6,.012,.5); rd=plaster('#8a3228'); oc=plaster('#c9973e')
    for i in range(4): box((-1.8,2.6+.22*i,.12+.24*i),(6.4-.4*i,4.4-.45*i,.24),mb,.02)
    box((-1.8,6.4,3.6),(11,.6,7.2),st,.04); box((-1.8,6.05,2.6),(2.2,.12,3.4),simple('#2a1a12',.7),.02); box((-1.8,6.0,4.45),(3.0,.35,.4),mb,.03); [box((-1.8+s*1.3,6.0,2.6),(.36,.35,3.5),mb,.03) for s in (-1,1)]
    for x in (-5.8,-3.9,.3,2.2): column(x,5.0,5.2,.36,mb,.96 if -5<x<1.4 else 0,'ion')
    box((-1.8,5.0,6.5),(10,.95,.8),mb,.04); box((-1.8,4.5,6.5),(10,.05,.3),oc,.01); jeru(night,40,140,2,90,-4,90,6,templo=True)
    for x in (-3.4,-.2): linen(x-.42,5.75,x+.42,5.75,3.4,fabric('#8a2a24'),z=1.0)
    # silla curul
    iv=ashlar('#d9cba6',9,9,0,.8,plain=True); gd=simple('#c9962e',.3,.9)
    zt=.96
    box((-2.9,3.05,zt+.42),(.80,.62,.08),gd,.02); [box((-2.9+a*.34,3.05+b*.24,zt+.20),(.07,.07,.42),iv,.01) for a in(-1,1) for b in(-1,1)]; box((-2.9,3.32,zt+.85),(.80,.07,.85),gd,.03)
    who('sitspeak',-2.9,2.92,22,zt+.02,0,tunic='#f4efe2',aba='#7a2438',belt='#c9962e',haircol='#4a4038',tone='#c08a66',hd=.8)
    who('jfold',-1.15,1.75,8,.72,0,tunic='#e9e2d0',belt='#8a7a5a',haircol='#2e1c10',tone='#ad7a54',hd=.95); mark('jesus',(-1.15,1.75,2.2)); 
    guerrero(-2.05,2.15,.74,14,1,0,'#a8854a',tun='#8a2a24',cresta='#a02c28',escudo=False); guerrero(.0,2.25,.74,-10,1,1,'#8d9096',tun='#7a2f28',escudo=True); guerrero(-4.55,2.0,.74,30,1,2,'#8d9096',tun='#7a2f28')
    for i,(n,x,y,rz,k) in enumerate([('raise',.95,-.35,142,4),('pharisee',1.85,.25,128,0),('manC',2.75,-.25,122,7),('raise',3.5,.55,116,2),('manB',4.3,-.15,112,5),('raise',2.3,1.45,118,6),('manC',3.25,1.75,112,1),('raise',4.5,1.55,106,8),('manA',5.2,.75,104,3),('raise',-.05,-.95,160,9),('manB',-3.6,-.75,-160,3),('womA',-4.5,-.35,-150,1),('publican',-2.65,-1.05,-172,2),('raise',1.45,-1.05,140,3),('manB',5.4,2.4,102,1)]): who(n if n!='pharisee' else 'manC',x,y,rz,0,k,**(dict(aba='#28406e') if i in (1,2,6) else {}))
    if night: brazier(-4.9,.9,0,1.3,150,1.1); brazier(1.0,3.1,.0,1.5,150,1.1); light('AREA',(0,-7,4),(0,1.5,1.4),190,(1,.78,.54),3)
    else: light('AREA',(0,-7,4),(-.6,2,1.6),330,(1,.94,.84),4)
    cam((-.1,-8.8,2.0),(-.05,1,1.75),40,10.6,6.3)
def transfig3(night=False):
    reset(); HAZE[0]=HZ(night,'#c3cee0',a=300,s=.66)
    if night: w=skynight(moon=(24,-128),mst=.8,low='#2c4a7c',high='#070e22',stars=1.4,milky=.6)
    else: w,*_=skyday(elev=40,rot=-128,st=.12,cloud=.8,sun=4.2,scol=(1,.92,.76),seed=5.9)
    glow(w,(0,1,.20),'#fff2cf',14,.45 if not night else .13)
    e=earth('#85755a','#b3a482','#6f7a40',.35,.8); h=lambda X,Y:(fbm(X*.4+5,Y*.4,3,6)-.5)*.5+(fbm(X*1.6,Y*1.6,7,5)-.5)*.12+.85*np.exp(-((X/2.6)**2+((Y-2.5)/1.6)**2))-np.clip((Y-4.2)/5,0,3)**1.3*3.4-np.clip((abs(X)-6)/4,0,3)**1.4*1.5; grid(-18,18,-9,14,460,360,h,e); rk=rock('#7c7468','#b5ab98',1.1,.25); rocks(240,(-9,9,-5,4.6),h,rk,(.04,.42),5); grass(1600,(-9,9,-5,4),h,'#7a8040',.15,5); z=seat(h)
    hm=lambda X,Y:-46+fbm(X*.007+3,Y*.007,5,8,True)**1.5*88*np.clip((Y-60)/160,0,1); grid(-480,480,40,560,420,260,hm,rock('#77736c','#a8a294',.03,.12))
    # mar de nubes bajo la cumbre
    cm,t,n,l=nt('nube'); p=P(n); p.inputs['Base Color'].default_value=lin('#ffffff' if not night else '#8fa2c8'); p.inputs['Roughness'].default_value=1; p.inputs['Specular IOR Level'].default_value=0; p.inputs['Emission Color'].default_value=lin('#fff4e0' if not night else '#8aa4d8'); p.inputs['Emission Strength'].default_value=.08 if not night else .03
    grid(-160,160,16,190,420,300,lambda X,Y:-9+8.5*fbm(X*.045,Y*.045,8,6)**1.2+1.2*fbm(X*.2,Y*.2,9,4),cm,'nubes')
    J=dict(tunic='#ffffff',aba='#ffffff',belt='#fff4d0',haircol='#5a3a1e',tone='#e0b48c',hd=.9); zz=z(0,2.4)
    j=who('jbless',0,2.35,0,zz+.12,0,**J); mark('jesus',(0,2.35,zz+1.45)); light('POINT',(0,1.5,zz+1.5),e=60,col=(1,.95,.80),size=.35); light('POINT',(0,3.2,zz+1.6),e=120,col=(1,.95,.80),size=.4); light('AREA',(0,.2,zz+4.2),(0,2.35,zz+.8),95,(1,.96,.86),.8)
    m=who('manC',-1.75,2.15,46,z(-1.75,2.15),0,tunic='#f0e6cc',aba='#c8b484',haircol='#d8d2c6',tone='#b88a62',hd=.9); e2=who('orator',1.75,2.15,-46,z(1.75,2.15),0,tunic='#efe2c4',aba='#a88a5a',haircol='#8a7f70',tone='#b0825a',hd=.9)
    for n,x,y,rz,k in [('bow',-1.85,-.55,150,2),('bowup',.35,-.75,176,8),('kneelpray',2.2,-.45,-150,4)]: who(n,x,y,rz,z(x,y),k)
    boulder((-4.2,1.0,z(-4.2,1)+.3),(.9,.7,.7),rk,3,20,5,.5); boulder((4.5,1.4,z(4.5,1.4)+.3),(1.0,.7,.8),rk,7,20,5,.5); olivo(-7.2,2.8,z(-7.2,2.8),.9,4)
    light('AREA',(0,-7,3.4),(0,0,.8),90 if night else 200,(.86,.9,1),4)
    cam((0,-8.6,1.45),(0,0,1.62),41,10.4,6.3)
def pentecostes3(night=False):
    reset(); HAZE[0]=None
    if night: dusk(-14); HAZE[0]=None
    else: skyday(elev=34,rot=-34,st=.14,cloud=.4,sun=6,scol=(1,.88,.68),seed=3.8)
    pl=plaster('#bfa078'); st=ashlar('#c4a77e',.8,.38,.014,.5); fl=ashlar('#9a7d58',.75,.75,.014,.5,axis='xy',var=.1); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.36; grid(-9,9,-9,7,2,2,lambda X,Y:X*0,fl)
    for a,b in ((-9,-4.6),(-3.2,-.7),(.7,3.2),(4.6,9)): box(((a+b)/2,4.4,2.3),(b-a,.5,4.6),pl,.02)
    for a,b in ((-4.6,-3.2),(-.7,.7),(3.2,4.6)): box(((a+b)/2,4.4,.7),(b-a,.5,1.4),pl,.02); box(((a+b)/2,4.4,4.05),(b-a,.5,1.1),pl,.02); box(((a+b)/2,4.3,1.43),(b-a+.2,.7,.08),st,.02); [box(((a+b)/2+s*((b-a)/2+.07),4.12,2.5),(.14,.12,2.1),st,.01) for s in(-1,1)]; box(((a+b)/2,4.12,3.55),(b-a+.4,.12,.18),st,.01)
    [box((x,0,2.3),(.4,14,4.6),pl,.02) for x in (-6.8,6.8)]; wd=ashlar('#54371f',.32,9,.02,.4,var=.12); [box((x,0,4.3),(.24,12,.26),wd,.02) for x in np.arange(-6,6.4,1.5)]; box((0,0,4.5),(14.4,13,.12),ashlar('#6a4a2e',.24,9,.012,.4,axis='xy'),0)
    jeru(night,30,120,-60,60,-6,110,5,muro=False,templo=False)
    L=[('raise',-.05,.55,0,3),('jpray',-1.15,.25,14,1),('womA',1.1,.35,-12,0),('kneelpray',-2.15,-.35,30,8),('raise',2.2,.05,-22,6),('bowup',.55,-.75,-8,2),('womkneel',-.75,-.85,10,1),('raise',-3.15,.35,34,9),('kneelpray',3.05,-.55,-36,4),('manC',3.75,.75,-34,7),('womA',-3.95,1.15,34,3),('raise',-1.75,1.65,14,2),('manB',.75,1.75,-6,5),('raise',1.9,1.75,-18,0),('jpray',-.55,2.05,4,4),('womA',2.95,1.95,-26,1),('raise',-2.85,2.15,22,6),('manB',4.65,.15,-44,3),('kneelpray',-4.45,-.25,48,5),('manC',-4.9,2.0,36,2)]
    T=[[('#d9cdb2','#35557a'),('#c9b083','#6a7a4a'),('#efe6d2','#8a4a3a'),('#b98f6a','#5a4438'),('#d8ccb0','#7a3b52')][i%5] for i in range(20)]
    for i,(n,x,y,rz,k) in enumerate(L):
        e=who(n,x,y,rz,0,k,**(dict(tunic=T[i][0],aba=T[i][1]) if n in('jpray','kneelpray','bowup','manC') else {})); bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; bo=next(o for o in c.objects if '_body' in o.name); V=np.array([v.co for v in bo.data.vertices]); hp=np.array(c['head']); q=V[np.linalg.norm(V-hp-[0,0,.09],axis=1)<.17]; t=q[np.argmax(q[:,2])]; w=e.matrix_world@Vector(t); mark('lengua',(w.x,w.y,w.z+.05)); mark('lh',(w.x,w.y,w.z+.25)); light('POINT',(w.x,w.y-.1,w.z+.22),e=3.2,col=(1,.6,.25),size=.06)
    light('AREA',(0,.4,4.2),(0,.6,0),190 if night else 120,(1,.72,.38),2.4); mark('viento',(0,1,3.9)); light('AREA',(0,-6.6,3.3),(0,.4,1),150 if night else 330,(1,.80,.58),4)
    cam((0,-8.2,1.7),(0,.2,1.62),41,8.8,6.3)
def oleaje(night,amp=1.0,col='#2c5a66',seed=4,y1=70,z=0,rough=.08,crest=True):
    f=lambda X,Y:z+amp*(1.5*(fbm(X*.10+2,Y*.16,seed,4)-.5)+.95*np.maximum(0,1-abs(np.sin(X*.42+Y*.30+2.2*fbm(X*.16,Y*.16,seed+1,4)))*1.6)**1.3+.30*(fbm(X*.9,Y*1.3,seed+2,5)-.5))
    m,t,n,l=nt('water'); p=P(n); g=n.new('ShaderNodeTexCoord').outputs['Object']; sp=n.new('ShaderNodeSeparateXYZ'); l.new(g,sp.inputs[0]); a=n.new('ShaderNodeMapRange'); a.inputs[1].default_value=z-.6*amp; a.inputs[2].default_value=z+1.25*amp; l.new(sp.outputs[2],a.inputs[0]); q=ramp(n,l,a.outputs[0],[(0,col if not night else '#0a1f30'),(.6,'#4f8a92' if not night else '#1b4058'),(1,'#a8d0cf' if not night else '#4a7590')]); no=noise(n,l,2.6,12,.72,g,.8); ad=n.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=1.0; l.new(no.outputs[0],ad.inputs[0]); s2=n.new('ShaderNodeMath'); s2.operation='SUBTRACT'; s2.inputs[1].default_value=.42; l.new(a.outputs[0],s2.inputs[0]); l.new(s2.outputs[0],ad.inputs[2]); fo=ramp(n,l,ad.outputs[0],[(.80,0.),(.99,.92)]); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; l.new(fo.outputs[0],mx.inputs[0]); l.new(q.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=lin('#eef6f5' if not night else '#a9bfd2'); l.new(mx.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=rough; l.new(bump(n,l,noise(n,l,5,8,.62,g).outputs[0],.6,.10).outputs[0],p.inputs['Normal']); haze(m)
    grid(-46,46,-8,y1,620,560,f,m); mesh('fs',[(-5000,y1-1,z-.1),(5000,y1-1,z-.1),(5000,8000,z-.1),(-5000,8000,z-.1)],[(0,1,2,3)],m,False); return f
def tormenta3(night=False):
    reset(); HAZE[0]=('#5d6a76' if not night else '#17253f',120,.8,.62 if not night else .5)
    if night: w,*_=skyday(elev=16,rot=-130,cloud=.98,cs=.6,sun=1.6,scol=(.6,.74,1),grad=[(0,'#34466a'),(.16,'#1a2747'),(1,'#050a18')],ccol='#2c3a58',cdark='#070c1a',seed=6.6,cloudst=.9)
    else: w,*_=skyday(elev=26,rot=-130,cloud=.98,cs=.6,sun=2.8,scol=(1,.88,.7),grad=[(0,'#9aa7ae'),(.12,'#6a7680'),(.4,'#3a444f'),(1,'#1c232c')],ccol='#6d7780',cdark='#20272f',seed=6.6,cloudst=.9)
    glow(w,(.42,1,.10),'#fff0cf' if not night else '#a9c0ea',22,.55 if not night else .25)
    f=oleaje(night,1.05,'#23474f'); 
    M=barca(-.2,1.2,-9,.60,night,.05,False); M2=Matrix.Translation((-.2,1.2,.05))@Matrix.Rotation(math.radians(-9),4,'Z')@Matrix.Rotation(-.10,4,'Y')
    zc=.05+.60*1.09
    who('raise',-1.35,.62,20,zc,0,tunic='#e9e2d0',belt='#7a2f2a',haircol='#2e1c10',tone='#ad7a54',hd=.95); mark('jesus',(-1.35,.6,2.4))
    for n,x,y,rz,k in [('bowup',-.35,.75,-40,2),('kneelpray',.45,1.05,-60,8),('pull',1.25,.85,-70,3),('manC',-2.15,1.15,30,7),('raise',.05,1.75,-10,4),('pull',-.75,1.75,20,6),('bowup',1.95,1.05,-62,9)]: who(n,x,y,rz,zc,k)
    if night: light('POINT',(2.4,.6,zc+1.0),e=60,col=(1,.66,.32),size=.1)
    light('AREA',(-4,-6,5),(-.4,1,1.4),330 if not night else 190,(1,.94,.84) if not night else (.74,.85,1),2.4)
    cam((0,-8.4,2.25),(0,1,1.72),42,9.6,6.3)
def aguas3(night=False):
    reset(); HAZE[0]=('#7e8ea0' if not night else '#1a2b4c',150,.75,.6 if not night else .5)
    if night: w=skynight(moon=(20,-128),mst=.9,low='#2a4877',high='#070e22',stars=.9,cloud=.5); moon(w,(-.13,1,.115),.99988,5); glow(w,(-.13,1,.115),'#a9c4f2',300,.6); light('AREA',(-16,120,18),(0,0,0),5200,(.78,.88,1),9)
    else: w,*_=skyday(elev=8,rot=-6,cloud=.8,cs=.8,sun=2.6,scol=(1,.72,.46),grad=[(0,'#e8a878'),(.10,'#b88f8f'),(.34,'#6f7f9c'),(1,'#34466a')],ccol='#d8b0a0',cdark='#5f667c',seed=3.6); glow(w,(-.13,1,.05),'#ffd09a',30,.8)
    mark('luna',(-130,1000,115)); f=oleaje(night,.62,'#2c5866',7)
    zz=.12; e=who('jreach',-1.35,.0,62,zz,0,**JES); mark('jesus',(-1.35,0,1.25)); light('AREA',(-2.4,-2.6,4.6),(-1.35,0,1),110,(1,.95,.84),.9)
    who('raise',.25,-.05,-60,-.98,0,tunic='#b99a68',belt='#4a2f1c',haircol='#6a6055',tone='#a8744c',hd=.95)
    barca(4.6,5.2,-14,.60,night,-.05,False); zc=-.05+.654
    for n,x,y,rz,k in [('raise',2.3,5.2,40,4),('manC',3.3,4.7,40,7),('manB',4.4,4.6,38,2),('bowup',5.3,4.7,40,8),('raise',6.2,4.6,44,6),('publican',3.9,5.5,30,3)]: who(n,x,y,rz,zc,k)
    if night: light('POINT',(2.6,4.0,zc+1.2),e=130,col=(1,.66,.32),size=.1)
    light('AREA',(2,-7,3.6),(0,0,.8),120 if night else 170,(.86,.92,1),3)
    cam((0,-8.0,1.55),(.1,0,1.14),41,8.2,6.3)
def pesca3(night=False):
    reset(); HAZE[0]=HZ(night,'#d2b8a4','#1b2b4e',260,.65)
    if night: w=skynight(moon=(26,-126),mst=1.1,low='#2a4877',high='#070e22',stars=1.2); moon(w,(-.16,1,.12),.99988,5); glow(w,(-.16,1,.12),'#a9c4f2',300,.6); light('AREA',(-19,120,18),(0,0,0),4200,(.78,.88,1),9)
    else: w,*_=skyday(elev=13,rot=-34,cloud=.55,sun=4.2,scol=(1,.74,.48),grad=[(0,'#ffcf9a'),(.10,'#efb79a'),(.34,'#94aace'),(1,'#456aa4')],ccol='#ffdcc0',cdark='#a390a0',seed=5.2); glow(w,(-.4,1,.08),'#ffc88a',16,.6)
    mark('luna',(-160,1000,120)); f=oleaje(night,.30,'#2a6470',5,z=0,crest=False)
    hm=lambda X,Y:-4+fbm(X*.007+3,Y*.007,5,8)**1.5*105*np.clip((Y-420)/120,0,1); grid(-700,700,400,800,340,110,hm,earth('#8d8260','#a89a72','#6d7a4a',.4,.03))
    barca(-1.0,.9,-6,.62,night,-.02,False); zc=-.02+.62*1.09
    who('sitspeak',-3.05,.75,56,zc+.05,0,**JES); box((-3.2,.95,zc+.22),(.7,.5,.42),ashlar('#7a5432',.3,9,.012,.45),.03); mark('jesus',(-3,.75,1.9))
    who('kneelpray',-1.95,.55,-62,zc,8,tunic='#b99a68',aba='#4f6078',haircol='#6a6055')
    for n,x,y,rz,k in [('pull',-.35,.35,8,3),('pull',.55,.45,2,6),('pull',1.35,.35,-8,1),('pull',-1.15,1.15,14,4)]: who(n,x,y,rz,zc,k)
    # red cargada de peces
    r=np.random.RandomState(3); rm=simple('#b89a68',.8); V=[];F=[]
    def tubo(p,q,rr=.011):
        p,q=np.array(p),np.array(q); d=q-p; L=np.linalg.norm(d); d=d/L; a=np.cross(d,[.3,.2,1]); a/=np.linalg.norm(a); b=np.cross(d,a); i=len(V)
        for c_ in (p,q): V.extend([c_+rr*(math.cos(t)*a+math.sin(t)*b) for t in (0,2.09,4.19)])
        F.extend([(i+k,i+(k+1)%3,i+3+(k+1)%3,i+3+k) for k in range(3)])
    N,Mx=30,15; G=np.zeros((N,Mx,3))
    for i in range(N):
        for j in range(Mx): u=i/(N-1); v=j/(Mx-1); G[i,j]=(-.85+2.75*u+.10*math.sin(v*5+u*9),-.18-.72*math.sin(v*2.0)-.18*math.sin(u*3.14)*math.sin(v*3.0)*2,1.10-1.28*v+.10*math.cos(u*14)*(1-v))
    for i in range(N-1):
        for j in range(Mx-1): tubo(G[i,j],G[i+1,j+1]); tubo(G[i+1,j],G[i,j+1])
    mesh('red',V,F,rm,False); pz=[simple(c,.22,.55) for c in ('#b9c4c9','#8fa3ad','#d0cdb8')]
    for i in range(230):
        u,v=r.uniform(.04,.96),r.uniform(.42,1.0)**.8; q=G[int(u*(N-1)),int(v*(Mx-1))]+np.array([0,.10+.16*r.rand(),r.normal(0,.05)]); o=lathe([(.001,-.17),(.022,-.12),(.047,-.02),(.045,.05),(.028,.11),(.012,.145),(.045,.20),(.001,.17)],(0,0,0),pz[i%3],10); o.data.transform(Matrix.Translation(Vector(q))@Matrix.Rotation(r.uniform(0,6.28),4,'Z')@Matrix.Rotation(1.57+r.normal(0,.5),4,'X')@Matrix.Diagonal((.55,1,1,1))@Matrix.Scale(r.uniform(.8,1.3),4)); o.name='pez'
    barca(7.0,9.5,12,.62,night,-.02,True); [who(n,x,y,rz,zc,k,lo=True) for n,x,y,rz,k in (('raise',5.6,9.0,40,4),('pull',6.8,8.9,40,2),('raise',8.0,9.0,44,7))]
    if night: light('POINT',(-2.5,.0,zc+1.0),e=55,col=(1,.68,.34),size=.12); light('POINT',(1.9,-.3,zc+.9),e=55,col=(1,.68,.34),size=.12); light('AREA',(0,-7,3.6),(-.4,0,1),130,(1,.82,.6),3)
    else: light('AREA',(0,-7,3.6),(-.4,0,1),240,(1,.90,.78),4)
    cam((-.45,-8.0,1.85),(-.45,0,1.40),41,8.4,6.3)
