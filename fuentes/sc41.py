from kit import *
def adopcion3(night=False):
    inte(night,'#d2bc94','#5a3a5a',cols=(-2.2,2.2),lam=(-1.1,1.1)); mesa(1.25,1.15,1.3,.6); rolloab(1.2,1.1,.68,.7); lam(1.75,1.2,.67,50); 
    R=P('padre=V:abrazo -.42 1.0 78 0 a=mora t=blanco b=oro; hijo=childA .02 .82 -70 1 s=1.22 t=blanco b=oro; madre=womA -1.15 1.2 48 1 t=rosa v=blanco b=oro; escriba=V:jspeak 2.15 1.3 -44 2 a=verde h=gcan; V:manC -1.95 1.35 46 4 a=azul; V:jbless .55 2.1 -4 7 a=ocre h=cano'); llave((-1.4,-1.0,4.1),(-.1,1,1.2),130)
    coro(4,None,3,3,2.7,m='fiesta'); cint(night)
def uncuerpo3(night=False):
    cal(night,6.4,'p','l'); mesa(1.75,1.25,1.5,.6); panes(1.6,1.2,.67,4); jar(2.25,1.25,.67,.45); [ (planta(x,3.0,.42,.5,i,1500),lathe([(.24,0),(.30,.05),(.34,.42),(.30,.42),(.001,.3)],(x,3.0,0),plaster('#a5633a'),30)) for i,x in enumerate((-3.4,3.3))]
    R=P('maestro=V:jspeak 0 1.35 6 0 a=azul; sirve=jreach 1.15 1.05 -40 3 t=lino a=verde; ayuda=womkneel -1.15 .55 52 1 t=rosa v=blanco; anciano=sitblind -.62 .35 -40 8 t=arena h=cano; canta=sitharp -1.95 1.0 40 3 t=crema a=pardo h=osc; ora=V:jbless -2.75 1.25 46 5 a=mora; childsit .45 .3 -14 1; womA .75 1.95 -12 2'); lira(R['canta'],1.0); banca(-1.95,1.18,.6); rollom(R['maestro']) if False else None; llave((-1.7,-1.4,5),(0,1,1.3),160)
    coro(9,None,2,3,3.3,m='oye'); ant(night,-1.5,2.6); cierre(night,290,195,0,1.42)
def luminares3(night=False):
    cal(night,8.2,'l','p',osc=True)
    R=P('padre=manC -.35 1.05 20 0 t=blanco a=azul h=cast; madre=womA .5 .95 -14 1 t=rosa v=blanco b=oro; hijo=childA .05 .35 4 1; joven=manB 1.35 1.15 -26 3 t=crema; anciano=V:jspeak -1.25 1.15 30 5 a=verde; vecina=womA -2.1 .75 40 2 t=ocre v=crema; J1=manC 2.2 .8 -36 6; J2=womA 2.95 1.2 -42 4 t=cel v=blanco; J3=manC -2.9 1.15 46 7')
    for i,(n,sd) in enumerate((('padre','R'),('madre','L'),('joven','L'),('anciano','R'),('vecina','R'),('J1','L'),('J2','L'),('J3','R'))): lamano(R[n],sd,34 if night else 14)
    llave((-1.6,-1.4,5),(0,.9,1.2),70 if night else 170); P('publican -3.75 .8 52 9; womA 3.8 .8 -54 3; manB 4.4 1.2 -58 8; manC -4.5 1.15 58 2'); (frente(night,280,46,(1,.94,.82) if not night else (.7,.8,1)),cam((0,-7.8,1.65),(0,0,1.42),41,8.5,6.3))
def epafras3(night=False):
    z=ext(night,4.4,14,.6,'#dcc4a0',.5,46,reb=((4.4,3.4),(5.4,4.2),(3.6,4.6)),arb=((-5.0,3.6,1.3),(6.8,4.4,1.2))); wl=['p','l','b','o']; _=[house(x,y,3.4,3.2,2.6,plaster(c),-.6,r_) for x,y,c,r_ in ((-3.5,24,'#dcc8a4',8),(1.0,27,'#c9a878',0),(5.0,25,'#e0d0ae',-8),(9.5,28,'#cdb48c',-10),(-8,27,'#d8c49c',10),(-1.5,32,'#e0d0ae',4),(13,31,'#d8c49c',-10))]; _=[house(x,y,3.6,3.2,h_,plaster(c),-.6,r_) for x,y,h_,c,r_ in ((-5.6,31,3.4,'#cdb48c',12),(3.2,34,4.2,'#dcc8a4',-4),(7.4,33,3.6,'#c9a878',-14),(-10,36,4.4,'#e0d0ae',6),(11,38,4.8,'#cdb48c',-12),(0,41,5.4,'#d8c49c',3))]
    boulder((-1.0,1.5,z(-1,1.5)-.05),(1.1,.7,.34),rock('#8a745a','#b89c78',1.6,.5),3,0,5,.3); R=P('epafras=V:kneelpray -.25 .95 30 0 t=blanco a=azul h=cast z=.05 s=1.12; uno=jpray 1.25 1.05 -38 3 t=crema; dos=womkneel 1.95 .65 -44 2 t=rosa v=blanco; tres=V:manC -1.7 1.1 44 5 a=verde',z); mark('epafras',(-.25,.9,1.2)); llave((-1.8,-1.4,4.8),(-.2,.9,1.0),170); light('AREA',(3.0,5.0,4.8),(-.2,.9,1),300 if night else 380,(.78,.86,1) if night else (1,.82,.56),1.2)
    coro(12,z,3,3,2.6,.9,'ora'); (fogata(.75,2.1,z(.7,2.1),.95,120) if night else None); cierre(night,220,165,0,1.36,c=(1,.90,.74))
