from sc7 import *
HZ=lambda night,d='#b3c3d4',n='#1b2b4e',a=300,s=.7:('%s'%(n if night else d),a,.65,.5 if night else s)
def jar(x,y,z,s=1,col='#a5633a',e=None):
    o=lathe([(.001,0),(.09,0),(.17,.12),(.19,.26),(.15,.38),(.07,.45),(.065,.50),(.095,.53),(.08,.53),(.05,.49),(.05,.44)],(0,0,0),plaster(col,.8,.7),40); o.data.transform(Matrix.Translation((x,y,z))@Matrix.Scale(s,4)); 
    for a in (-1,1):
        V=[];F=[]
        for i in range(10):
            t=i/9*3.0; cx,cz=.10+.07*math.sin(t)+.03*(1-t/3),.49-.14*t/3
            for j in range(6): b=j/6*6.283; V.append((a*(cx+.012*math.cos(b)),.014*math.sin(b),cz+.012*math.cos(b)))
        F=[(i*6+j,i*6+(j+1)%6,(i+1)*6+(j+1)%6,(i+1)*6+j) for i in range(9) for j in range(6)]; q=mesh('asa',V,F,plaster(col,.8,.7)); q.data.transform(Matrix.Translation((x,y,z))@Matrix.Scale(s,4))
    return o
def jeru(night,y0=40,y1=150,x0=-75,x1=75,zb=-10,n=130,seed=4,muro=True,templo=True,cols=('#cdb48a','#b99e72','#d8c39c')):
    """Jerusalén a lo lejos: casas, muralla y templo"""
    r=np.random.RandomState(seed); cs=[plaster(c) for c in cols]; lz=simple('#000000',1,0,'#ffb45a',9)
    grid(-260,260,y0-14,y1+190,160,120,lambda X,Y:zb-1+(fbm(X*.012,Y*.012,seed,6)-.4)*14*np.clip((Y-y0)/60,0,2),earth('#8a7650','#a8925f','#66703c',.4,.06))
    for i in range(n):
        x,y=r.uniform(x0,x1),r.uniform(y0+8,y1); s=r.uniform(4,8); hh=r.uniform(4,9)+(y-y0)*.05; box((x,y,zb+hh/2),(s,s*r.uniform(.8,1.2),hh),cs[i%3],0,r.uniform(-7,7))
        for _ in range(2 if night else 1): box((x+r.uniform(-.3,.3)*s,y-s*.62,zb+hh*r.uniform(.4,.8)),(.7,.3,1.0),lz if night and r.rand()<.6 else simple('#1a130e',.9),0)
    if muro: 
        w=ashlar('#b89c70',2.4,1.1,.03,.5); box(((x0+x1)/2,y0,zb+4),(x1-x0,3,9),w,0); [box((x,y0-1.2,zb+9),(1.4,.8,1.3),w,0) for x in np.arange(x0,x1,2.8)]; [box((x,y0-.5,zb+5.5),(6,6,12),w,0) for x in np.linspace(x0+8,x1-8,6)]
    if templo: m=ashlar('#e6dcc6',9,9,0,.85,plain=True); g=simple('#d2a138',.3,.9); x=x1*.32; box((x,y1+6,zb+13),(44,30,10),w if muro else m,0); box((x,y1+8,zb+27),(16,12,22),m,0); box((x,y1+1.8,zb+37),(17,1,1.4),g,0); [column(x-6+4*i,y1+1.6,15,1.0,m,zb+18) for i in range(4)]; box((x,y1+1.9,zb+25),(4,.4,9),g,0)
