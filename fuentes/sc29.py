from sc28 import *
def altar(x,y,z0,s=1,fuego=True,e=120):
    st=rock('#7c7264','#b8ab96',1.3,.2); r=np.random.RandomState(5)
    for k in range(4):
        for i in range(12): a=i*.5236+k*.26; boulder((x+.62*s*math.cos(a),y+.46*s*math.sin(a),z0+.12*s+.21*s*k),(.20*s,.17*s,.13*s),st,i+k*5,0,5,.45)
    box((x,y,z0+.42*s),(1.0*s,.7*s,.8*s),st,.05); wd=rock('#3a2a1e','#5a4430',6,.3); [lathe([(.045*s,-.5*s),(.04*s,.5*s)],(0,0,0),wd,8).data.transform(Matrix.Translation((x,y-.2*s+.1*s*i,z0+(.92+.05*(i%2))*s))@Matrix.Rotation(1.5708,4,'Y')) for i in range(5)]
    if fuego: [flame((x+dx*s,y-.05,z0+.96*s),h*s,e if i==1 else 0,light_=i==1) for i,(dx,h) in enumerate(((-.28,.5),(0,.75),(.28,.55)))]
    mark('humo',(x,y,z0+1.7*s))
def betel3(night=False):
    reset(); w,h,z=rural(night,3.9,28,-126,.55,'#d6ccae',.4,48,hier=2200); altar(-.05,1.75,z(0,1.7),1.05); j=who('jbless',-1.05,.95,28,z(-1,.9),0,tunic='#efe6d0',aba='#4e5a3a',belt='#4a2f1c',haircol='#8a8278',tone='#a8744c',hd=.95); mark('jacob',(-1.05,.9,1.7)); light('AREA',(-2.4,-1.2,4.8),(-.8,.9,1.2),120,(1,.92,.74),.9)
    # la encina y los ídolos enterrados
    lathe([(.70,-.2),(.55,.35),(.50,1.0),(.49,2.0)],(4.0,3.5,z(4,3.5)),rock('#4f4032','#7a6650',3,.3),24); tree((4.0,3.5,z(4,3.5)+1.7),6.4,5.4,11,leaf='#4f6a30',leaf2='#86984e',leaves=56000,ls=.085,tw=.36,gnarl=.55,lw=.42); er=earth('#5a4028','#7a5a3c','#5a4a2a',.0,2); zz=z(2.35,.55); boulder((2.75,.95,zz+.02),(.62,.36,.20),er,3,0,5,.5); mesh('hoyo',[(2.05+.52*math.cos(a),.45+.30*math.sin(a),zz+.06) for a in np.linspace(0,6.283,33)[:-1]],[tuple(range(32))],simple('#1c120a',1)); br=simple('#a8803a',.35,.9); st=rock('#8a7f70','#b8ab98',2,.2)
    for i,(dx,dy,rt) in enumerate(((-.24,.02,.5),(.02,-.05,-.4),(.26,.05,1.0))): o=lathe([(.001,0),(.07,0),(.06,.05),(.045,.10),(.065,.18),(.07,.26),(.03,.31),(.045,.34),(.05,.40),(.03,.45),(.001,.46)],(0,0,0),br if i%2 else st,16); o.data.transform(Matrix.Translation((2.05+dx,.45+dy,zz+.10))@Matrix.Rotation(rt,4,'Y'))
    mark('idolos',(2.05,.45,.2))
    for n,x,y,rz,k,kw in (('bowup',1.15,.65,64,3,{}),('womkneel',1.65,-.1,40,1,dict(tunic='#8a4a7a',veil='#f0e2c4')),('manC',3.1,.35,-60,5,{}),('womA',3.65,.75,-56,2,{}),('womA',-2.0,.55,46,3,dict(tunic='#c98a4a',veil='#efe2c4')),('jpray',-2.75,.9,48,8,{}),('childA',-2.35,-.1,50,1,{}),('kneelpray',-3.35,.25,56,4,{}),('manB',-4.05,.8,58,6,{}),('childB',4.2,.2,-60,2,{}),('raise',.95,2.35,-14,6,{}),('womA',4.75,.95,-62,5,{})): who(n,x,y,rz,z(x,y),k,**kw)
    rebano([(-5.0,2.2,60,.95,0),(-4.2,2.8,40,.92,0),(6.0,1.4,-70,.95,0)],h); tent(-6.4,4.6,20,fabric('#5a4030','#7a5a40'),z(-6.4,4.6)-.05,.9)
    frente(night,270,180); cam((.1,-8.0,1.7),(.1,0,1.52),41,8.8,6.3)