def perseguidos3(night=False):
    cal(night,7.3,'l','p'); C=plaster('#cdb48c'); 
    R=P('padre=manC -.45 1.05 40 0 t=blanco a=azul h=cast; madre=womA -1.1 1.2 46 1 t=rosa v=blanco; hija=childA -.85 .45 40 1; anciano=V:jbless .25 1.25 -10 5 a=mora h=cano; ora=kneelpray -.05 .35 -24 6 t=crema; vieja=womkneel -1.6 .4 50 3 t=viuda v=gris')
    for i,(x,y,rz) in enumerate(((1.45,1.1,-54),(2.2,.75,-56),(3.0,1.2,-58))): guerrero(x,y,0,rz,1.03,i,'#8a8f98',tun='#8a2a22',lanza=i!=1,escudo=i==1,grebas=True)
    mark('soldado',(1.45,1.05,1.8)); P('jefe=V:jspeak 3.8 1.0 -58 4 t=blanco a=vino h=osc'); cadenas(.6,.62,0,9); mesa(-2.75,1.7,1.3,.6); box((-2.6,1.05,.05),(.9,.12,.06),ashlar('#6a4426',2,.2,.01,.5),.01,rz=.5); jar(-3.3,.9,0,.5); llave((-1.6,-1.4,5),(-.3,1,1.3),160)
    coro(21,None,4,2,2.35,m='triste'); P('manB 4.5 .6 -60 7'); ant(night,-2.0,.95,y=2.5); cierre(night,250,180,0,1.42)
def ancianas3(night=False):
    inte(night,'#d6c09a','#4f6a5a',rep=.2,lam=(-2.3,2.3),tap=('#6a3a30','#c09a5a')); banca(-.75,1.75,.8); banca(.95,1.75,.8); banca(-1.95,1.35,.7)
    R=P('anciana=womsit -.75 1.48 26 2 t=viuda v=blanco h=cano b=pardo z=.05; joven=womsit .95 1.48 -28 1 t=rosa v=crema z=.05; otra=womsit -1.95 1.1 44 3 t=verde v=blanco h=cano z=.05; hija=womA 1.95 1.35 -40 4 t=ocre v=blanco; nena=childsit .15 .55 -8 1; mama=womkneel 1.7 .55 -46 5 t=cel v=blanco'); bebe(R['mama']); rollom(R['anciana'],.42)
    ws=ashlar('#7a5230',.2,2,.01,.4); [box((x,2.75,1.15),(.09,.09,2.3),ws,.01) for x in (2.75,4.15)]; [box((3.45,2.75,zz),(1.5,.08,.09),ws,.01) for zz in (.35,2.2)]; box((3.45,2.72,1.5),(1.2,.02,1.3),fabric('#c8b48c','#8a4a3a',11),.004); mark('telar',(3.45,2.7,1.5)); cesta(-.35,.75,.02,('#b83a2e','#2f5f8a','#e6dcc4'),1,14,.075); llave((-1.4,-.9,3.9),(0,1.2,1.1),120)
    P('womA -2.9 1.5 48 6; womkneel -2.75 .45 50 7; womA 2.95 1.0 -50 0 t=mora v=crema; womA -3.7 1.0 54 3; V:manC 3.9 1.3 -54 4 a=pardo; childA -2.2 .15 46 2; womA 4.6 .85 -58 5'); cint(night,0,7.1,1.28)