def olivo(x,y,z,s=1,seed=1,hv=1): tree((x,y,z),3.7*s,3.0*s,seed,leaf='#66734e',leaf2='#98a27c',bark='#5b4c3c',leaves=int(30000*hv),ls=.062,tw=.4,gnarl=.75,lw=.24)
def juncos(P_,n=70,H=1.3,seed=3,col='#7f8a48'):
    r=np.random.RandomState(seed); V=[];F=[]
    for (x,y,z,w) in P_:
        for _ in range(n):
            a,b=x+r.normal(0,w),y+r.normal(0,w*.6); h=H*r.uniform(.6,1.1); l=r.normal(0,.16,2); i=len(V); ww=.012
            for k in range(5): t=k/4; V+=[(a+l[0]*t*t*h-ww*(1-t),b+l[1]*t*t*h,z+h*t),(a+l[0]*t*t*h+ww*(1-t),b+l[1]*t*t*h,z+h*t)]
            F+=[(i+2*k,i+2*k+1,i+2*k+3,i+2*k+2) for k in range(4)]
    mesh('g',V,F,simple(col,.7),False)
def paloma(c,s=1,rz=0,em=2.2):
    m=simple('#ffffff',.6,0,'#fff4dc',em*.42); M=Matrix.Translation(c)@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Rotation(-.25,4,'X')@Matrix.Scale(s,4)
    o=lathe([(.001,-.30),(.05,-.22),(.10,-.05),(.095,.08),(.055,.19),(.052,.25),(.03,.30),(.001,.34)],(0,0,0),m,24); o.data.transform(M@Matrix.Rotation(1.5708,4,'X'))
    for a in (-1,1):
        V=[];F=[];n=22;q=8
        for i in range(n):
            t=i/(n-1); xx=.05+.66*t; zz=.04+.34*math.sin(min(t*1.9,1.9))-.10*max(0,t-.7); ch=(.30-.10*t)*(1-t**5)+.02; ch*=1+.16*(i%2)*(t>.25); le=-.07-.05*math.sin(t*2.6)
            for k in range(q): u=k/(q-1); V.append((a*(xx+.10*u*t),le+ch*u,zz+.05*math.sin(u*3)-.16*u*(1-.3*t)))
        F=[(i*q+k,(i+1)*q+k,(i+1)*q+k+1,i*q+k+1) for i in range(n-1) for k in range(q-1)]; mesh('ala',V,F,m,True).data.transform(M)
    V=[(-.03,.24,0),(.03,.24,0)]+[(x,.52-.6*x*x,-.02) for x in np.linspace(-.17,.17,7)]; mesh('col',V,[tuple([0]+list(range(2,9))+[1])],m,False).data.transform(M)