def judatamar3(night=False):
    reset(); ciudad(night,seed=5.7,rot=-126,day='#d2cab0'); fl=earth('#a88a60','#cfb488','#77783e',.02,.9); grid(-20,20,-9,60,360,360,lambda X,Y:(fbm(X*.9,Y*.9,5,5)-.5)*.08,fl); A_=ashlar('#b89a6c',.85,.42,.02,.5,var=.18); C_1=plaster('#d8c49c'); wd=ashlar('#5a3d24',.22,9,.012,.4,var=.16)
    house(-5.6,4.9,5.4,4.6,3.3,C_1,1.2,6,[(-.9,2.3,.6,.7)]); house(5.8,5.0,5.4,4.6,3.2,A_,-1.2,-6,[(.9,2.2,.6,.7)]); house(-1.4,10.5,4.8,4.6,3.5,A_,.6,4,[(-1,2.4,.6,.7)]); house(3.0,12.5,4.8,4.6,3.4,C_1,-.6,-5,[(1,2.3,.6,.7)]); house(-6.6,14,5,4.6,3.8,A_,.5,5,[(1,2.5,.6,.7)])
    t=who('womA',-.75,.65,46,0,0,tunic='#4a4652',veil='#8a8494',belt='#2a2630',haircol='#1f130c',tone='#b98660',hd=.95); staff(t,'L',1.8,rock('#6a4426','#a87c4a',5,.2)); mark('tamar',(-.75,.6,1.6)); q=mano(t,'R',(0,-.08,.02)); gd=simple('#d2a138',.25,.95); rd=simple('#a82a2a',.7); pegado(t,lambda:[lathe([(.001,-.035),(.022,-.035),(.022,.035),(.001,.035)],(q.x,q.y,q.z-.16),gd,18),tubo3([(q.x+.05*math.sin(a),q.y,q.z-.06+.07*math.cos(a)) for a in np.linspace(0,6.283,24)],lambda t:.006,rd,6)]); mark('sello',tuple(q)); light('AREA',(-1.9,-1.4,4.8),(-.2,.6,1.2),130,(1,.93,.76),.9)
    j=who('jpray',.85,.60,-52,0,0,tunic='#e6d8b4',aba='#6a2f3a',belt='#c9962e',haircol='#5a5048',tone='#a8744c',hd=.95); mark('juda',(.85,.6,1.7))
    for n,x,y,rz,k,kw in (('manC',1.75,.95,-48,3,{}),('publican',2.5,.5,-54,9,dict(haircol='#c8c0b4')),('manB',3.2,.95,-54,6,{}),('womA',3.85,.4,-58,1,{}),('womA',-1.75,.95,42,3,{}),('womA',-2.5,.45,50,5,{}),('manC',-3.2,.9,54,7,{}),('childA',-2.0,-.1,48,2,{}),('womA',-3.95,.5,58,4,{}),('manA',.1,2.5,0,4,{}),('jspeak',-1.0,2.8,16,5,{}),('womA',1.1,2.7,-14,2,{}),('sitblind',2.15,-.3,-48,5,{})): who(n,x,y,rz,.02 if 'sit' in n else 0,k,**kw)
    jar(4.6,1.6,0,1.0); jar(-4.6,1.7,0,.9,'#8a6a4a'); rebano([(4.7,.6,-70,.9,0)],lambda X,Y:X*0) if False else None
    if night: torchpole(-1.35,1.7,0,2.0,140); torchpole(1.45,1.9,0,2.0,130)
    frente(night,290,200); cam((0,-7.9,1.65),(0,0,1.45),41,8.6,6.3)
