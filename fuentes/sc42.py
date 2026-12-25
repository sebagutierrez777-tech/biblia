from sc41 import *
def leyromana3(night=False):
    inte(night,'#d0b890','#2f4a6a',ven=((-1.3,1.3),),cols=(-3.0,3.0),lam=(-2.2,2.2),tap=('#6a3a30','#b8985a')); tw=TW[0]; box((0,1.55,.95),(1.5,.6,.08),tw,.02); box((0,1.6,.46),(.5,.4,.92),tw,.03); rolloab(0,1.5,1.0,1.1,0,.35); mark('rollo',(0,1.45,1.05))
    R=P('maestro=V:jspeak 0 2.15 0 0 a=azul b=oro h=cano; pablo=V:jreach 1.35 1.15 -56 3 a=verde h=gcan; judio=V:manC -1.35 1.2 50 5 a=mora h=osc; joven=jpray -2.05 .8 52 2 t=crema'); llave((-1.4,-1.0,4.1),(0,1.4,1.3),120)
    for i,(x,y) in enumerate(((-3.1,1.4),(-2.6,.35),(2.4,.5),(3.1,1.45))): banca(x,y+.22,.7)
    P('sitting -3.1 1.12 48 4 z=.05; sitspeak -2.6 .08 50 6 z=.05; sitting 2.4 .22 -50 2 z=.05 h=cano; sitspeak 3.1 1.17 -50 7 z=.05; manB 3.75 .7 -54 8; manC -3.85 .75 56 1; manC 4.5 1.2 -56 5; jopen -4.6 1.2 58 9; sitblind .75 .3 -26 3; childsit -.75 .25 22 1'); cint(night,0,7.3,1.36,dia=(0,3.3,2.9))
def ondamar3(night=False):
    z=cost(night,3.2,14,mont=False); 
    if not night: HAZE[0]=HZ(night,'#8a98a8',a=260,s=.8)
    oleaje(night,1.25,'#2c5a66',5,60,-1.48,.08,True); R=P('firme=V:jbless -.15 1.0 -10 0 a=azul h=cast; hijo=childA .55 .75 -20 1; duda=bow 1.95 .75 -60 3 t=crema a=pardo; esposa=womA -.85 .85 14 1 t=rosa v=blanco; cae=kneelpray -2.0 .7 60 5 t=arena',z)
    barca(3.9,3.1,24,.62,night,-.28,True); barca(-5.4,4.4,-20,.5,night,-.35,True); wd=rock('#6a4a2e','#9a7248',5,.2); [tubo3([(x,1.5,z(x,1.5)),(x+.1,1.5,z(x,1.5)+1.5)],lambda t:.05,wd,8) for x in (-3.4,-4.3)]; llave((-1.6,-1.4,4.8),(-.1,1,1.3),170); mark('mar',(1.5,5,.2))
    P('manB -2.8 1.05 54 6; womA -3.7 .7 58 2; womA 2.9 .75 -56 4; manC 4.0 .8 -58 7; sitblind -2.9 .1 54 8; womkneel 1.2 .15 -36 3',z); cierre(night,190,150,0,1.50,c=(.95,.95,1))
def feobras3(night=False):
    cal(night,9.1,'o','p'); fb=fabric('#7a8ab0','#c8d0e0',9); R=P('da=V:jreach -.65 1.0 56 0 a=verde h=cast; pobre=bow .45 .75 -50 3 t=arena h=osc c=#a06c48; hijo=childB 1.05 .55 -50 2 t=arena; mujer=womA -1.55 1.15 50 1 t=rosa v=blanco; vacio=V:jopen 2.0 1.15 -50 5 a=mora h=osc; pide=womkneel 1.45 .15 -46 2 t=gris v=gris'); q=mano(R['da'],'R',(0,-.08,.02)); pegado(R['da'],lambda:[boulder((q.x,q.y-.06,q.z+.05*i),(.22,.15,.045),(fb,fabric('#b8623c'))[i],i,0,4,.2) for i in range(2)]); m=mano(R['mujer'],'R',(0,-.07,.02)); pegado(R['mujer'],lambda:boulder(tuple(m),(.14,.11,.055),plaster('#c89a58'),3,0,4,.35)); collar(R['vacio']); mark('pan',tuple(m)); mesa(-2.75,1.55,1.3,.6); panes(-2.75,1.5,.67,4); cesta(-2.0,.35,0,'pan'); saco(-3.2,.8); jar(-2.35,1.55,.67,.45); llave((-1.6,-1.4,5),(0,.9,1.2),170)
    coro(41,None,3,4,2.95,.8,'mira'); ant(night,-1.2,2.7,y=2.5); cierre(night,290,195,0,1.40)