def bautismo3(night=False):
    reset(); HAZE[0]=HZ(night,'#b9cbd6',a=160,s=.72)
    if night: w=skynight(moon=(38,-128),mst=1.3,low='#2b4b7c',high='#070e22',stars=1.2)
    else: w,*_=skyday(elev=34,rot=-126,st=.12,cloud=.62,sun=4.8,scol=(1,.88,.66),seed=5.4)
    glow(w,(.02,1,.30),'#fff0c8' if not night else '#c9dcff',26,.9 if not night else .35)
    f=lambda X,Y:-1.6+1.75*np.clip((Y-4.6-.5*np.sin(X*.5))/1.8,0,1)**.8+(fbm(X*.4,Y*.4,3,6)-.5)*.5*np.clip((Y-4.4)/2,0,1)+np.clip((Y-9)/30,0,1)*1.2+(fbm(X*1.6,Y*1.6,7,4)-.5)*.10+1.9*np.clip((-3.6-Y+.4*np.sin(X*.9))/1.2,0,1); h=f
    grid(-40,40,-9,70,420,420,h,earth('#8d7650','#b89f70','#66763a',.45,.7)); z=seat(h); rk=rock('#84786a','#b9ab96',1.1,.15); rocks(130,(-12,12,4.6,7),h,rk,(.05,.35),5); grass(3600,(-14,14,5.6,16),h,'#6f7c38',.22,5,col2='#b5a65c')
    wt=water('#3f6f68' if not night else '#12303f',.05,2.4,.45,.07,(1,2,1)); grid(-40,40,-6,6.4,500,160,lambda X,Y:(fbm(X*.7,Y*1.6,4,5)-.5)*.07,wt)
    hm=lambda X,Y:-6+fbm(X*.012+4,Y*.012,5,8,True)**1.6*60*np.clip((Y-80)/90,0,1); grid(-320,320,60,420,360,200,hm,earth('#97805a','#b9a173','#7a7a4a',.15,.05))
    for i,(x,y,s) in enumerate([(-7.6,8.6,1.25),(7.9,9.2,1.35),(-12.5,14,1.6),(13.5,16,1.6)]): tree((x,y,z(x,y)),5.0*s,3.6*s,4+i,leaf='#5f7a3c',leaf2='#93a75c',leaves=30000,ls=.085,tw=.5,gnarl=.4,lw=.26)
    juncos([(-5.6,3.9,-.5,.5),(5.7,4.0,-.5,.6),(-8.5,4.2,-.4,.7),(8.6,4.3,-.4,.7),(-3.9,5.0,-.1,.35)],110,1.7)
    who('jfold',.30,.05,-16,-.88,0,tunic='#efe9da',haircol='#2e1c10',tone='#ad7a54',hd=.9); e=who('jspeak',-.62,.25,48,-.86,0,tunic='#8a6a44',aba='#6b4c2e',belt='#3a2416',haircol='#2a1810',tone='#9a6440',hd=.95)
    for n,x,y,r,k in [('manB',-2.9,5.9,18,5),('womA',-2.1,6.2,12,3),('publican',-1.3,5.7,8,9),('kneelpray',-3.7,5.8,24,8),('manC',1.4,5.8,-8,7),('womA',2.2,6.1,-14,1),('raise',3.0,5.8,-18,4),('childA',1.85,5.55,-10,2),('manA',3.8,6.1,-22,2),('womA',-4.5,6.4,26,4),('manB',4.6,6.3,-26,6),('bowup',.55,5.9,-3,2)]: who(n,x,y+1.0,r,z(x,y+1.0),k)
    paloma((.32,-.1,2.12),.55,14,2.6 if not night else 3.4); mark('paloma',(.32,-.1,2.12)); mark('cielo',(.6,30,14)); light('AREA',(.6,-1.2,7),(.2,.05,.6),190 if not night else 260,(1,.93,.78),1.0)
    if night: torchpole(-2.5,6.2,z(-2.5,6.2),1.8,140); torchpole(2.6,6.2,z(2.6,6.2),1.8,140); light('AREA',(-3,-7,4),(0,0,.6),110,(.72,.84,1),3)
    cam((.05,-7.6,1.25),(.05,0,1.22),41,8.0,6.3)
def getsemani3(night=False):
    reset(); HAZE[0]=('#22365c' if night else '#3d557e',200,.6,.55)
    w=skynight(moon=(40,-126),mst=1.3 if night else 2.0,low='#2a4877' if night else '#3d5a8c',high='#070e22' if night else '#0f1c40',stars=1.2,cloud=.35 if not night else .2); moon(w,(-.21,1,.112),.99988,5); glow(w,(-.21,1,.112),'#a9c4f2',420,.5); mark('luna',(-210,1000,112))
    h=ladera(.45,4,6,6); z=seat(h); jeru(night,70,170,-95,70,-13,120,6)
    olivo(-4.7,1.9,z(-4.7,1.9)-.1,1.15,3); olivo(4.9,2.6,z(4.9,2.6)-.1,1.25,8); olivo(8.8,6.5,z(8.8,6.5),1.3,5,.6); olivo(-9,7,z(-9,7),1.2,6,.6)
    rk=rock('#7c7468','#aaa192',1.1,.2); boulder((.95,.10,z(.95,.1)+.28),(.72,.55,.46),rk,5,10,5,.5)
    who('kneelpray',.02,-.05,72,z(0,0),0,**JES); mark('jesus',(.1,0,1.3)); light('SPOT' if False else 'AREA',(-1.6,-1.6,7.5),(.1,0,.8),330,(.84,.92,1),.9)
    for n,x,y,r,k in [('sleep',3.05,1.35,-30,2),('sleep',4.05,.85,-48,8),('sleep',2.75,.15,-20,4)]: who(n,x,y,r,z(x,y),k)
    for x,y,s in ((-14,22,1),(-11.6,23.5,1),(-9.4,22.4,1),(-7.2,24,1)): who('walk',x,y,30,z(x,y),int(x),lo=True); torchpole(x+.5,y-.3,z(x,y),2.2,60)
    light('AREA',(4,-7,3.6),(1.6,0,.8),75 if night else 130,(.72,.84,1),3)
    cam((0,-9.0,1.5),(0,0,1.28),44,9.2,6.3)