def josecarcel3(night=False):
    reset(); HAZE[0]=None
    if night: skynight(moon=(26,14),mst=.6,low='#2a4877',high='#070e22',stars=1.2)
    else: skyday(elev=46,rot=-58,st=.14,cloud=.2,sun=10,scol=(1,.86,.62),ang=.008)
    st=ashlar('#b08c5c',1.15,.55,.022,.5,var=.2); fl=ashlar('#a08058',.9,.7,.02,.5,axis='xy',var=.16); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.4; grid(-9,9,-9,7,2,2,lambda X,Y:X*0,fl); H=4.0; ir=simple('#5a4a3a',.45,.8); wv=ashlar('#54371f',.24,9,.012,.4,var=.18)
    wx0,wx1=-2.6,-1.0; box(((-8+wx0)/2,3.6,H/2),(wx0+8,.7,H),st,.03); box(((wx1+8)/2,3.6,H/2),(8-wx1,.7,H),st,.03); box(((wx0+wx1)/2,3.6,.95),(wx1-wx0,.7,1.9),st,.03); box(((wx0+wx1)/2,3.6,3.6),(wx1-wx0,.7,.8),st,.03); [lathe([(.03,0),(.03,1.4)],(wx0+.18+.25*i,3.4,1.85),ir,10) for i in range(6)]
    [box((s*6.4,0,H/2),(.7,14,H),st,.03) for s in (-1,1)]; [box((x,0,H-.12),(.3,12,.3),wv,.02) for x in np.arange(-5.6,6,1.5)]; box((0,0,H+.1),(13,13,.12),wv,0)
    pl=plaster('#dcc08a'); bands=simple('#a8472f',.7); bl=simple('#2b5f86',.7); [lathe([(.36,0),(.36,.12),(.30,.2),(.31,H-.5),(.42,H-.15),(.42,H)],(x,2.7,0),pl,36) for x in (-3.7,3.4)]; [lathe([(.318,q),(.322,q+.10),(.318,q+.11)],(x,2.7,0),m,36) for x in (-3.7,3.4) for q,m in ((2.6,bands),(2.76,bl),(2.92,bands))]
    e=who('jspeak',-.15,.85,6,0,0,tunic='#efe6d0',belt='#8a5a2c',haircol='#1a100a',tone='#b07c52',hd=.4); mark('jose',(-.15,.8,1.7)); light('AREA',(-1.5,-1.2,3.7),(-.1,.8,1.2),90,(1,.90,.68),.8)
    A=dict(tone='#9a6440',haircol='#0c0908',hd=.2); bk=ashlar('#8a6a44',.6,.3,.02,.5)
    for i,(x,y,rz,t) in enumerate(((-1.75,.65,44,'#f4eee0'),(1.55,.65,-44,'#efe2c4'))): box((x,y+.22,.22),(.95,.6,.44),bk,.03); q=who(('sitspeak','sitting')[i],x,y,rz,.05,i,tunic=t,belt=('#c9962e','#8a5a2c')[i],**A); collar(q,('#d2a138','#2b8f8a')[i]); mark(('copero','panadero')[i],(x,y,1.3));
    g=who('manA',3.35,1.05,-50,0,3,tunic='#e8dcc0',belt='#2b5f86',haircol='#0c0908',tone='#8a5636',hd=.2); nemes(g); staff(g,'R',2.2); mark('guardia',(3.3,1,1.8)); 
    for n,x,y,rz,k in (('sitblind',-2.85,.15,54,5),('womsleep' if False else 'sitblind',2.45,.05,-50,6),('manB',-3.45,.85,54,4),('jpray',-4.2,.45,60,8),('manC',4.2,.5,-58,2)): who(n,x,y,rz,.02 if 'sit' in n else 0,k,**({'tunic':'#c9b48c'} if n!='manC' else {}))
    jar(-4.7,1.7,0,1.0); jar(4.7,1.6,0,.9,'#8a6a4a'); jar(.65,1.9,0,.62); st_=simple('#c8a850',.8); r=np.random.RandomState(2); [lathe([(.006,-.2),(.006,.2)],(0,0,0),st_,5).data.transform(Matrix.Translation((r.uniform(-4,4),r.uniform(-.8,2.6),.02+r.uniform(0,.03)))@Matrix.Rotation(r.uniform(0,6.3),4,'Z')@Matrix.Rotation(1.52,4,'Y')) for _ in range(260)]
    box((2.35,3.15,2.05),(.5,.3,.07),wv,.01); lampobj((2.35,3.12,2.10),2.2,True,64); lampobj((-4.9,3.12,2.10),2.0,True,40) if False else None
    if night: light('AREA',(-1.8,3.0,3.2),(-.6,.6,.6),70,(.72,.84,1),1.0); light('AREA',(-.5,-6.5,3.4),(0,.4,.9),230,(1,.74,.46),3)
    else: light('AREA',(-1.8,3.1,3.0),(-.2,.4,.4),340,(1,.90,.70),1.2); light('AREA',(-.3,-6.5,3.4),(0,.4,.9),240,(1,.86,.66),3)
    cam((0,-7.4,1.65),(0,0,1.38),41,8.1,6.3)
