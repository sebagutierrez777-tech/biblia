from sc24 import *
def alas(e,col='#fff6e0',em='#ffe2a0',st=.5,s=1,ab=0):
    bpy.context.view_layer.update(); M=e.matrix_world.copy(); wm=simple(col,.6,0,em,st)
    for a in (-1,1):
        for (ang,L) in ((.95+ab,1.35*s),(.35+ab,1.2*s)):
            V=[];F=[]
            for q in range(15):
                t=q/14; b=ang+(t-.5)*.62; l=L*(.60+.40*math.sin(math.pi*(.25+.6*t))); d=np.array([a*math.cos(b),.14,math.sin(b)]); u=np.array([-a*math.sin(b),0,math.cos(b)])*.050; p0=np.array([a*.07,.16+.008*q,1.34]); i=len(V); V+=[p0-u*.4,p0+u*.4,p0+d*l*.75+u,p0+d*l,p0+d*l*.75-u]; F.append((i,i+1,i+2,i+3,i+4))
            o=mesh('ala',V,F,wm,False); o.data.transform(M); pegado(e,lambda:None)
def nubes_(n,X,Y,Z,seed,col='#ffffff',s=(1.2,3.0),em=.10,emc='#ffe9c8'):
    m,t,nn,l=nt('nubem'); p=P(nn); p.inputs['Base Color'].default_value=lin(col); p.inputs['Roughness'].default_value=1; p.inputs['Specular IOR Level'].default_value=0; p.inputs['Emission Color'].default_value=lin(emc); p.inputs['Emission Strength'].default_value=em; r=np.random.RandomState(seed)
    for i in range(n): q=r.uniform(*s); o=boulder((r.uniform(*X),r.uniform(*Y),r.uniform(*Z)),(q*1.5,q,q*.55),m,i%40,0,4,.55); o.name='nubes'
def marnubes(night,y0=4,y1=150,z0=-1.0,amp=2.2,seed=8,f=.16,cd='#ffffff',cn='#8088c0',em=.06,emc='#ffe0b0'):
    m,t,nn,l=nt('nubem'); p=P(nn); p.inputs['Base Color'].default_value=lin(cn if night else cd); p.inputs['Roughness'].default_value=1; p.inputs['Specular IOR Level'].default_value=0; p.inputs['Emission Color'].default_value=lin(emc); p.inputs['Emission Strength'].default_value=em
    def g(X,Y):
        a=np.abs(fbm(X*f,Y*f,seed,3)-.5)*2; b=np.abs(fbm(X*f*2.6,Y*f*2.6,seed+3,2)-.5)*2; c=np.abs(fbm(X*f*6,Y*f*6,seed+5,2)-.5)*2; q=np.clip((Y-y0)/60,0,1)
        return z0+amp*(1+2.2*q)*((1-a)**2*.72+(1-b)**2*.26+(1-c)**2*.05-.60)
    grid(-32,32,y0-8,y0+14,760,420,g,m,'nubes'); grid(-150,150,y0+13.8,y1,520,360,g,m,'nubes'); return g