def peregrinos3(night=False):
    z=ext(night,9.7,12,.55,'#dcc8a8',.35,46,cas=((-6.4,5.0,3.3,'p'),),arb=((5.8,4.6,1.3),)); st=ashlar('#b89a6c',.85,.42,.02,.5,var=.18); f_=earth('#b8986a','#d8bc8a','#a8885a',0,.9); V=[]; ys=np.linspace(-6,26,90)
    for y in ys: c=.4+.9*math.sin(y*.22)+.03*y; w_=1.15-.018*y; V+=[(c-w_,y,z(c-w_,y)+.02),(c+w_,y,z(c+w_,y)+.02)]
    mesh('senda',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(89)],f_)
    R=P('ciñe=V:manC -.45 1.05 24 0 t=blanco a=azul h=cast; madre=womA .45 1.0 -20 1 t=rosa v=blanco b=oro; hijo=childA .05 .45 2 1; anciano=V:jspeak -1.35 1.2 36 5 a=pardo h=cano; joven=manB 1.3 1.25 -34 3 t=crema',z); [staff(R[k],'R',1.6) for k in ('ciñe','anciano')]; bg=fabric('#7a5a3a'); [boulder((x,y,z(x,y)+.15),(.24,.18,.17),bg,i,0,5,.3) for i,(x,y) in enumerate(((-.95,.35),(1.0,.4),(1.35,.55)))]; animal('asno',2.6,1.9,z(2.6,1.9),-58,.95,'#8a7a68',.25); light('AREA',(2.5,5.0,5.0),(0,1,1.2),300 if night else 420,(.78,.86,1) if night else (1,.80,.52),1.3); llave((-1.7,-1.4,4.8),(-.1,1,1.2),150)
    P('womA -2.2 .85 48 2 t=verde v=blanco; manB -2.95 1.2 52 6; womA -3.7 .75 56 4; sitblind -2.55 .05 50 7; womA 3.6 .85 -54 3; manC 4.4 1.15 -58 8; childB 1.95 .55 -46 2',z); (fogata(-1.9,2.3,z(-1.9,2.3),.95,120) if night else None); cierre(night,230,175,0,1.42,c=(1,.90,.74))
def falsosmaestros3(night=False):
    cal(night,4.6,'l','o'); st=ashlar('#c8b088',.8,.3,.02,.5,var=.12); box((1.35,1.5,.18),(1.7,1.1,.36),st,.03); R=P('falso=orator 1.35 1.45 -20 3 t=crema a=vino b=oro h=osc z=.36; cobra=V:jreach 2.45 1.0 -58 5 a=mostaza h=osc; engaña=womA .45 .95 58 1 t=rosa v=blanco; joven=manB .0 .55 56 6; fiel=V:jspeak -1.25 1.1 52 0 a=azul h=cano; guarda=womA -2.0 .8 54 2 t=cel v=blanco; niño=childA -1.65 .35 50 1'); collar(R['falso']); rollom(R['fiel'],.42) if False else None; mesa(3.2,.95,1.0,.55); monedas(3.15,.9,.68,26); mark('monedas',(3.15,.9,.75)); saco(3.85,.9,0,.7); llave((-1.5,-1.4,5),(0,1,1.3),160)
    P('publican 1.75 .35 -120 9; womA .75 .15 150 4; jpray -2.8 1.2 54 7; womkneel -2.65 .1 52 3; manC -3.55 .8 56 4; womA -4.3 1.15 60 5; manC 3.3 1.95 -40 8; womA 4.2 1.1 -58 6; sitblind -.55 .05 34 8'); ant(night,-1.7,2.75,y=2.6); cierre(night,290,195,0,1.48)