def tumbavacia3(night=False):
    reset(); HAZE[0]=('#e2b394' if not night else '#2a3f68',170,.65,.6 if not night else .5)
    if night: w=skynight(moon=(24,-120),mst=1.0,low='#4a5f92',high='#0a1330',stars=1.0,glow='#c98a7a',amb=1.2)
    else: w,*_=skyday(elev=11,rot=-62,st=.12,cloud=.5,sun=4.6,scol=(1,.70,.42),grad=[(0,'#ffcf95'),(.10,'#f3b79a'),(.32,'#9fb0cf'),(1,'#4a6ea8')],ccol='#ffd9b8',cdark='#a98f9c',seed=2.2)
    glow(w,(-.62,1,.06),'#ffc27a',12,.8 if not night else .18)
    h=lambda X,Y:(fbm(X*.3+5,Y*.3,3,6)-.5)*.30+(fbm(X*1.5,Y*1.5,7,4)-.5)*.08; grid(-34,34,-9,60,420,380,h,earth('#86704a','#ad946a','#66743a',.42,.7)); z=seat(h); rocks(120,(-9,9,-5,3),h,rock('#8d7f6c','#c0b096',1.1,.15),(.03,.22),5); grass(3400,(-11,3,-6,12),h,'#6f7c38',.17,5,col2='#b5a65c'); flores(h,700)
    cx,cz=1.55,1.08
    def f(X,Z):
        d=np.sqrt(((X-cx)/.72)**2+((Z-cz)/1.02)**2); o=1/(1+np.exp((d-1)*26)); return (fbm(X*.7,Z*.7,11,7)-.5)*1.5+(fbm(X*3,Z*3,12,5,True)-.5)*.22-.55*(Z/5)-.0+.9*np.clip((-1.3-X)/1.6,0,2)**1.6+o*2.6+(.0)
    wall(-3.2,9.5,-.3,6.5,f,rock('#8f7a5e','#c9b08a',.8,.3),620,380,2.6); box((cx,6.2,1.2),(4,.3,4),rock('#8f7a5e','#b89f78',1,.2),0)
    o=lathe([(.001,-.17),(1.02,-.17),(1.10,-.12),(1.10,.12),(1.02,.17),(.001,.17)],(0,0,0),rock('#9a8a72','#cbbb9c',1.6,.12),64); o.data.transform(Matrix.Translation((3.35,1.55,1.08))@Matrix.Rotation(.10,4,'Z')@Matrix.Rotation(1.5708-.10,4,'X'))
    light('POINT',(cx,3.7,1.35),e=150 if not night else 190,col=(1,.88,.62),size=.35); light('POINT',(cx-.2,2.4,1.6),e=9,col=(1,.9,.7),size=.3); mark('luz',(cx,2.6,1.15)); box((cx+.5,4.6,.45),(1.8,.7,.5),rock('#a08e72','#cdbb98',2,.1),.03); fb=fabric('#f2ead6'); boulder((cx+.3,4.3,.76),(.42,.16,.07),fb,3,0,5,.4)
    boulder((2.72,.55,z(2.7,.5)+.20),(.42,.34,.34),rock('#8d7f6c','#c0b096',1.1,.15),6,0,5,.4)
    A=dict(tunic='#fbf7ec',aba='#fbf7ec',belt='#e8c878',haircol='#7a5a34',tone='#d8a884',hd=.9); e=who('jspeak',.55,1.15,-28,z(.5,1.1),0,**A); mark('angel',(.55,1.15,1.35)); light('AREA',(.0,-.9,2.8),(.55,1.15,1.1),42,(1,.95,.82),.7)
    e=who('womA',-1.15,.15,122,z(-1.15,.15),0,tunic='#a88f9c',veil='#4a6a94'); q=who('womkneel',-.45,-.55,146,z(-.45,-.55),1,tunic='#8a463c',veil='#86423a'); who('womA',-2.05,-.35,116,z(-2,-.3),3,tunic='#c9b58c',veil='#8a7a4a')
    jar(-1.75,.42,z(-1.75,.42),.55); jar(-2.55,.25,z(-2.5,.2),.48,'#8a6a4a')
    for x,y,s,k in ((-6.4,3.6,1.1,3),(-9.5,8.5,1.4,5),(-5.2,11,1.3,7)): olivo(x,y,z(x,y),s,k,.8)
    hm=lambda X,Y:-3+fbm(X*.012+4,Y*.012,5,8)**1.5*34*np.clip((Y-60)/60,0,1); grid(-260,200,56,300,240,140,hm,earth('#8a7650','#a8925f','#66703c',.4,.05))
    if night: torchpole(-3.2,.6,z(-3.2,.6),1.6,80); light('AREA',(-3,-7,3.6),(0,0,1),75,(.8,.86,1),3)
    else: light('AREA',(-3,-7,3.6),(0,0,1),150,(1,.88,.74),3)
    cam((-.1,-8.6,1.55),(.05,0,1.42),42,8.9,6.3)