def tronocordero3(night=False):
    reset(); HAZE[0]=None; w,*_=skyday(elev=30,rot=-130,cloud=.42,cs=.8,sun=2.0,scol=(1,.9,.72),grad=[(0,'#f2b878' if not night else '#8a6ab0'),(.16,'#c98a8c' if not night else '#4a4a90'),(.42,'#5a6cae' if not night else '#1c2a66'),(1,'#2a3f86' if not night else '#0a1238')],ccol='#fff2dc' if not night else '#8a86c0',cdark='#c8a8b8' if not night else '#2a2c60',seed=4.6,cloudst=.8); glow(w,(0,1,.22),'#ffe8b8',26,.8 if not night else .6)
    gd=simple('#d8a83a',.20,.97); ws=simple('#f6f1e4',.35); gl=water('#a8c8d8' if not night else '#5a70b8',.02,1.2,.12,.02); P(gl.node_tree.nodes).inputs['Metallic'].default_value=.55; grid(-24,24,-9,44,200,160,lambda X,Y:X*0,gl)
    for i in range(7): box((0,8.6+.42*i,.13+.26*i),(8.6-.55*i,4.6-.5*i,.26),ws if i%2 else gd,.03)
    zt=1.86; ty=11.4; box((0,ty,zt+.62),(2.0,1.4,.24),gd,.04); box((0,ty+.7,zt+2.6),(2.3,.24,4.2),gd,.08); [box((s*1.05,ty-.1,zt+1.15),(.22,1.4,.22),gd,.04) for s in(-1,1)]; light('POINT',(0,ty-1.2,zt+2.2),e=1500,col=(1,.95,.82),size=.9); mark('trono',(0,ty-.4,zt+2.2)); em=simple('#fff4d0',.9,0,'#ffe2a0',4); boulder((0,ty-.1,zt+1.9),(.62,.35,1.05),em,3,0,5,.12)
    # arco iris de esmeralda alrededor del trono
    for k,c in enumerate(('#c0392b','#e08a2a','#e8cf4a','#3fae6a','#2f7fc0','#6a4ab0')): R0=4.6+.17*k; tubo3([(R0*math.cos(a),ty+1.6,zt+1.4+R0*math.sin(a)) for a in np.linspace(-.12,math.pi+.12,60)],lambda t:.085,simple(c,.5,0,c,.8 if not night else .6),8,'arco')
    # siete lámparas
    for i in range(7): x=-3.0+i; lathe([(.16,0),(.13,.05),(.04,.10),(.028,.9),(.08,.98),(.001,.97)],(x*.95,7.2,.02),gd,20); flame((x*.95,7.18,1.0),.24,14 if i%3==0 else 0,light_=i%3==0)
    # el Cordero en pie
    cm=Matrix.Identity(4); box((0,4.35,.30),(1.7,1.1,.6),ws,.05); box((0,4.35,.62),(1.8,1.2,.06),gd,.02); n0=len(bpy.context.scene.objects); rebano([(0,4.3,-58,1.25,0)],lambda X,Y:X*0+.66); mark('cordero',(0,4.3,1.4)); light('POINT',(0,3.0,2.6),e=130,col=(1,.96,.86),size=.4); light('POINT',(0,5.4,2.2),e=130,col=(1,.96,.86),size=.4)
    # veinticuatro ancianos: coronas de oro, ropas blancas, tronos; unos se postran
    A=dict(tunic='#fbf8ee',belt='#d8b860',tone='#b98a62'); T=[]
    for i in range(6):
        a=(-1.18+.30*i); 
        for s in (-1,1):
            x=s*(2.35+.72*i); y=3.9-.62*i+.15*i*i*.5; rz=-s*(26+7*i)
            if i in (1,3,5): e=who('kneelpray',x*.92,y-.35,rz-s*20,0,i,aba='#f2ecdc',haircol=('#d8d2c6','#8f887c','#4a3a2c')[i%3],**A); mark('postrado',(x*.92,y-.4,.9))
            else: box((x,y+.28,.24),(.78,.6,.48),gd,.03); box((x,y+.58,.95),(.80,.08,1.1),gd,.03); e=who('sitraise' if i==2 else 'sitspeak' if i==0 else 'sitting',x,y,rz,.07,i,aba='#f2ecdc',haircol=('#c8c0b4','#8f887c','#3a2a1c')[(i+(s>0))%3],**A)
            crown(e)
    [ (lathe([(.001,0),(.105,0),(.112,.0),(.115,.07),(.10,.07),(.10,.01)],(x,y,.02),gd,30)) for x,y in ((-.95,1.15),(1.05,1.0),(.15,.7),(-1.9,.6),(2.0,.55))]
    # seres vivientes con alas: león y becerro
    for (k,x,y,rz,s_) in (('leon',-2.05,7.4,18,1.15),('leon',2.05,7.4,-18,1.15)): pass
    fiera('leon',-2.35,6.1,.02,24,1.05,.0); animal('buey',2.45,6.2,.02,-24,.86,'#b08a5a',0); wm=simple('#fff6e0',.6,0,'#ffe2a0',.5)
    for (x,y,rz,z0) in ((-2.35,6.1,24,1.15),(2.45,6.2,-24,1.2)):
        M=Matrix.Translation((x,y,0))@Matrix.Rotation(math.radians(rz),4,'Z')
        for a in (-1,1):
            for ang in (1.05,.45):
                V=[];F=[]
                for q in range(13): t=q/12; b=ang+(t-.5)*.6; l=1.5*(.6+.4*math.sin(math.pi*(.25+.6*t))); d=np.array([a*math.cos(b),.12,math.sin(b)]); u=np.array([-a*math.sin(b),0,math.cos(b)])*.055; p0=np.array([a*.15,.1+.02*q,z0]); i=len(V); V+=[p0-u*.4,p0+u*.4,p0+d*l*.75+u,p0+d*l,p0+d*l*.75-u]; F.append((i,i+1,i+2,i+3,i+4))
                o=mesh('ala',V,F,wm,False); o.data.transform(M)
    marnubes(night,24,150,-.6,2.4,5,cd='#f6dcc4',cn='#6a70b0'); [who('raise',-9.5+1.05*i,18+1.4*(i%3),(-1 if i>9 else 1)*14,.2,i,lo=True,tunic='#fbf8ee',belt='#d8b860') for i in range(19) if abs(-9.5+1.05*i)>4.2]
    light('AREA',(0,-7,4.4),(0,2,1.2),330 if not night else 280,(1,.95,.86) if not night else (.86,.88,1),4.5); cam((0,-8.4,2.25),(0,0,2.12),38,10.5,5.6)