def jacobbendice3(night=False):
    reset(); HAZE[0]=None
    if night: skynight(moon=(28,14),mst=.5,low='#2a4877',high='#070e22',stars=1.3)
    else: skyday(elev=36,rot=-62,st=.14,cloud=.35,sun=8,scol=(1,.86,.62),ang=.009)
    pl,st=cuarto(night,'#d0ae78','#9a7850',[(-4.6,-2.8,1.2,3.0),(3.0,4.6,1.2,3.0)],H=4.1); [lathe([(.22,0),(.22,.1),(.17,.2),(.18,3.4),(.28,3.8),(.28,4.0)],(x,3.5,0),plaster('#dcc08a'),30) for x in (-1.9,1.9)]; [lathe([(.188,q),(.192,q+.08),(.188,q+.09)],(x,3.5,0),simple(c,.7),30) for x in (-1.9,1.9) for q,c in ((2.6,'#a8472f'),(2.74,'#2b5f86'),(2.88,'#c9962e'))]
    wd=ashlar('#6a4426',2.4,.2,.01,.5); cv=fabric('#7a2f3a','#c9a45c',9); box((0,1.9,.30),(2.3,1.5,.34),wd,.04); box((0,1.9,.52),(2.2,1.45,.16),fabric('#e6dcc4'),.07); box((0,2.55,1.0),(2.3,.14,1.3),wd,.04); [boulder((x,2.35,.78),(.42,.2,.24),fabric(c),i,0,5,.3) for i,(x,c) in enumerate(((-.5,'#e8dcc0'),(.5,'#c9a45c')))]
    e=who('sitharp',0,1.22,0,.17,0,1.02,tunic='#efe6d2',aba='#5a4a6a',belt='#4a2f1c',haircol='#d8d2c6',tone='#a8744c',hd=.95); mark('jacob',(0,1.2,1.5)); light('AREA',(-1.0,-1.0,3.7),(0,1.1,1.1),100,(1,.88,.62),.8); a,b=mano(e,'L',(0,-.04,0)),mano(e,'R',(0,-.04,0))
    for i,(p,k) in enumerate(((a,1),(b,2))): s_=max(.62,min(.92,(p.z-.02)/1.22)); who('childA' if i else 'childB',p.x*1.25,p.y-.05,(-14,14)[i] if p.x<0 else (14,-14)[i],0,k,s_,tunic=('#f4ecd8','#e6d3a2')[i],haircol='#1a100a',tone='#a8704a')
    light('AREA',(-.4,-1.6,2.6),(0,.9,.8),45,(1,.90,.70),.7); mark('hijos',((a.x+b.x)/2,a.y-.1,1.0)); j=who('jfold',1.35,.85,-46,0,0,tunic='#f7f2e6',belt='#c9962e',haircol='#1a100a',tone='#b07c52',hd=.35); collar(j); mark('jose',(1.35,.8,1.7)); w_=who('womA',2.05,1.25,-40,0,2,tunic='#efe6d8',veil='#1a1210',belt='#2b8f8a',haircol='#0c0908',tone='#9a6440'); collar(w_)
    for n,x,y,rz,k in (('manC',-1.35,.85,46,3),('jpray',-2.05,1.15,44,5),('publican',-2.75,.6,52,7),('manB',-3.45,1.0,54,4),('kneelpray',-1.9,.0,50,2),('manC',-4.15,.55,58,6),('manC',2.85,.65,-52,1),('jspeak',3.55,1.0,-54,8),('kneelpray',2.2,.0,-50,9),('manA',4.2,.5,-58,3)): who(n,x,y,rz,0,k,haircol=('#3a2416','#5a5048','#8f887c')[k%3])
    lampobj((-1.45,2.2,.85),2.0,True,64); box((-1.45,2.2,.42),(.42,.42,.84),wd,.02); jar(1.65,2.3,0,.9); jar(5.2,2.4,0,1.1); jar(-5.3,2.4,0,1.0,'#8a6a4a')
    light('AREA',(-.3,-6.5,3.4),(0,.5,1),250 if night else 290,(1,.78,.50) if night else (1,.90,.74),3)
    if not night: light('AREA',(-3.8,3.2,3.0),(-.3,.8,.8),300,(1,.92,.76),1.5)
    cam((0,-7.5,1.65),(0,0,1.40),41,8.1,6.3)