def nicodemo3(night=False):
    reset(); HAZE[0]=('#22365c' if night else '#8a6a7e',240,.6,.5)
    if night: w=skynight(moon=(34,-128),mst=.9,low='#2a4877',high='#070e22',stars=1.4,cloud=.25); moon(w,(-.075,1,.112),.99988,5); glow(w,(-.075,1,.112),'#a9c4f2',420,.5)
    else: w=dusk(-30)
    mark('luna',(-75,1000,112)); jeru(True,34,215,-90,95,-10,250,9)
    fl=ashlar('#a58f6a',.7,.7,.016,.5,axis='xy',var=.12); grid(-8,8,-9,4.2,260,220,lambda X,Y:(fbm(X*2,Y*2,5,4)-.5)*.03,fl); pl=plaster('#bfa57c'); box((0,4.3,.42),(16,.42,.84),pl,.04); box((-7.6,-1,.42),(.42,11,.84),pl,.04); box((7.6,-1,.42),(.42,11,.84),pl,.04); box((0,4.3,.87),(16.2,.52,.08),ashlar('#cdb78e',.6,.5,.012,.5),.02)
    box((5.6,2.2,1.6),(3.4,3.4,3.2),pl,.05); box((4.3,.46,1.05),(1.0,.10,2.1),ashlar('#4a3220',.16,9,.012,.4,var=.12),.01); [box((x,.40,z_),(w_,.16,h_),ashlar('#cdb78e',.6,.5,.012,.5),.02) for x,z_,w_,h_ in ((3.72,1.05,.16,2.1),(4.88,1.05,.16,2.1),(4.3,2.2,1.4,.2))]
    wd=simple('#5a4128',.8); [lathe([(.05,0),(.04,2.75)],(x,y,0),wd,12) for x,y in ((-4.6,-.4),(-4.6,3.4),(-1.5,3.4))]; li=fabric('#c9a878'); linen(-4.6,3.4,-1.5,3.4,2.65,li); 
    o=grid(-4.75,-1.3,-.5,3.5,90,70,lambda X,Y:2.72-.30*np.sin(np.pi*(X+4.75)/3.45)*np.sin(np.pi*(Y+.5)/4)+.03*np.sin(X*7+Y*2),fabric('#d9c49a'),'tent')
    rg=fabric('#7a2f36'); box((0,.35,.012),(4.4,2.4,.02),rg,.005); st=ashlar('#8a623c',2.2,.2,.01,.45,axis='xy'); 
    for x in (-1.0,1.05): box((x,.78 if x<0 else .82,.22),(.80,.60,.44),st,.03); box((x,.78,.47),(.78,.58,.08),fabric('#8a5a34'),.03)
    who('sitspeak',-1.0,.56,48,.05,0,**JES); who('sitting',1.05,.6,-52,.05,0,tunic='#d8ccb4',aba='#3a3f74',belt='#c9962e',haircol='#a39a8c',tone='#a87650',hd=.9)
    box((.02,.42,.28),(.52,.52,.06),st,.02); [lathe([(.03,0),(.03,.28)],(.02+a*.2,.42+b*.2,0),wd,8) for a in(-1,1) for b in(-1,1)]; lampobj((.02,.38,.31),2.4,True,120); light('POINT',(.02,.25,.95),e=26,col=(1,.72,.38),size=.12); lampobj((-6.0,4.25,.92),2.2,True,40); lampobj((2.6,4.25,.92),2.2,True,40); jar(3.05,3.2,0,1.15); jar(2.55,3.45,0,.9,'#8a6a4a')
    for i in range(3): lathe([(.001,-.2),(.035,-.2),(.035,.2),(.001,.2)],(0,0,0),plaster('#e6d3a6',.9),18).data.transform(Matrix.Translation((1.75,.35+.1*i,.05+.0*i))@Matrix.Rotation(.3*i,4,'Z')@Matrix.Rotation(1.5708,4,'Y'))
    light('AREA',(0,-6.5,3.2),(0,.4,.9),70 if night else 95,(1,.78,.55),3); light('AREA',(-4,-4,5),(0,.4,.9),60 if night else 40,(.68,.8,1),2)
    cam((0,-7.6,1.55),(.05,0,1.18),43,7.9,6.3)