def reyreyes3(night=False):
    reset(); HAZE[0]=('#a88a80' if not night else '#2e3466',320,.5,.4); w,*_=skyday(elev=20,rot=-132,cloud=.55,cs=.8,sun=3.4,scol=(1,.84,.6),grad=[(0,'#e8a058' if not night else '#a8708a'),(.13,'#a86a5a' if not night else '#5a4a88'),(.40,'#46548a' if not night else '#1e2a5e'),(1,'#1c2c5a' if not night else '#080f2e')],ccol='#e8b890' if not night else '#8a84b8',cdark='#5a4a60' if not night else '#22264e',seed=7.2,cloudst=.85); glow(w,(-.02,1,.20),'#ffe2a8',34,1.0 if not night else .7); mark('luz',(-20,1000,200))
    marnubes(night,4,160,-.35,1.5,8,.22,'#f4dcc6','#6a72b4')
    gd=simple('#d8a83a',.22,.96); hc='#dcd6ca'
    # Fiel y Verdadero sobre el caballo blanco
    animal('caballo',-.15,.15,.12,34,1.08,hc,.75,'#d8d2c6'); e=who('jride',-.17,.13,34,.12+.36,0,1.04,tunic='#fffdf4',aba='#8a1f24',belt='#d8a83a',haircol='#4a3020',tone='#c89468',hd=.95); mark('rey',(-.15,.1,2.3)); mark('caballo',(.45,-.1,1.6)); crown(e); crown(e,s=1.0) if False else None; bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; hp=Vector(c['head']); pegado(e,lambda:[o.data.transform(e.matrix_world) for o in [tubo3([(hp.x+.112*math.cos(a),hp.y+.02+.122*math.sin(a),hp.z+.085+.05*k) for a in np.linspace(0,6.283,30)],lambda t:.013,gd,8) for k in range(3)]])
    mark('boca',(hp.x+.05,hp.y-.12,hp.z-.04)); light('POINT',(-.4,-1.4,3.0),e=60,col=(1,.95,.80),size=.5); light('POINT',(-.6,1.8,2.8),e=420,col=(1,.95,.80),size=.6)
    # los ejércitos del cielo, de lino finísimo, en caballos blancos
    for i,(x,y,s) in enumerate(((-2.35,1.55,.98),(1.95,1.65,.98),(-4.1,2.6,.96),(3.75,2.7,.96),(-1.3,3.4,.95),(1.0,3.7,.95),(-5.9,3.9,.95),(5.6,4.1,.95),(-3.1,5.0,.94),(2.9,5.2,.94))): animal('caballo',x,y,.0,34,s,hc,(.7,-.6,.4)[i%3],'#cfc9bd'); who('jride',x-.02,y-.02,34,.32*s,i+1,s,tunic='#fbf8ee',aba='#f4eedd',belt='#d8b860',haircol=('#2a1a10','#6a4a30','#a39c90')[i%3],lo=i>3)
    for i in range(22): x=-13+1.25*i; y=9+1.8*(i%4); animal('caballo',x,y,.3,34,.95,hc,.5,'#cfc9bd') if i%2 else None; who('jride' if i%2 else 'raise',x,y,34 if i%2 else 20,.6 if i%2 else .3,i,lo=True,tunic='#fbf8ee',belt='#d8b860')
    light('AREA',(-1,-7,4.4),(0,.4,1.6),210 if not night else 190,(1,.94,.84) if not night else (.86,.88,1),4); cam((.1,-8.2,1.85),(.1,0,1.82),39,9.2,6.3)