def nebo3(night=False):
    reset(); w=cielo(night,16,-132,.55,4.7,'#e8c898',a=420,scol=(1,.80,.50)); f=lambda X,Y:(fbm(X*.4+5,Y*.4,3,6)-.5)*.5+(fbm(X*1.6,Y*1.6,7,5)-.5)*.12-np.clip((Y-3.0)/4,0,5)**1.35*2.6-np.clip((X-2.2)/3.4,0,4)**1.4*.9; grid(-18,18,-9,16,460,360,f,earth('#8a6a48','#b8946a','#7a7040',.18,.9)); z=seat(f); rk=rock('#7a6450','#b89a78',1.0,.25); rocks(200,(-8,8,-5,4),f,rk,(.04,.42),5); grass(900,(-8,8,-5,3.5),f,'#8a8240',.15,5)
    # el valle: Jordán, mar Salado y la tierra prometida
    hv=lambda X,Y:-15+(fbm(X*.02,Y*.02,4,7)-.5)*3+np.clip((Y-250)/160,0,1)**1.3*(16+26*fbm(X*.012+3,Y*.012,6,8,True)); grid(-420,420,40,520,560,420,hv,earth('#8a8450','#b4a468','#5f7a3a',.7,.03)); mesh('mar',[(-150,120,-14.0),(-40,95,-14.0),(-22,150,-14.0),(-60,190,-14.0),(-170,185,-14.0)],[(0,1,2,3,4)],water('#5f9ab0' if not night else '#2c4878',.03,.2,.2,.1)); J=[(-26+14*math.sin(t*3.0)+t*16,128+t*36,-13.7) for t in np.linspace(0,4.2,60)]; tubo3(J,lambda t:1.5,water('#7fb0c0' if not night else '#3a5a90',.03,.3,.2,.05),8,'jordan'); r=np.random.RandomState(4); cs=[plaster('#d8c49c'),plaster('#c4a878')]; [box((x,y,-14.6+s*.4),(s,s,s),cs[i%2],0,r.uniform(-9,9)) for i in range(60) for x,y,s in [(32+r.normal(0,9),165+r.normal(0,8),r.uniform(2.4,4.4))]]; [palm3(28+r.normal(0,14),150+r.normal(0,10),r.uniform(5,8),-15) for _ in range(40)]; mark('tierra',(20,165,-9))
    e=who('jreach',-.85,1.05,70,z(-.8,1),0,1.05,tunic='#d8c8a0',aba='#6a3a2a',belt='#4a2f1c',haircol='#e0dace',tone='#a06c48',hd=1); staff(e,'R',1.9) if False else staff(e,'L',1.9); mark('moises',(-.85,1,1.8)); light('AREA',(1.6,-1.6,5),(-.8,1,1.3),170,(1,.88,.62),.9); light('POINT',(-1.5,2.6,z(-1,2)+2.2),e=80,col=(1,.84,.56),size=.5); boulder((-2.9,1.5,z(-2.9,1.5)+.25),(.9,.6,.6),rk,3,20,5,.5); boulder((3.4,1.0,z(3.4,1)+.2),(.8,.6,.5),rk,7,20,5,.5); olivo(-5.0,2.0,z(-5,2),.95,5)
    frente(night,240,170,(1,.88,.68)); cam((.2,-7.6,2.25),(.2,0,1.62),40,8.6,6.3)