def reposo3(night=False):
    z=ext(night,5.8,26,.5,'#d4cfb2',.6,44,flo=700,reb=((3.4,3.2),(4.3,3.9),(5.2,3.0),(-4.4,4.2)),arb=((6.6,5.0,1.3),)); X,Y=-.6,4.4; tree((X,Y,z(X,Y)-.1),8.2,5.0,11,leaf='#4f7f30',leaf2='#8fb552',leaves=60000,ls=.078,tw=.34,gnarl=.45,lw=.5)
    tk=rock('#7a6650','#a89070',2,.4); boulder((-.55,1.75,z(-.5,1.7)+.16),(.62,.42,.26),tk,3,0,5,.3); R=P('anciano=V:sitspeak -.55 1.45 12 0 a=azul h=cano z=.06; madre=womkneel .55 .95 -30 1 t=rosa v=blanco; hijo=childsit .05 .45 -8 1; padre=sitblind -1.45 .75 40 3 t=crema; hija=childA 1.15 1.45 -34 2',z); bebe(R['madre']); llave((-1.5,-1.4,4.6),(-.2,1.1,1.0),180)
    wk=rock('#5a3d26','#8a6440',6,.2); ir=simple('#8a8a8e',.4,.9); [ (tubo3([(1.75+.22*i,1.2,z(1.7,1.2)),(1.85+.22*i,1.75,z(1.7,1.7)+1.35)],lambda t:.018,wk,8),box((1.86+.22*i,1.78,z(1.7,1.7)+1.36),(.24,.05,.07),ir,.01)) for i in range(2)]; saco(2.35,1.35,z(2.3,1.3)); saco(2.75,1.6,z(2.7,1.6),.85); jar(-2.05,1.35,z(-2,1.3),.7); cesta(.75,.25,z(.7,.2),'pan')
    P('jpray -2.55 1.2 48 7; womA -3.2 .8 52 2 t=ocre v=blanco; sitblind -2.35 .1 46 5; manC 3.3 1.0 -52 4; womA 4.0 .7 -56 3; sitblind 2.55 .25 -50 8; manB 4.6 1.1 -58 6',z); (fogata(1.15,2.25,z(1.1,2.2),1.0,140) if night else None); cierre(night,280,185,0,1.42)
def velo3(night=False):
    reset(); HAZE[0]=None; skynight(moon=(28,14),mst=.3,low='#2a4877',high='#070e22',stars=1); fl=ashlar('#a8843c',1.1,1.1,.012,.5,axis='xy',var=.08); P_=fl.node_tree.nodes; grid(-9,9,-9,9,2,2,lambda X,Y:X*0,fl); box((0,8.4,2.6),(14,.3,5.4),simple('#c8963a',.35,.95),.02); box((0,0,5.3),(14,18,.14),ashlar('#6a4a2e',.3,9,.012,.4,axis='xy'),0); [box((s*7,0,2.6),(.3,18,5.3),simple('#b8863a',.4,.9),.02) for s in(-1,1)]
    [box((x,4.1,2.6),(1.35,.08,5.2),simple('#c8963a',.35,.95),.03) for x in np.arange(-6.2,7,1.4) if abs(x)>1.9]; vt=[fabric('#3f4a9a','#7a2f6a',13),fabric('#7a2f6a','#a8303a',11)]
    # el velo partido de arriba abajo, abierto a los lados
    for s in(-1,1):
        o=grid(-1.35,1.35,0,4.9,60,90,lambda X,Y:.16*np.sin(X*9)+.10*np.sin(X*4+Y*.4),vt[0]); V=np.array([v.co[:] for v in o.data.vertices]); 
        for v in o.data.vertices: t=v.co.y/4.9; u=(v.co.x+1.35)/2.7; v.co.x=(.35+u*(1.75-.35*(1-t)**2)) if True else 0; v.co.z*=.9
        o.data.transform(Matrix.Scale(s,4,Vector((1,0,0)))); o.data.transform(Matrix.Translation((0,3.55,.02))@Matrix.Rotation(1.5708,4,'X'))
    arkmodel(Vector((0,5.6,.0)),0,1.05) if False else None; box((0,5.9,.55),(1.7,.9,.9),simple('#d8a83a',.28,.97),.04); box((0,5.9,1.05),(1.84,1.02,.12),simple('#e0b448',.22,.97),.02); mark('arca',(0,5.6,1.4)); [alas3(Matrix.Translation((s*.45,5.9,.35))@Matrix.Rotation(-s*.5,4,'Z')@Matrix.Scale(.62,4),1.34,1.1,'#d8a83a','#e8b84a',.4) for s in(-1,1)] if False else None
    light('AREA',(0,6.6,4.8),(0,1.0,.6),900,(1,.90,.62),1.6); light('POINT',(0,5.2,2.2),None,260,(1,.88,.6),.6); R=P('hermano=V:raise 0 1.45 2 0 t=blanco a=azul h=cast; dos=kneelpray -.95 1.0 26 3 t=crema; tres=womkneel .95 .95 -26 1 t=rosa v=blanco'); llave((-1.5,-1.0,4.2),(0,1.2,1.3),90)
    coro(33,None,4,4,1.75,.85,'ora'); cint(night,0,7.6,1.62,430)