def trompetas3(night=False):
    reset(); HAZE[0]=('#8a6a68' if not night else '#24224a',300,.55,.5); w,*_=skyday(elev=14,rot=-138,cloud=.7,cs=.75,sun=1.6,scol=(1,.72,.5),grad=[(0,'#e8a060' if not night else '#7a3a4a'),(.14,'#9a6a70' if not night else '#3a2a50'),(.45,'#4f4f70' if not night else '#161a3a'),(1,'#1e2440' if not night else '#060a1c')],ccol='#d8b098' if not night else '#5a4a70',cdark='#3a3044' if not night else '#12122a',seed=5.8,cloudst=.9); glow(w,(0,1,.24),'#ffd898',30,.8 if not night else .6)
    marnubes(night,3,40,.75,1.0,4,.30,'#f0d8c4','#5a588c',.05); gd=simple('#d8a83a',.20,.97)
    # tierra y mar abajo
    f=lambda X,Y:-3.6+(fbm(X*.12,Y*.12,3,7)-.5)*3.0; grid(-60,60,8,120,260,220,f,earth('#4a3a34','#7a6250','#3f4030',.1,.2)); hm=lambda X,Y:-6+fbm(X*.012+4,Y*.012,5,8,True)**1.4*24*np.clip((Y-90)/80,0,1); grid(-320,320,80,460,320,180,hm,rock('#4a3a3a','#7a6258',.035,.12))
    [flame((x,y,z_),q,1,light_=False) for x,y,z_,q in ((-22,60,-3,5),(-9,70,-3,4),(14,64,-3,5),(28,74,-3,4),(3,82,-3,4))]; mark('tierra',(0,60,-2)); [light('POINT',(x,58,1),e=26000,col=(1,.42,.14),size=4) for x in (-20,18)]
    A=dict(tunic='#fffaf0',belt='#ffe2a0',tone='#dcae84')
    for i in range(7):
        k=i-3; x=k*1.30; rz=(-54 if k<0 else 54) if k else 40; y=1.0+.16*k*k*.9; z0=1.25-.05*abs(k); e=who('trompa',x,y,rz,z0,i,1.02,haircol=('#8a5a30','#4a3020','#a87a40')[i%3],**A); alas(e,'#fff8ea','#ffe6b0',.55,1.0,.12); cuerno(e,1.55,'#d8a83a') if False else None
        q=(mano(e,'L',(0,-.08,.06))+mano(e,'R',(0,-.08,.06)))/2; bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; hp=e.matrix_world@(Vector(c['head'])+Vector((0,-.12,-.03))); d=Vector((math.sin(math.radians(rz))*.86,-math.cos(math.radians(rz))*.86,.46)).normalized(); hp=e.matrix_world@(Vector(c['head'])+Vector((0,-.105,-.035))); T=hp+d*1.15; pegado(e,lambda:tubo3([hp+d*(.05+1.10*t) for t in np.linspace(0,1,26)],lambda t:.013+.004*t+.105*max(0,(t-.80)/.20)**1.8,gd,18,'tromp')); mark('campana',tuple(T))
    mark('angel',(0,1,2.7)); light('POINT',(-2.6,-.9,3.4),e=130,col=(1,.93,.76),size=.5); light('POINT',(2.6,-.9,3.4),e=130,col=(1,.93,.76),size=.5); light('AREA',(0,4.6,6.2),(0,1,2),700,(1,.90,.70),3)
    # incensario ante el altar de oro
    light('AREA',(0,-7,3.6),(0,.6,2.0),260 if not night else 210,(1,.92,.82) if not night else (.86,.88,1),4); cam((0,-7.8,2.2),(0,0,2.24),40,8.9,6.3)