def hai3(night=False):
    reset(); w,h,z=rural(night,5.1,26,-128,.6,'#d8c4a0',.12,44,hier=1300,suelo=('#94744c','#c0a070','#7a7840',.15,.8),mc=('#8a7048','#b0946a','#7a744a')); wl=ashlar('#b0906a',1.2,.6,.03,.5,var=.2); o=boulder((9,56,-4),(26,12,9.4),earth('#8a6c48','#b0906a','#6f6c3a',.1,.2),4,0,6,.3); zz=3.9; [box((9+x,50,zz),(6,1.6,5),wl,.1) for x in (-14,-8.2,-2.4,3.4,9.2,15)]; [box((9+x,49.5,zz+.8),(3.2,3.2,8),wl,.1) for x in (-17,-5.3,6.3,18)]; r=np.random.RandomState(3); [box((9+r.uniform(-14,14),56+r.uniform(0,6),zz+2+r.uniform(0,2)),(r.uniform(2.6,4.6),3,r.uniform(3,6)),plaster('#9a7a54'),0,r.uniform(-9,9)) for _ in range(16)]
    for x,q,y in ((-9,5,53),(-3,6.5,53),(4,6,53),(11,7,53),(15,5,53)): flame((9+x,y,zz+3.4),q,1,light_=False); mark('columna',(9+x,y,zz+3.4+q*.6))
    [light('POINT',(9+x,47,zz+5),e=9000,col=(1,.45,.14),size=3) for x in (-6,8)]; mark('hai',(9,50,9))
    e=who('jreach',-1.05,.75,58,z(-1,.7)+.12,0,1.08,tunic='#7a2f28',aba='#8a5a2a',belt='#d2a138',haircol='#4a3828',tone='#a8744c',hd=1); mark('josue',(-1.05,.7,1.8)); q=mano(e,'R',(0,-.06,.06)); a_=mano(e,'L',(0,-.06,.06)); q=q if q.x>a_.x else a_; wd=rock('#5a3d26','#7a5a3a',6,.2); sv=simple('#c8d0d8',.2,.95); M=e.matrix_world.inverted()
    def lanza(): D=Vector((.80,.10,.42)).normalized(); R_=D.to_track_quat('Z','Y').to_matrix().to_4x4(); T_=Matrix.Translation(q)@R_; [o.data.transform(T_) for o in (lathe([(.016,-.9),(.018,1.0)],(0,0,0),wd,8),lathe([(.02,1.0),(.045,1.08),(.03,1.2),(.001,1.36)],(0,0,0),sv,8))]
    pegado(e,lanza); mark('lanza',(q.x+.9,q.y,q.z+.5)); light('AREA',(-2.4,-1.4,5),(-1,.7,1.4),130,(1,.92,.74),.9)
    for i,(x,y,rz,ln) in enumerate(((.35,1.35,44,True),(1.15,.75,50,False),(1.95,1.3,44,True),(2.75,.7,48,True),(3.55,1.25,46,False),(-2.05,1.35,54,True),(-2.8,.75,58,True),(-3.6,1.3,58,False),(4.3,.7,50,True))): guerrero(x,y,z(x,y),rz,1,i,('#8d8a7a','#a8803a','#7a7468')[i%3],tun=('#7a5a3a','#5a5f3a','#3f5a6a','#8a6a42')[i%4],lanza=ln,escudo=i%3!=1,grebas=False)
    for i in range(18): x,y=-3+.62*i,7+1.7*(i%5); who('run',x,y,150-3*i if False else 24,z(x,y),i,lo=True)
    frente(night,250,180,(1,.90,.72)); cam((.1,-8.0,1.75),(.1,0,1.62),41,8.8,6.3)