def samaritana3(night=False):
    reset(); HAZE[0]=HZ(night,'#c3ccd4',a=420,s=.7)
    if night: w=dusk(-60)
    else: w,*_=skyday(elev=52,rot=-120,st=.12,cloud=.42,sun=5.0,scol=(1,.92,.76),seed=7.7)
    h=ladera(.35,6,5,6); z=seat(h); st=ashlar('#b7a07a',.42,.24,.02,.45,axis='xz',var=.22); rk=rock('#8d7f6c','#c4b498',1.2,.15)
    # campos y montes Gerizim y Ebal
    r=np.random.RandomState(4)
    hm=lambda X,Y:-24+58*np.exp(-(((X+95)/75)**2+((Y-330)/70)**2))+66*np.exp(-(((X-105)/80)**2+((Y-350)/70)**2))+(fbm(X*.02,Y*.02,3,7)-.5)*16; grid(-380,380,70,560,420,300,hm,earth('#8d7c50','#b09c68','#6b7a3e',.42,.05))
    for i in range(9): x,y=-60+15*i+r.uniform(-3,3),r.uniform(80,130); zz=float(hm(np.array(x),np.array(y))); grid(x-8,x+8,y-9,y+9,12,12,lambda X,Y:hm(X,Y)+.25,earth(*(('#c9a548','#dcc070') if i%2 else ('#6f8a3c','#8aa04c')),'#8a8a40',.1,.4),'camp')
    cs=[plaster('#d6c096'),plaster('#c4aa7e')]
    for i in range(40): x,y=r.uniform(-28,30),r.uniform(170,215); zz=float(hm(np.array(x),np.array(y))); s=r.uniform(5,8); box((x,y,zz+s*.3),(s,s,s*.8),cs[i%2],0,r.uniform(-9,9))
    # pozo de Jacob
    x0,y0=.35,.55; zz=z(x0,y0); o=lathe([(.98,-.2),(1.0,.0),(.98,.66),(1.06,.68),(1.08,.80),(.62,.80),(.60,.62),(.58,-.2)],(x0,y0,zz),st,64,smooth=False); mesh('ag',[(x0+.6*math.cos(a),y0+.6*math.sin(a),zz+.30) for a in np.linspace(0,6.283,33)[:-1]],[tuple(range(32))],simple('#0a1418',.05)); grid(x0-2.4,x0+2.2,y0-1.9,y0+1.8,40,40,lambda X,Y:h(X,Y)*0+zz+.03+.02*(fbm(X*3,Y*3,2,3)-.5),ashlar('#a8946e',.6,.45,.03,.45,axis='xy',var=.2))
    wd=rock('#5a3e28','#7a5a3c',5,.2); [lathe([(.06,0),(.05,2.35)],(x0+s*1.02,y0+.15,zz),wd,14) for s in (-1,1)]; o=lathe([(.055,-1.25),(.055,1.25)],(0,0,0),wd,14); o.data.transform(Matrix.Translation((x0,y0+.15,zz+2.28))@Matrix.Rotation(1.5708,4,'Y')); rp=rock('#a98a58','#cbb07c',9,.1); o=lathe([(.09,-.18),(.09,.18)],(0,0,0),rp,20); o.data.transform(Matrix.Translation((x0,y0+.15,zz+2.28))@Matrix.Rotation(1.5708,4,'Y')); lathe([(.012,0),(.012,1.5)],(x0+.05,y0+.06,zz+.75),rp,8); lathe([(.001,0),(.12,0),(.14,.22),(.13,.22)],(x0+.05,y0+.06,zz+.60),ashlar('#7a5432',.06,9,.004,.4),24)
    boulder((-1.15,.35,zz+.20),(.46,.36,.30),rk,3,20,5,.4); who('sitspeak',-1.15,.10,44,zz+.05,0,**JES)
    e=who('womA',1.95,.05,-58,zz+.03,0,tunic='#b8623c',veil='#d9b25a',belt='#3f5a6a',haircol='#1d120a',tone='#a8704a',hd=.95); bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; q=e.matrix_world@((Vector(c['wrist.L'])+Vector(c['wrist.R']))/2+Vector((0,-.10,-.10))); ATT[0]=e['ii']; jar(q.x,q.y,q.z-.02,.62); ATT[0]=None
    jar(x0+.72,y0-.52,zz+.80,.5,'#8a5a3a'); jar(2.75,.75,zz,.95)
    for i,(x,y) in enumerate([(-7.6,16),(-6.6,16.6),(-8.7,17),(-5.7,17.6),(-9.6,18)]): who('walk',x,y,24,z(x,y),i,lo=True)
    tree((-5.6,2.6,z(-5.6,2.6)),4.8,3.8,6,leaf='#5f7436',leaf2='#94a35a',leaves=52000,ls=.07,tw=.4,gnarl=.5,lw=.26); olivo(6.7,4.2,z(6.7,4.2),1.1,4)
    if night: torchpole(-2.35,1.15,zz,1.7,110); torchpole(3.05,1.4,zz,1.7,110); light('AREA',(0,-7,3.4),(0,0,1),90,(1,.80,.58),3)
    else: light('AREA',(-2,-7,3.4),(0,0,1),260,(1,.94,.84),4)
    cam((.1,-8.2,1.6),(.15,0,1.32),43,8.4,6.3)