def jesusensena3(night=False):
    reset(); ciudad(night,seed=7.7,rot=-124,day='#d2cab4'); mb=ashlar('#e0d2ae',9,9,0,.8,plain=True,var=.03); st=ashlar('#cdb890',1.5,.75,.014,.5,var=.12); gd=simple('#d2a138',.28,.95); fl=ashlar('#c4aa80',1.0,1.0,.012,.55,axis='xy',var=.17); grid(-20,20,-9,50,2,2,lambda X,Y:X*0,fl); rf=plaster('#b0563a')
    [column(x,y,5.0,.36,mb,0,'ion',mb) for x in (-7.6,-5.0) for y in (3.4,6.6,9.8)]; box((-6.4,6.6,5.3),(4.0,9.6,.5),mb,.03); box((-6.4,6.6,5.66),(4.6,10.2,.2),rf,.03); box((-9.2,6.6,2.6),(.5,11,5.2),st,.03)
    # santuario de Herodes al fondo
    for i in range(6): box((4.5,18.2+.45*i,.11+.22*i),(12-.3*i,1.6,.22),mb,.02)
    box((4.5,24,7.2),(9.5,8,12),mb,.05); box((4.5,21.2,7.8),(13.5,1.8,13.2),mb,.05); box((4.5,20.2,14.6),(13.9,.3,.5),gd,.02); [column(4.5+x,20.0,8.2,.42,mb,1.3,'ion',gd) for x in (-5.2,-2.6,2.6,5.2)]; box((4.5,20.2,5.2),(3.4,.7,7.4),ashlar('#c8963a',.9,.9,.03,.55,var=.06),.02); box((4.5,20.1,9.4),(4.2,.3,.5),gd,.03); mark('templo',(4.5,20,8)); box((-2,30,3),(40,.6,6),st,.03)
    for i in range(3): box((-1.05,1.7+.36*i,.10+.2*i),(3.0,1.9-.4*i,.2),mb,.02)
    e=who('sitspeak',-1.05,1.50,16,.50,0,**JES); box((-1.05,1.80,.66),(.9,.6,.34),mb,.03); mark('jesus',(-1.05,1.5,2.0)); light('AREA',(-2.8,-1.0,5.2),(-1,1.4,1.3),140,(1,.93,.76),.9)
    C=('#28406e','#6a2450','#7a5a1a','#3f5a4a')
    for i,(n,x,y,rz,k,j) in enumerate((('manC',1.25,.75,-52,1,1),('publican',2.05,.95,-48,2,1),('manC',2.75,.45,-56,5,1),('jspeak',3.55,.85,-54,3,1),('sitblind',.35,.15,-34,6,0),('womkneel',-2.05,.0,34,3,0),('sitblind',-2.75,.55,46,8,0),('childsit',-.35,-.15,-8,1,0),('womA',-3.45,1.0,48,2,0),('manB',-4.2,.5,54,4,0),('womsit',1.05,-.25,-44,4,0),('manC',-3.05,1.95,34,7,0),('publican',4.35,.4,-58,9,1),('womA',.65,2.5,-14,1,0),('manA',1.5,2.6,-22,5,0),('childB',-1.45,-.25,22,2,0))):
        kw=dict(tunic='#efe6d0',aba=C[i%4],belt='#c9a45c',haircol=('#8f887c','#2a1a10','#5a5048')[i%3]) if j else {}; e=who(n,x,y,rz,.02 if n in('sitblind','childsit') else .0,k,**kw); (turbante(e,'#efe6d0','#efe6d0') if j and n=='manC' else None)
        if n=='womsit': box((x,y+.22,.22),(.7,.5,.44),mb,.03)
    mark('escribas',(2.4,.7,1.7)); [who(('manC','womA','walk')[i%3],-2+1.25*i,9+1.2*(i%3),(-1)**i*40,0,i,lo=True) for i in range(9)]
    if night: [torchpole(x,2.6,0,2.3,140) for x in (-3.9,2.4)]
    frente(night,290,200,(1,.94,.83)); cam((.05,-8.1,1.75),(.05,0,1.66),40,8.9,6.3)