def gabaon3(night=False):
    reset(); HAZE[0]=HZ(night,'#d8b088','#3a3a5e',320,.6); w,*_=skyday(elev=13,rot=-20,cloud=.55,cs=.9,sun=2.8 if not night else 1.4,scol=(1,.72,.42),grad=[(0,'#ffc070' if not night else '#d87a4a'),(.10,'#f09a60' if not night else '#8a4a5a'),(.30,'#a88a98' if not night else '#3e3664'),(1,'#4a6a9a' if not night else '#141c44')],ccol='#ffdcae' if not night else '#b0808a',cdark='#8a6a70' if not night else '#33284e',seed=3.4,cloudst=.95); glow(w,(-.30,1,.155),'#fff0c0',420,3.0); glow(w,(-.30,1,.155),'#ffcf80',26,.8)
    h,z=campo(earth('#94744a','#c4a26c','#7a7a3e',.35,.8),amp=.35,hier=1700,hc='#8a8240'); montes(('#7a6448','#a88a60','#6a6c40'),.3,34,y0=70,z0=-5); mark('sol',(-300,1000,157)); mark('luna',(300,1000,205)); jeru(night,86,120,-60,-14,5,26,6,muro=False,templo=False)
    e=who('jbless',-.05,.95,8,z(0,.9)+.35,0,1.08,tunic='#7a2f28',aba='#c9a45c',belt='#d2a138',haircol='#4a3828',tone='#a8744c',hd=1); boulder((-.05,1.05,z(0,1)+.05),(1.0,.75,.34),rock('#7c6c58','#b8a07c',1.1,.2),4,8,5,.4); mark('josue',(-.05,.9,2.2)); light('AREA',(-2.0,-1.4,5),(0,.9,1.6),130,(1,.88,.64),.9); light('POINT',(-.6,2.2,2.8),e=120,col=(1,.80,.48),size=.5)
    for i,(x,y,rz,ln) in enumerate(((-1.35,.65,30,True),(-2.15,1.15,34,False),(-2.95,.6,42,True),(-3.75,1.1,46,True),(1.25,.65,-28,True),(2.05,1.15,-34,False),(2.85,.6,-42,True),(3.65,1.1,-46,True),(4.4,.6,-52,False),(-4.5,.6,52,True))): guerrero(x,y,z(x,y),rz,1,i,('#a8803a','#8d8a7a','#7a7468')[i%3],tun=('#7a5a3a','#5a5f3a','#3f5a6a','#8a6a42')[i%4],lanza=ln,escudo=i%3!=1,grebas=False)
    for n,x,y,rz,k in (('kneelpray',-.95,-.1,30,3),('kneelpray',.95,-.1,-30,5)): who(n,x,y,rz,z(x,y),k)
    for i in range(20): x,y=-7+.75*i,9+2.0*(i%4); who('run',x,y,60,z(x,y),i,lo=True)
    frente(night,240,170,(1,.86,.66)); cam((0,-8.1,1.75),(0,0,1.82),40,8.9,6.3)