def lavapies3(night=False):
    reset(); HAZE[0]=None
    if night: skynight(moon=(24,16),mst=.25,low='#2a4877',high='#070e22',stars=1.2)
    else: dusk(12); HAZE[0]=None
    pl=plaster('#b8966a'); st=ashlar('#bfa077',.8,.38,.014,.5); fl=ashlar('#8f7350',.75,.75,.014,.5,axis='xy',var=.1); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.38; grid(-9,9,-9,7,2,2,lambda X,Y:X*0,fl)
    for a,b in ((-9,-5.0),(-3.6,1.6),(3.0,9)): box(((a+b)/2,4.4,2.0),(b-a,.5,4.0),pl,.02)
    for a,b in ((-5.0,-3.6),(1.6,3.0)): box(((a+b)/2,4.4,.62),(b-a,.5,1.24),pl,.02); box(((a+b)/2,4.4,3.55),(b-a,.5,.9),pl,.02); box(((a+b)/2,4.3,1.27),(b-a+.2,.7,.08),st,.02); [box(((a+b)/2+s*((b-a)/2+.07),4.12,2.2),(.14,.12,1.9),st,.01) for s in(-1,1)]; box(((a+b)/2,4.12,3.17),(b-a+.4,.12,.18),st,.01)
    [box((x,0,2),(.4,14,4),pl,.02) for x in (-6.6,6.6)]; wd=ashlar('#54371f',.32,9,.02,.4,var=.12); [box((x,0,3.72),(.24,12,.26),wd,.02) for x in np.arange(-6,6.4,1.5)]; box((0,0,3.92),(14,13,.12),ashlar('#6a4a2e',.24,9,.012,.4,axis='xy'),0)
    jeru(True,30,110,-60,60,-6,110,5,muro=False,templo=False,cols=('#a89070','#947a58','#b8a07c'))
    # mesa baja puesta
    tw=ashlar('#6a4426',2.4,.2,.01,.5,axis='xy'); box((-.6,2.55,.36),(5.6,1.0,.08),tw,.02); [box((-.6+a*2.6,2.55+b*.38,.16),(.09,.09,.34),tw,.01) for a in(-1,0,1) for b in(-1,1)]; cl=plaster('#a5633a'); br_=plaster('#c08a4c')
    for i in range(7): x=-2.9+.8*i; lathe([(.001,.0),(.05,0),(.055,.012),(.02,.03),(.02,.06),(.06,.09),(.065,.15),(.058,.15),(.05,.09),(.001,.08)],(x,2.35+.2*(i%2),.40),cl,24); boulder((x+.35,2.6-.12*(i%2),.44),(.13,.11,.045),br_,i,0,4,.4); 
    lampobj((-1.8,2.6,.40),2.2,True,55); lampobj((.8,2.7,.40),2.2,True,55)
    # Pedro sentado y Jesús lavando
    sb=ashlar('#7a5432',.3,9,.012,.45); box((1.35,.52,.21),(.78,.52,.42),sb,.03); who('sitspeak',1.35,.30,-62,.03,0,tunic='#c9b78e',aba='#4f6078',belt='#4a2f1c',haircol='#6a6055',tone='#a8744c',hd=.95)
    j=who('jwash',-.10,-.12,66,0,0,tunic='#efe8d6',belt='#e9e0c8',haircol='#2e1c10',tone='#ad7a54',hd=.9); bs=simple('#a8804a',.35,.85); lathe([(.001,.02),(.16,.02),(.27,.12),(.31,.17),(.29,.17),(.24,.11),(.14,.045),(.001,.045)],(.72,.02,0),bs,56); mesh('agua',[(.72+.255*math.cos(a),.02+.255*math.sin(a),.125) for a in np.linspace(0,6.283,33)[:-1]],[tuple(range(32))],water('#6a8a8a',.04,8,.4,.02)); mark('agua',(.72,.02,.15))
    jar(-.95,.55,0,.8,'#a5633a')
    for n,x,y,r,k in [('sitspeak',2.45,1.0,-58,2),('sitting',3.45,.85,-62,5),('manC',4.3,1.7,-55,7),('manB',2.65,2.2,-40,3),('publican',-1.75,1.25,40,9),('sitting',-2.75,.75,62,1),('manA',-3.35,1.75,50,4),('orator',-4.35,.7,64,6),('manB',.35,3.6,0,8),('manC',-1.6,3.6,5,0),('manA',-3.0,3.55,12,5)]:
        if n.startswith('sit'): box((x,y+.22,.21),(.72,.5,.42),sb,.03); q=.03
        else: q=0
        who(n if n!='orator' else 'manA',x,y,r,q,k)
    [lampobj((x,4.05,1.32),2.2,True,40) for x in (-3.0,3.4)]
    light('AREA',(-1,-6.4,3.2),(.3,.3,.8),270 if night else 330,(1,.84,.64),3); light('POINT',(.5,-1.2,2.2),e=30,col=(1,.8,.55),size=.3)
    cam((.1,-7.4,1.45),(.15,0,1.18),42,7.8,6.3)