def envia3(night=False):
    reset(); w=cielo(night,34,-124,.45,2.6,'#cfd6cc',a=300); h,z=campo(earth('#94794e','#c4a872','#6f7c3a',.55,.8),amp=.35,hier=2600,hc='#7a8a40'); montes(('#7f8a58','#aab070','#6a7f44'),.6,56,z0=-6); V=[];F=[]; flores(h,500)
    for (x0,cur) in ((-.2,-.05),(.3,.06)):
        i0=len(V); n=70
        for i in range(n): y=.2+i*.6; cx=x0+(-1 if cur<0 else 1)*(.09*y+.006*y*y)+.7*math.sin(y*.2+x0); w_=.75; V+=[(cx-w_,y,z(cx-w_,y)+.05),(cx,y,z(cx,y)+.07),(cx+w_,y,z(cx+w_,y)+.05)]
        F+=[(i0+3*i+a,i0+3*i+a+1,i0+3*i+a+4,i0+3*i+a+3) for i in range(n-1) for a in (0,1)]
    mesh('senda',V,F,earth('#cdb084','#e6d0a2','#8a7a4a',.0,1.4))
    who('jopen',-.05,.55,2,z(0,.5)+.05,0,**JES); mark('jesus',(-.05,.5,1.8)); light('AREA',(-1.8,-1.2,5),(-.05,.5,1.3),120,(1,.93,.76),.9)
    P_=[('manC',-1.25,.35,34,1,'#4f6078','#6a6055'),('jspeak',-1.95,.05,48,2,'#4e5a3a','#2a1a10'),('publican',-2.65,.65,44,3,'#7a4a2a','#3a2416'),('manC',-3.35,.2,54,4,'#5a4a6a','#1d130c'),('jpray',-4.05,.75,52,5,'#2f5a6a','#5a5048'),('manC',1.2,.35,-34,6,'#7a5a1a','#2a1a10'),('jspeak',1.95,.05,-48,7,'#3f5a4a','#3a2416'),('publican',2.65,.65,-44,8,'#6a4a2a','#8f887c'),('manC',3.35,.2,-54,9,'#5b3448','#2a1a10'),('jpray',4.05,.75,-52,1,'#4e5a3a','#1d130c')]
    for n,x,y,rz,k,a,hc in P_: e=who(n,x,y,rz,z(x,y)+.02,k,tunic=('#d8ccb0','#c9b48c','#e0d2b0')[k%3],aba=a,haircol=hc,hd=.95); (staff(e,'L',1.75) if n=='manC' else None)
    # dos en dos por los caminos
    for x,y,rz,k in ((-1.7,4.6,196,1),(-1.0,4.9,196,3),(1.75,4.8,164,5),(2.45,5.1,164,7),(-3.4,11,200,2),(-2.7,11.4,200,4),(3.6,12,158,6),(4.3,12.3,158,8)): who('walk',x,y,rz,z(x,y)+.05,k,lo=y>8)
    cs=[plaster('#e0cfa8'),plaster('#cbb48c')]; r=np.random.RandomState(4); hm=lambda X,Y:-6+fbm(X*.012+4,Y*.012,5,8)**1.4*56*np.clip((Y-60)/80,0,1)
    for (cx,cy,n) in ((-34,92,22),(38,98,24)): [box((x,y,float(hm(np.array(x),np.array(y)))+s*.35),(s,s,s*.9),cs[i%2],0,r.uniform(-9,9)) for i in range(n) for x,y,s in [(cx+r.normal(0,8),cy+r.normal(0,6),r.uniform(3.2,5.2))]]
    olivo(-6.4,3.2,z(-6.4,3.2),1.2,5); olivo(6.6,3.0,z(6.6,3),1.15,8); rebano([(-5.2,1.6,60,.9,0),(5.3,1.4,-60,.9,0),(5.9,.9,-80,.9,1)],h)
    if night: torchpole(-.95,1.6,z(-.9,1.6),1.9,140); torchpole(.95,1.6,z(.9,1.6),1.9,140)
    frente(night,280,190,(1,.94,.83)); cam((0,-8.0,1.75),(0,0,1.55),41,8.8,6.3)