def hazor3(night=False):
    reset(); w,h,z=rural(night,9.4,18,-132,.75,'#d0a880',.3,44,hier=1500,suelo=('#7a6440','#a88c5c','#6a7038',.35,.8)); r=np.random.RandomState(6); wl=ashlar('#a08464',1.2,.6,.03,.5,var=.2); boulder((-9,58,-3),(30,12,10),earth('#7a6442','#a08660','#5f6634',.2,.2),4,0,6,.3); zz=5.6; [box((-9+x,52,zz),(6,1.6,5),wl,.1) for x in (-19,-13,-7.2,-1.4,4.4,10.2,16)]; [box((-9+x,51.5,zz+.8),(3.4,3.4,8.2),wl,.1) for x in (-22,-10,1.5,13)]
    for x,q in ((-14,6),(-6,7),(2,6.5),(9,7.5),(15,5)): flame((-9+x,55,zz+3),q,1,light_=False); mark('columna',(-9+x,55,zz+3+q*.6))
    [light('POINT',(-9+x,49,zz+5),e=9000,col=(1,.45,.14),size=3) for x in (-8,8)]
    # carros quemados
    wd=ashlar('#2e1f16',.8,.12,.01,.5); br=simple('#7a5a30',.45,.85)
    def carroroto(x,y,rz,s,inc):
        M=Matrix.Translation((x,y,z(x,y)))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Rotation(inc,4,'Y')@Matrix.Scale(s,4); n0=set(bpy.context.scene.objects)
        for sx in (-.62,.62): aro((sx,0,.46),.44,.03,wd,'x',8); [tubo3([(sx,0,.46),(sx,.42*math.cos(a),.46+.42*math.sin(a))],lambda t:.017,wd,6) for a in np.arange(0,6.28,1.047)]; lathe([(.05,-.06),(.05,.06)],(0,0,0),br,12).data.transform(Matrix.Translation((sx,0,.46))@Matrix.Rotation(1.5708,4,'Y'))
        box((0,0,.52),(1.0,.8,.06),wd,.01); box((0,-.40,.86),(1.0,.05,.66),wd,.02); [box((a*.5,-.05,.80),(.05,.7,.52),wd,.02) for a in (-1,1)]; tubo3([(0,-.4,.5),(0,-1.2,.6),(0,-2.1,.9)],lambda t:.035,wd,8); [o.data.transform(M) for o in set(bpy.context.scene.objects)-n0]
        [flame((x+dx,y-.1,z(x,y)+dz),q,60 if dz>.6 and dx>0 else 0,light_=dz>.6 and dx>0) for dx,dz,q in ((-.35,.45,.6),(.05,.7,.95),(.4,.5,.7))]; mark('humo',(x,y,z(x,y)+1.6))
    carroroto(1.75,1.65,-60,1.05,.10); carroroto(-2.75,2.2,50,1.0,-.12); carroroto(4.6,3.2,-30,1.0,.15)
    e=who('jspeak',-.45,.85,30,z(-.4,.8),0,1.06,tunic='#7a2f28',aba='#c9a45c',belt='#d2a138',haircol='#4a3828',tone='#a8744c',hd=1); mark('josue',(-.45,.8,1.8)); light('AREA',(-2.0,-1.4,5),(-.3,.8,1.4),130,(1,.90,.68),.9)
    for i,(x,y,rz,ln) in enumerate(((-1.4,.75,44,True),(.6,.7,-34,True),(2.75,.75,-44,True),(3.5,.4,-52,False),(-3.5,.9,52,True),(-2.05,.35,50,False),(4.25,.95,-54,True),(-4.3,.5,56,True))): guerrero(x,y,z(x,y),rz,1,i,('#8d8a7a','#a8803a')[i%2],tun=('#7a5a3a','#5a5f3a','#3f5a6a','#8a6a42')[i%4],lanza=ln,escudo=i%3!=1,grebas=False)
    animal('caballo',-5.4,3.4,z(-5.4,3.4),70,.95,'#5a3a24',.4); animal('caballo',6.2,2.2,z(6.2,2.2),-50,.95,'#3a2a20',.3)
    for i in range(12): x,y=-6+1.05*i,8+1.6*(i%4); who(('run','manA')[i%2],x,y,(-1)**i*50,z(x,y),i,lo=True)
    frente(night,250,180,(1,.88,.68)); cam((.1,-8.0,1.7),(.1,0,1.60),41,8.8,6.3)