def andarluz3(night=False):
    reset(); HAZE[0]=None
    if night: skynight(moon=(28,24),mst=.5,low='#1c3460',high='#050a18',stars=1.8)
    else: w,*_=skyday(elev=5,rot=-150,cloud=.5,cs=.9,sun=2.4,scol=(1,.76,.48),grad=[(0,'#f6c088'),(.12,'#c08a86'),(.36,'#4a5a88'),(1,'#1a2a58')],ccol='#f0c8a0',cdark='#4a4668',seed=5.5,cloudst=.9)
    f=lambda X,Y:(fbm(X*.3+4,Y*.3,3,6)-.5)*.4; grid(-60,60,-9,90,520,460,f,earth('#5a5040','#8a7a5a','#4f5a38',.3,.9)); z=seat(f); montes(('#4a4650','#7a6a68','#4a5048'),.2,44,y0=55,z0=-4); 
    R=P('juan=V:manC 0 1.1 8 0 t=blanco a=mora h=cano b=oro s=1.08; uno=womA .95 1.0 -30 1 t=rosa v=blanco; dos=manC -.95 1.05 30 3 t=crema a=azul h=cast; hijo=childA .45 .45 -12 1; tres=jpray 1.75 1.2 -40 4 t=crema; cuatro=womA -1.8 .8 44 2 t=verde v=crema',z); lamano(R['juan'],'R',210 if night else 120); llave((-1.2,-1.6,3.6),(0,1,1.2),60,c=(1,.80,.50))
    P('manB -2.6 1.15 52 6; womkneel -2.4 .2 48 3; womA 2.6 .85 -48 5; manC 3.4 1.2 -54 7; sitblind 2.2 .1 -44 8; publican -3.4 .8 56 9; womA -4.2 1.15 60 1; manB 4.2 .85 -58 2',z); frente(night,150,46,(1,.84,.66) if not night else (.6,.7,1)); cam((0,-7.6,1.65),(0,0,1.44),41,8.4,6.3)
def probad3(night=False):
    inte(night,'#c9ae86','#3f5a4a',rep=-.1,lam=(-2.3,2.3)); mesa(0,1.35,1.7,.7); rolloab(0,1.3,.68,1.0); lam(.75,1.4,.67,60); R=P('anciano=V:sitspeak 0 2.0 0 0 a=azul h=cano z=.05; profeta=V:jbless 1.55 1.15 -54 3 a=verde h=cast; falso=V:jopen 2.35 .8 -54 5 a=vino h=osc t=crema; hermano=V:manC -1.45 1.2 50 4 a=pardo h=gcan; madre=womA -2.15 .85 52 1 t=rosa v=blanco'); banca(0,2.22,.8); collar(R['falso']); mark('rollo',(0,1.3,.75)); llave((-1.2,-.9,3.9),(0,1.5,1.2),120)
    P('jpray -2.95 1.2 52 7; womA -3.65 .8 56 3; sitblind -1.35 .3 36 6; childsit .65 .35 -20 1; womkneel 1.5 .2 -42 2; manB 3.15 1.2 -54 8; womA 3.9 .85 -56 4; manC 4.6 1.2 -58 1; manC -4.4 1.2 58 9'); cint(night,0,7.2,1.34)
def contender3(night=False):
    z=ext(night,6.9,20,.85,'#cfc4b0',.1,46,hi=900,cas=((6.8,5.6,3.3,'l'),)); bk=rock('#4a3c30','#7a6654',5,.6); r=np.random.RandomState(5)
    def seco(x,y,H,sd):
        rr=np.random.RandomState(sd); zz=z(x,y)
        def rama(p,d,L,w,n):
            q=p+d*L; tubo3([tuple(p),tuple(p+d*L*.5+Vector((rr.normal(0,.04),0,rr.normal(0,.04)))),tuple(q)],lambda t:w*(1-.42*t),bk,8,'tronco')
            if n: [rama(q,(d+Vector((rr.normal(0,.62),rr.normal(0,.45),rr.uniform(-.1,.45)))).normalized(),L*rr.uniform(.6,.8),w*.58,n-1) for _ in range(3 if n>1 else 2)]
        rama(Vector((x,y,zz-.1)),Vector((rr.normal(0,.08),0,1)).normalized(),H*.36,.13*H/3,4)
    seco(-3.6,3.0,3.4,3); seco(2.9,3.4,3.6,8); seco(-6.0,5.0,3.8,5); seco(.2,6.5,3.6,9); [boulder((r.uniform(-6,6),r.uniform(1.6,5),z(0,3)+.03),(.05,.04,.008),simple('#a8783a',.8),i%5,0,2,.3) for i in range(160)]
    tb=rock('#7a6650','#a89070',2,.4); boulder((-.35,1.6,z(-.3,1.6)+.16),(.55,.40,.28),tb,3,0,5,.3); R=P('judas=V:jspeak -.1 1.05 10 0 a=azul h=cast; uno=V:manC -1.15 1.1 38 4 a=verde h=osc; dos=womA .95 .95 -34 1 t=rosa v=blanco; tres=jpray 1.75 1.2 -42 3 t=crema; cuatro=kneelpray -.75 .3 30 6 t=arena',z); llave((-1.7,-1.4,4.8),(-.1,1,1.3),165)
    coro(17,z,3,3,2.4,.8,'oye'); (fogata(.55,2.2,z(.5,2.2),1.0,140) if night else None); cierre(night,220,165,0,1.46,c=(1,.92,.82))