def sanidades3(night=False):
    reset(); ciudad(night,seed=4.4,rot=-126,day='#cfd0c2'); fl=earth('#a88a60','#cfb488','#77783e',.03,.9); grid(-20,20,-9,60,360,360,lambda X,Y:(fbm(X*.9,Y*.9,5,5)-.5)*.08,fl); A_=ashlar('#8f8478',.62,.34,.024,.5,var=.2); C_1=plaster('#c9b48c'); wd=ashlar('#5a3d24',.22,9,.012,.4,var=.16)
    house(-6.8,4.8,5.2,4.6,3.2,A_,1.3,8,[(-.9,2.2,.6,.7)]); house(6.6,4.9,5.2,4.6,3.0,C_1,-1.3,-8,[(.9,2.1,.6,.7)]); house(-3.4,10.5,4.8,4.6,3.4,C_1,.6,5,[(-1,2.3,.6,.7)]); house(3.2,11.5,4.8,4.6,3.2,A_,-.6,-5,[(1,2.2,.6,.7)]); sea(-.3,20,night,'#2f7f90'); montes(('#7f8a68','#a8a878','#6a7a4a'),.4,50,y0=120,z0=-4)
    [linen(a,3.1,b,3.1,2.6,fabric('#c9b48c')) for a,b in ()]; o=grid(-1.7,1.7,-1,1,50,26,lambda X,Y:.12*np.sin(X*3.2)**2,fabric('#b8a27c'),'tent'); o.data.transform(Matrix.Translation((-4.9,2.2,2.45))@Matrix.Rotation(.12,4,'Y'))
    e=who('jreach',-.15,.55,34,0,0,**JES); mark('jesus',(-.15,.5,1.7)); light('AREA',(-1.8,-1.2,5),(0,.4,1.1),140,(1,.93,.76),.9); mark('mano',(.25,.1,1.3))
    who('kneelpray',.55,.05,-46,0,1,tunic='#a89878',aba='#7a6a54',belt='#4a3e32',haircol='#5a5048',tone='#a8744c',hd=.95); mark('leproso',(.55,0,1.0))
    wr=fabric('#d8ccb0'); mt=box((-1.45,-.35,.10),(1.7,.66,.10),fabric('#8a6a4a'),.04); acostado('jfold',-1.45,-.35,.10,86,2,1,.15,tunic='#c9b48c',haircol='#2a1a10',hd=.95); mark('enfermo',(-1.45,-.35,.5)); who('womkneel',-2.05,.35,48,0,3,tunic='#8a5a6a',veil='#c9b48c')
    c_=who('manB',1.65,.45,-50,0,3,tunic='#b8a27c'); staff(c_,'R',1.5) if False else None; b_=who('jopen',2.45,.25,-56,0,4,tunic='#a98f68',aba='#5a5a4a',haircol='#8f887c'); bpy.context.view_layer.update(); c=bpy.data.collections[b_['c']]; hp=Vector(c['head']); pegado(b_,lambda:tubo3([(hp.x+.098*math.cos(a),hp.y+.022+.108*math.sin(a),hp.z+.058) for a in np.linspace(0,6.283,30)],lambda t:.020,wr,8).data.transform(b_.matrix_world))
    m=who('womA',3.2,.6,-52,0,2,tunic='#7a5a4a',veil='#d8c8a4'); who('childB',2.95,-.3,-58,0,1); q=who('sitblind',1.75,-.4,-56,.02,5,tunic='#8f7a58'); [lathe([(.022,-.55),(.026,.5),(.05,.56)],(0,0,0),rock('#5a3d26','#7a5a3a',6,.2),10).data.transform(Matrix.Translation((2.35+.14*k,-.55,.05))@Matrix.Rotation(.6+.3*k,4,'Z')@Matrix.Rotation(1.5708,4,'Y')) for k in range(2)]
    for n,x,y,rz,k in (('raise',-2.95,.85,46,4),('manC',-3.65,.35,56,7),('womA',-4.35,.8,56,1),('manC',-1.05,1.75,16,1),('publican',.75,1.7,-14,9),('womA',1.45,1.85,-28,4),('manB',3.95,.95,-54,6),('raise',4.45,.35,-58,8),('manC',-2.0,2.0,26,5),('childA',-3.0,-.35,56,2)): who(n,x,y,rz,0,k)
    for i in range(12): x,y=-2.6+.5*i,4.2+.5*(i%4); who(('manA','womA','manC')[i%3],x,y,(-1)**i*12,0,i,lo=True)
    if night: torchpole(-2.4,1.5,0,2.1,140); torchpole(2.3,1.6,0,2.1,140)
    frente(night,290,200,(1,.94,.83)); cam((.05,-7.9,1.65),(.05,0,1.38),41,8.6,6.3)
def cantares3(night=False):
    reset(); w=cielo(night,22,-124,.5,8.1,'#dcd2b8',a=260,scol=(1,.84,.58),noche='luna'); f=lambda X,Y:(fbm(X*.25+5,Y*.25,3,6)-.5)*.25+(fbm(X*1.5,Y*1.5,7,4)-.5)*.05; grid(-46,46,-9,60,420,360,f,earth('#7a7440','#9a9a52','#5f7a34',.8,.8)); z=seat(f); grass(3800,(-12,12,-5,10),f,'#6f8a3a',.12,5,col2='#a8a858'); flores(f,1300,('#c8372e','#f2e6ea','#d9b23a','#b85a9a')); montes(('#7f8a50','#a8a86a','#6a7a40'),.6,54,z0=-4)
    mb=ashlar('#dccba6',.9,.42,.014,.5,var=.1); box((0,4.6,.55),(16,.4,1.1),mb,.03); wd=rock('#5a4430','#7a6248',5,.2)
    # pérgola de vid con uvas y flores
    [lathe([(.075,0),(.065,2.7)],(x,y,z(x,y)),wd,12) for x in (-1.75,1.75) for y in (.95,3.1)]; [lathe([(.05,-2.2),(.05,2.2)],(0,0,0),wd,10).data.transform(Matrix.Translation((0,y,2.72+z(0,y)))@Matrix.Rotation(1.5708,4,'Y')) for y in (.95,1.65,2.4,3.1)]; [lathe([(.05,-1.5),(.05,1.5)],(0,0,0),wd,10).data.transform(Matrix.Translation((x,2.0,2.80+z(0,2)))@Matrix.Rotation(1.5708,4,'X')) for x in (-1.75,0,1.75)]
    guirnalda(-1.75,1.75,.9,2.78,20,6,4); [guirnalda(-1.75,1.75,y_,2.84,22,q_,k_) for y_,q_,k_ in ((1.3,5,8),(1.65,7,9),(2.0,4,10),(2.4,6,11),(3.05,8,12))]; [racimo((x,y,2.66+z(0,1)),.42,i+2) for i,(x,y) in enumerate(((-1.15,1.0),(-.5,1.3),(.45,1.05),(1.15,1.2)))]
    a=who('jspeak',.52,.35,-62,z(.5,.3),0,tunic='#f4eee0',aba='#5c2a62',belt='#d2a138',haircol='#1d130c',tone='#a8744c',hd=.6); crown(a,'#d2a138',.95); mark('amado',(.5,.3,1.7)); b=who('womA',-.42,.25,58,z(-.4,.2),0,tunic='#f6f0e4',veil='#e8c8c0',belt='#c9862e',haircol='#1a100a',tone='#9a6440',hd=.9); mark('amada',(-.42,.2,1.6)); crown(b,'#d2a138',.85); light('AREA',(-1.6,-1.6,4.4),(0,.3,1.2),110,(1,.90,.72),.9)
    for n,x,y,rz,k,t,v in (('womA',-2.45,.65,50,2,'#c98a7a','#efe2cc'),('womA',-3.15,.25,56,3,'#8aa07a','#e6d3a2'),('dance',2.55,.55,-40,5,'#c9862e','#e6d8c0'),('womA',3.3,.3,-54,1,'#8a7aa8','#efe2cc'),('womA',-3.85,.9,54,4,'#d8b070','#c9d0c0')): who(n,x,y,rz,z(x,y),k,tunic=t,veil=v)
    fiera('ciervo',4.6,1.6,z(4.6,1.6),-54,.9,.2); fiera('ciervo',-5.2,2.2,z(-5.2,2.2),50,.88,-.2); [paloma((x,y,zz),.26,r_,.6) for x,y,zz,r_ in ((-1.55,.9,2.98,40),(1.45,.9,3.0,-30),(2.0,2.2,3.3,-60))]; [arbusto(x,y,z(x,y),.75,i,'#5f7a3c','#93a75c',5200) for i,(x,y) in enumerate(((-5.9,3.6),(-3.6,3.7),(3.8,3.7),(6.0,3.5)))]; r=np.random.RandomState(3)
    for (x0,c) in ((-3.6,'#c8372e'),(3.8,'#e8c0d0'),(-5.9,'#e8d9e8'),(6.0,'#c8372e')): m=simple(c,.6); [boulder((x0+r.normal(0,.45),3.35+r.normal(0,.25),z(x0,3.4)+r.uniform(.5,1.25)),(.05,.05,.045),m,i%5,0,2,.2) for i in range(26)]
    olivo(-7.8,5.4,z(-7.8,5.4),1.2,5); tree((7.6,6.4,z(7.6,6.4)),5.2,3.6,9,leaf='#5f7a3c',leaf2='#93a75c',leaves=26000,ls=.085,tw=.5,gnarl=.4,lw=.28)
    if night: lampobj((-1.75,.80,1.75),2.2,True,70); lampobj((1.75,.80,1.75),2.2,True,70); torchpole(-2.0,3.5,z(-2.0,3.5),2.0,120)
    frente(night,270,200,(1,.92,.76)); cam((0,-7.6,1.6),(0,0,1.52),41,8.3,6.3)
