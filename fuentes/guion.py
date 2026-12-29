"""Motor de guion corto: una línea por capítulo → escena 3D completa (día/noche).
libro cap | escenario | personajes | utilería | descripción | título | diálogo
personaje: rol:pose[@x,y[,rz]][!]   ! = figura principal (luz)   utilería: cosa[@x,y]"""
from sc84 import *
import zlib
ROL={'david':('V','t=blanco a=azul h=osc b=oro'),'davidv':('V','t=blanco a=azul h=cano b=oro'),'salmista':('V','t=blanco a=azul h=cano'),'asaf':('V','t=crema a=mora h=cano'),'core':('V','t=lino a=verde h=gcan'),'profeta':('V','t=tierra a=pardo h=cano'),'isaias':('V','t=blanco a=azul h=gcan'),'jeremias':('V','t=lino a=azul h=osc'),'ezequiel':('V','t=blanco a=ocre h=gcan'),'job':('V','t=gris h=gcan'),'moises':('V','t=blanco a=rojo h=cano'),'josue':('V','t=rub a=pardo h=osc'),'salomon':('V','t=blanco a=mora h=osc b=oro'),'rey':('V','t=mora a=rojo h=osc b=oro'),'reym':('V','t=negro a=vino h=osc b=oro'),'reina':('W','womA','t=mora v=blanco b=oro'),'jesus':('J',''),
'hombre':('V','%'),'joven':('V','% h=osc'),'viejo':('V','% h=cano'),'enemigo':('V','t=negro a=vino h=osc'),'rico':('V','t=vino a=oro h=osc b=oro'),'pobre':('V','t=gris h=osc'),'levita':('S',''),'pastor':('V','t=tierra a=pardo h=osc'),'mujer':('W','womA','%w'),'eva':('W','womA','t=rub'),'adan':('V','t=tierra h=osc'),'madre':('W','womA','%w'),'viuda':('W','womA','t=viuda v=gris'),'pedro':('V','t=blanco a=azul h=gcan'),'pilato':('V','t=blanco a=rojo h=gcan'),'novia':('W','womA','t=blanco v=blanco b=oro'),'anciana':('W','womA','t=gris v=blanco'),'niño':('N','childA',''),'niña':('N','childB',''),'soldado':('G',''),'romano':('G',''),'gigante':('G',''),'siervo':('M','manB','%'),'angel':('A',''),'enfermo':('V','t=gris a=gris h=osc')}
POS={'ora':'kneelpray','alza':'raise','habla':'orator','mira':'manC','llora':'publican','postra':'bow','lee':'jread','sienta':'sitspeak','toca':'sitharp','da':'jreach','bendice':'jbless','abre':'jopen','corre':'run','camina':'walk','abraza':'abrazo','baila':'dance','trabaja':'pull','siembra':'siembra','escribe':'sitwrite','suplica':'jpray','explica':'jspeak','carga':'manB','suelo':'sitblind','trompa':'trompa','piensa':'manB','trono':'sitspeak'}
WPOS={'ora':'womkneel','suplica':'womkneel','postra':'womkneel','llora':'womkneel','alza':'womalza','baila':'dance','sienta':'womsit','abraza':'womabraza','siembra':'siembra','da':'womda'}
BAJO=('kneelpray','womkneel','bow','sitblind','childsit')
CT=['t=crema a=verde','t=arena a=ocre','t=lino a=mora','t=blanco a=rojo','t=tierra a=azul','t=crema a=pardo','t=arena a=vino','t=lino a=agua','t=mostaza a=pardo','t=gris a=rojo']
CW=['t=rosa v=blanco','t=ocre v=blanco','t=cel v=blanco','t=mostaza v=blanco','t=gris v=crema','t=agua v=blanco','t=mora v=crema','t=rojo v=blanco']
def _h(night): return 'osc'
# ---------------- escenarios ----------------
def cueva_(night,sd):
    reset(); (skynight(moon=(20,22),mst=1.1,low='#2a4877',high='#060b1f',stars=2) if night else cielo(night,20,-60,.4,3.3+sd%7,'#e8d0a8',a=240)); HAZE[0]=None; rk=rock('#5a4a3c','#9a846a',1.4,.25); V=[];na,ny=160,70; q=sd%9
    for j in range(ny):
        yy=-1.8+7.2*j/(ny-1)
        for i in range(na): a=-.12+(math.pi+.24)*i/(na-1); n_=float(vnoise(np.array(math.cos(a)*2.4+15+q),np.array(yy*.8),3))*.5+float(vnoise(np.array(math.cos(a)*8+q),np.array(yy*3+math.sin(a)*4),5))*.18; V.append(((5.0-n_)*math.cos(a),yy,(3.7-n_)*max(0,math.sin(a))**.62-.05))
    mesh('fosa',V,[(j*na+i,j*na+i+1,(j+1)*na+i+1,(j+1)*na+i) for j in range(ny-1) for i in range(na-1)],rk); f=lambda X,Y:(fbm(X*.8,Y*.8,4,5)-.5)*.10; grid(-6,6,-6,5.6,240,240,f,earth('#5a4a3c','#8a7458','#5a4e3c',0,.9)); z=seat(f); grid(-20,20,4.6,60,200,240,lambda X,Y:(fbm(X*.2+4,Y*.2,3,6)-.5)*1.2*np.clip((Y-5)/3,0,1)-.06-.14*np.clip((Y-5)/3,0,1),earth('#8a6a4a','#c09a70','#7a7048',.2,.9)); montes(('#7a5e4a','#b08c6c','#6a5a48'),.1,26,y0=40,z0=-4); return z
def carcel_(night,sd):
    reset(); (skynight(moon=(-26,26),mst=.9,low='#2a4877',high='#060b1f',stars=1.4) if night else cielo(night,18,-60,.4,6.1,'#e8cca0',a=240)); HAZE[0]=None; st=ashlar('#8a785e',.9,.42,.02,.5,var=.2); grid(-12,12,-7,12,120,120,lambda X,Y:X*0,ashlar('#7a6a54',.8,.8,.014,.5,axis='xy',var=.18)); box((-5.2,3.7,2.2),(7.4,.8,4.4),st,.04); box((4.4,3.7,2.2),(6.0,.8,4.4),st,.04); box((-.05,3.7,.75),(3.1,.8,1.5),st,.04); box((-.05,3.7,3.9),(3.1,.8,1.0),st,.04); ir=simple('#3a3a40',.42,.9); [lathe([(.026,0),(.026,2.0)],(x,3.5,1.45),ir,8) for x in np.arange(-1.45,1.5,.3)]; paja((-2.6,1.2,.05),.9,900,3); return None
def arr(z): return (lambda x,y:0) if z is None else z
def SET(n,night,sd):
    r=np.random.RandomState(sd); el=[10,16,22,28,34][sd%5]; di=['#e0d0a8','#ecd0a4','#d6d2b2','#e8c8a0','#d2d4bc'][sd%5]; cl=.3+.1*(sd%5); A=lambda k,ys:[(float((-1)**(i+sd)*r.uniform(4.6,8)),float(r.uniform(*ys)),float(r.uniform(1.1,1.7))) for i in range(k)]; f=float(sd%97)+.3
    if n=='campo': return ext(night,f,el,cl,di,.5+.06*(sd%4),36+sd%14,flo=(0,500,1500)[sd%3],arb=A(2+sd%2,(5.5,10))),'ext'
    if n=='flores': return ext(night,f,el,cl,di,.7,34+sd%12,flo=3000,arb=A(2,(6,10))),'ext'
    if n=='pasto': z=ext(night,f,el,cl,di,.65,38,flo=700,arb=A(2,(6,11)),reb=[(float(r.uniform(-6,6)),float(r.uniform(3.4,7)))for _ in range(5+sd%4)]); return z,'ext'
    if n=='trigo': z=ext(night,f,el,cl,di,.35,42,arb=A(1,(8,11))); trigal(z,4600,-8,8,3.6,9.5,.9,'#d8b050',sd%20); return z,'ext'
    if n=='viña':
        z=ext(night,f,el,cl,di,.6,42,am=.8); wd=rock('#5a4030','#8a6a4a',5,.3)
        for yy,x0,x1 in ((3.6,-6,6.4),(5.8,-7.6,8),(8.2,-9,9.2)):
            for x in np.arange(x0,x1,1.6): zz=z(x,yy); lathe([(.05,0),(.045,1.4)],(x,yy+.1,zz),wd,8); tubo3([(x+.06,yy,zz),(x,yy-.03,zz+.45),(x+.1,yy,zz+1.1)],lambda t:.07*(1-.45*t),wd,8)
            [planta(x,yy,z(x,yy)+1.0,.30,int(abs(x)*7)%30,700,('#5a8a34','#6f9a3c')[int(abs(x)*3)%2],('#6a2a5a','#8a3a6a','#7aa04a')) for x in np.arange(x0,x1,.6)]
        return z,'ext'
    if n=='desierto': return desi(night,sd%90+1,el,cl,di,40+sd%14,(('#8a6a4a','#b8956c'),('#a08258','#ceb07c'),('#8a5a42','#b88a68'))[sd%3]),'ext'
    if n=='tiendas': z=desi(night,sd%90+1,el,cl,di,44); [tent(x,y,a,fabric(c),z(x,y),1.05) for x,y,a,c in ((-5.2,6.4,14,'#8a6a48'),(-1.2,9.6,-4,'#a88a60'),(3.4,8.0,8,'#6a4a34'),(7.0,7.2,-14,'#b89a70'))]; return z,'ext'
    if n=='campamento': reset(); w,h,z=campamento(night,f); return z,'ext'
    if n=='rio': z,_=rio(night,sd%90+1,float((-1)**sd*(3.0+sd%3*.5)),.9,1.3,el,di,.65,46,[(a,b,c) for a,b,c in A(2,(5.5,9))]); return z,'ext'
    if n=='mar': return cost(night,1.5+sd%9,el,((-4.8,7.4,30,1),(5.6,9.0,-24,1))[:1+sd%2]),'mar'
    if n=='tempestad':
        z=cost(night,1.5+sd%9,14,())
        if not night: cielo(False,16,-126,1.0,sd%9+.6,'#7c8894',a=160); HAZE[0]=HZ(False,'#8a949c',a=200,s=.8)
        return z,'mar'
    if n=='roca': z=desi(night,sd%90+1,el,cl,di,44); rk=rock('#7a6250','#b89a7c',1.1,.3); [boulder((x,y,z(x,y)+h*.35),(w,w*.7,h),rk,int(abs(x)*3)+3,int(x*5),6,.6) for x,y,w,h in ((-4.4,4.6,2.0,2.2),(4.9,5.2,2.4,2.8),(.6,7.6,2.8,2.0))]; return z,'ext'
    if n=='peña': z=ext(night,f,el,cl,di,.5,44); rk=rock('#7a6a58','#b8a48a',1.1,.3); [boulder((x,y,z(x,y)+h*.4),(w,w*.75,h),rk,int(abs(x)*3)+3,int(x*5),6,.6) for x,y,w,h in ((-4.6,4.9,2.2,2.6),(5.2,5.0,2.0,2.0),(-.6,8.6,3.2,3.4))]; return z,'ext'
    if n=='monte': reset(); cielo_noche(night,(28,28),12,-150,f); HAZE[0]=HZ(night,'#f0c8a0',a=240,s=.8); fz=lambda X,Y:4.4*np.exp(-(((X-1.5)/9)**2+((Y-27)/10)**2))+(fbm(X*.25+4,Y*.25,3,6)-.5)*.5; grid(-60,60,-9,90,560,500,fz,earth('#7a684c','#a89068','#66703c',.5,.85)); z=seat(fz); wl=ashlar('#e6d0a4',1.2,.6,.03,.5,var=.1); box((1.5,26,z(1.5,26)+1.5),(3.0,2.4,3.4),wl,.04); box((1.5,24.75,z(1.5,24.8)+1.4),(.8,.06,1.9),simple('#e0b040',.3,.9,'#ffc860',.3),.01); [box((1.5+4.6*math.cos(a),25+3.2*math.sin(a),z(1.5+4.6*math.cos(a),25+3.2*math.sin(a))+.6),(1.6,.5,1.6),wl,.03,rz=a+1.57) for a in np.linspace(3.3,6.1,9)]; return z,'ext'
    if n in ('sinai','cerro'):
        reset(); alto=n=='sinai'; (skynight(moon=(28,28),mst=.8,low='#2a4877',high='#060b1f',stars=2) if night else cielo(night,(12,20,28)[sd%3],-140,cl,f,('#e8c49c','#d8ccb0','#e6d0a8')[sd%3],a=230)); HAZE[0]=HZ(night,'#e8cda8',a=230,s=.7); cx=(-3,2,6)[sd%3]; H=17 if alto else 7.5; W_=13 if alto else 15
        def fz(X,Y):
            d=np.sqrt(((X-cx)/W_)**2+((Y-38)/14)**2); n1=fbm(X*.13+f,Y*.13,5,sd%9+1); rg=1-np.abs(2*fbm(X*.10+f+7,Y*.10,5,sd%7+2)-1); k=np.clip((Y-7)/14,0,1)
            return H*np.clip(1-d,0,1)**1.15*(.55+.75*rg)*k+(H*.32)*np.clip(1-np.sqrt(((X+cx*2+13)/12)**2+((Y-44)/12)**2),0,1)*rg*k*1.6+(H*.3)*np.clip(1-np.sqrt(((X-cx-19)/12)**2+((Y-46)/12)**2),0,1)*rg*k*1.6+(n1-.5)*(.45+.9*k)
        cc=('#7a5a42','#b48c66','#8a6a4a') if alto else ('#6f6a44','#a89a68','#5f7238'); grid(-60,60,-9,90,620,640,fz,earth(*cc,.35 if not alto else .1,.9)); z=seat(fz); rk=rock('#6f5a46','#b0906c',1.2,.3)
        for i in range(9): x=float(r.uniform(-9,9)); y=float(r.uniform(4,11)); q=float(r.uniform(.25,.9)); boulder((x,y,z(x,y)+q*.25),(q,q*.8,q*.7),rk,i,i,5,.5)
        return z,'ext'
    if n=='marsolo': return cost(night,1.5+sd%9,el,()),'mar'
    if n=='cueva': return cueva_(night,sd),'ext'
    if n=='calle': cal(night,f,'pl'[sd%2],'lp'[sd%2],di); return None,'ext'
    if n=='puerta': z,_=puerta_(night,3.1+sd%7,di); return z,'ext'
    if n=='atrio': patio(night,f); return None,'ext'
    if n=='templo': templogrande(night,f%20,cl,di,el); return None,'ext'
    if n=='palacio': pal(night,('#5c2a62','#2f4a6a','#7a2f3a','#3a4a2a')[sd%4],('#e0d2b2','#d8c4a0','#e4d8bc')[sd%3],False); return None,'int'
    if n=='trono': pal(night,('#5c2a62','#2f4a6a','#7a2f3a')[sd%3],'#e0d2b2',False); tronooro(.55,3.05,.42,1.0,-8); return None,'int'
    if n=='casa': inte(night,('#cdb48c','#c8ae86','#d2bc94')[sd%3],('#7a3a2a','#4a5a6a','#5a6a3a','#6a3a5a')[sd%4],rep=(-1.6,1.4,None)[sd%3],lam=((-1.4,1.4),(-2.2,1.6))[sd%2]); return None,'int'
    if n=='azotea': reset(); ciudad(night,seed=3.3+sd%7,rot=-124,day=di); jeru(night,16,90,-34,34,-4.5,110,sd%40+2,muro=False,templo=False); st=ashlar('#c8aa7c',.5,.25,.02,.5,var=.18); box((0,.8,-.2),(9.6,6.4,.4),plaster('#c9b088'),.03); box((0,3.75,.34),(9.6,.36,.68),st,.02); [box((s*4.6,.8,.34),(.36,6.2,.68),st,.02) for s in (-1,1)]; return None,'ext'
    if n=='ciudad': reset(); ciudad(night,seed=4.1+sd%5,rot=-124,day=di); z=None; h,z=campo(earth('#a88a60','#d0b688','#77783e',.04,.8),amp=.05,piedras=60,hier=120); jeru(night,18,120,-40,40,-1.2,150,sd%40+2,templo=False); return z,'ext'
    if n=='ruinas': return ruinas(night,sd%60+1,12,.7,di,False),'ext'
    if n=='carcel': return carcel_(night,sd),'int'
    if n=='egipto': return egipto_(night,sd%60+1,el,di),'ext'
    if n=='santuario': santuario_(night,sd%2==0); return None,'int'
    if n=='estrellas': z=ext(True,f,el,.2,di,.5,30,flo=300,arb=A(2,(7,11))) if night else ext(night,f,8,.4,'#f0c090',.5,30,flo=300,arb=A(2,(7,11))); return z,'ext'
    if n in ('nubes','gloria'): reset(); (skynight(moon=(24,26),mst=.8,low='#2a4877',high='#070e26',stars=2.4) if night else cielo(night,18,-150,.6,f,'#f0d4b0',a=300)); HAZE[0]=HZ(False,'#f0d8b8' if not night else '#3a4f8e',a=200,s=.6); (tronooro(.05,2.35,.42,1.0,0) if n=='gloria' else None); marnubes(night,4,160,-.35,1.5,sd%20,.22,'#f4e4d0' if not night else '#8a94c8','#6a72b4' if not night else '#8a94d8',.06 if not night else .10,'#ffe0b0' if not night else '#4a62c8'); return None,'ext'
    raise KeyError(n)
# ---------------- utilería ----------------
def cosa(n,x,y,zz,night,sd):
    r=np.random.RandomState(sd+int(abs(x)*10)); gd=lambda:simple('#d8a83a',.26,.97)
    if n=='fogata': fogata(x,y,zz,.9,130)
    elif n=='altar': altar(x,y,zz,1.0,True,200)
    elif n=='altarfrio': altar(x,y,zz,1.0,False)
    elif n=='mesa': mesa(x,y,1.5,.66,.62,None); panes(x-.35,y,zz+.67,2); copa(x+.25,y,zz+.67,gd(),1.0); fruta((x+.52,y,zz+.70),12,('#6a2a4a','#c8372e'),.042,3,(.08,.08,.03))
    elif n=='mesarollo': mesa(x,y,1.3,.62,.62,None); rolloab(x-.1,y-.05,zz+.70,.8); lam(x+.42,y+.08,zz+.67,26,1.5)
    elif n=='rollo': rolloab(x,y,zz+.05,.7,r.uniform(-20,20))
    elif n=='lampara': lathe([(.16,0),(.10,.05),(.035,.12),(.03,1.0),(.09,1.06)],(x,y,zz),simple('#a8702e',.35,.9),20); lam(x,y,zz+1.06,70,2.0)
    elif n=='jarra': jar(x,y,zz,.8)
    elif n=='jarras': [jar(x+.34*i,y+.1*(i%2),zz,.8-.12*i,('#a5633a','#8a6a4a','#b8784a')[i]) for i in range(3)]
    elif n=='cesta': cesta(x,y,zz,s=.9)
    elif n=='pan': cesta(x,y,zz,'pan',.9)
    elif n=='gavilla': gavilla(x,y,zz,1.0,sd%7)
    elif n=='gavillas': [gavilla(x+.6*i,y+.3*(i%2),zz,.95,i) for i in range(3)]
    elif n=='saco': saco(x,y,zz,.6); saco(x+.32,y+.1,zz,.5,'#a88a5a')
    elif n=='oro': monedas(x,y,zz+.02,34); [copa(x+.3+.16*i,y+.1,zz,gd(),1.1) for i in range(2)]
    elif n=='arpa':
        wd=rock('#8a5a2c','#b8804a',6,.2); tubo3([(x-.25,y,zz+.1),(x-.30,y,zz+.8),(x-.05,y,zz+1.05),(x+.30,y,zz+.95)],lambda t:.035,wd,8); tubo3([(x-.25,y,zz+.1),(x+.30,y,zz+.95)],lambda t:.045,wd,8); [tubo3([(x-.29+.09*i,y,zz+.35+.14*i if i<4 else zz+.95),(x-.17+.10*i,y,zz+.22+.155*i)],lambda t:.004,simple('#e8d8a8',.4),4) for i in range(5)]
    elif n=='cruz': cruz(x,y,zz,3.2)
    elif n=='cruzjesus':
        import sc58 as _58
        _58.crucif(x,y,8,0,1.85,(lambda X,Y:zz),True)
    elif n=='arcanoe':
        import sc11 as _11
        _11.casco_arca(Matrix.Translation((x,y+7,zz+.1))@Matrix.Rotation(math.radians(-8),4,'Z'),14.5,4.0,4.5)
    elif n=='troncos':
        wd=rock('#5a3d26','#8a6440',6,.2); [tubo3([(x-1.0+.06*i,y+dy,zz+dz),(x+1.0+.05*i,y+dy+.06,zz+dz+.01)],lambda t:.13,wd,12) for i,(dy,dz) in enumerate(((0,.13),(.27,.13),(.54,.13),(.13,.36),(.41,.36),(.27,.59)))]
    elif n in ('cuervos','codornices'):
        import sc8 as _8
        q=_8.simple; _8.simple=lambda c,*a_,**k_:q('#15151b' if n=='cuervos' else ('#8a6a42','#a88858')[int(abs(x)*10)%2],.6)
        try: [_8.paloma((x+.75*i,y+.3*i,zz+1.2+.28*i),.42,(-1)**i*50,0) for i in range(3)]
        finally: _8.simple=q
    elif n=='cruzhombro':   # Simón lleva la cruz: el madero apoyado en el hombro y arrastrando atrás
        wd=rock('#4a3222','#7a5638',5,.25); tubo3([(x+.62,y-.30,zz+1.86),(x-.25,y+.05,zz+1.22),(x-1.35,y+.55,zz+.07)],lambda t:.075,wd,8); tubo3([(x+.02,y-.72,zz+1.52),(x+.10,y-.10,zz+1.50),(x+.18,y+.52,zz+1.48)],lambda t:.07,wd,8)
    elif n=='arca': box((x,y,zz+.25),(1.9,1.1,.5),ashlar('#a8987e',.6,.28,.02,.5,var=.15),.02); arkmodel((x,y,zz+.5),0,1.0); mark('arca9',(x,y-.1,zz+1.3))
    elif n=='menora': menora_(x,y,gd())
    elif n=='idolo': box((x,y,zz+.25),(.9,.8,.5),ashlar('#a89070',.5,.3,.012,.4),.02); idolo_(x,y,zz+.5,-20 if x>0 else 20,1.05)
    elif n=='idolocaido': o=ashlar('#a89070',.5,.3,.012,.4); box((x+.5,y+.3,zz+.18),(.8,.7,.36),o,.03,rz=.4); [boulder((x-.4+.22*i,y-.1*(i%2),zz+.08),(.16,.10,.10),simple('#a8702e',.4,.85),i,i,4,.5) for i in range(6)]
    elif n=='asno': animal('asno',x,y,zz,-60 if x>0 else 60,.95,'#8a7a6a',.3,'#2a2420')
    elif n=='caballo': animal('caballo',x,y,zz,-60 if x>0 else 60,1.0,('#5a3a24','#8a7a6a','#2e2420')[sd%3],.5)
    elif n=='buey': animal('buey',x,y,zz,-60 if x>0 else 60,1.0,'#8a5a3a',.2)
    elif n=='camello': fiera('camello',x,y,zz,-64 if x>0 else 64,.9,.4)
    elif n=='leon': fiera('leon',x,y,zz,-50 if x>0 else 50,1.0,.5)
    elif n=='oso': fiera('oso',x,y,zz,-50 if x>0 else 50,1.0,.3)
    elif n=='ciervo': fiera('ciervo',x,y,zz,-62 if x>0 else 62,1.05,.4)
    elif n=='ovejas': rebano([(x,y,40,1,0),(x+.9,y+.5,-30,1,1),(x-.8,y+.7,70,1,1),(x+.2,y+1.2,10,1,0)],lambda X,Y:X*0+zz)
    elif n=='oveja': rebano([(x,y,-30 if x>0 else 40,1,0)],lambda X,Y:X*0+zz)
    elif n=='palomas': [paloma((x+.7*i,y+.3*i,zz+2.1+.25*i),.42,(-1)**i*50,.4) for i in range(3)]
    elif n=='tienda': tent(x,y,-14 if x>0 else 14,fabric(('#8a6a48','#a88a60','#6a4a34')[sd%3]),zz,1.1)
    elif n=='arbol': olivo(x,y,zz,1.5,sd%20)
    elif n=='seco': tree((x,y,zz),4.4,2.6,sd%20,leaf='#66734e',leaf2='#98a27c',bark='#3a302a',leaves=30,ls=.05,tw=.4,gnarl=.95,lw=.2)
    elif n=='palma': palm3(x,y,4.6,zz-.1)
    elif n=='rocas': rk=rock('#7a6a58','#b8a48a',1.6,.3); [boulder((x+a,y+b,zz+c*.4),(c,c*.8,c*.75),rk,i+2,i,5,.5) for i,(a,b,c) in enumerate(((0,0,.55),(.6,.2,.36),(-.55,.15,.32)))]
    elif n=='asiento': boulder((x,y,zz+.12),(.55,.45,.32),rock('#7a6a58','#b8a48a',1.6,.3),4,1,5,.35)
    elif n=='muro': wl=ashlar('#c2a77a',1.05,.48,.024,.5,var=.2); [box((x-1.6+.8*i,y,zz+.3*(1+(i+sd)%3)),(.8,.6,.6*(1+(i+sd)%3)),wl,.03) for i in range(5)]
    elif n=='bloques': wl=ashlar('#c8b48e',.9,.5,.02,.5,var=.15); [box((x+.62*(i%2)+.2*(i//2),y+.1*i,zz+.18+.36*(i//2)),(.58,.4,.34),wl,.03) for i in range(3)]
    elif n=='cadenas': cadenas(x-.4,y,zz,11)
    elif n=='espadas': st=simple('#c8ccd2',.25,.95); [box((x+.3*i,y+.05*i,zz+.03),(.9,.05,.02),st,.004,rz=.5+.5*i) for i in range(3)]; lathe([(.001,0),(.34,.02),(.30,.10),(.001,.14)],(x-.5,y+.2,zz),simple('#a8702e',.35,.9),36)
    elif n=='carro': carro(x,y,zz,-60 if x>0 else 60,.9,gente=False)
    elif n=='red': red3(x-1,y-.4,arr(None),2.0,.9,22,10,sd%9)
    elif n=='pesca':
        red3(x-1.1,y-.4,arr(None) if not zz else (lambda X,Y:zz+.02),2.2,.95,24,11,sd%9); pz=[simple(c,.22,.55) for c in ('#b9c4c9','#8fa3ad','#d0cdb8')]
        for i in range(90):
            q=(x+r.normal(0,.42),y+.05+r.normal(0,.17),0); q=(q[0],q[1],zz+.05+.20*r.rand()*max(0,1-abs(q[0]-x)/1.0)); o=lathe([(.001,-.17),(.022,-.12),(.047,-.02),(.045,.05),(.028,.11),(.012,.145),(.045,.20),(.001,.17)],(0,0,0),pz[i%3],10); o.data.transform(Matrix.Translation(Vector(q))@Matrix.Rotation(r.uniform(0,6.28),4,'Z')@Matrix.Rotation(1.57+r.normal(0,.25),4,'X')@Matrix.Diagonal((.55,1,1,1))@Matrix.Scale(r.uniform(.8,1.3),4)); o.name='pez'
    elif n=='barca': barca(x,y,-30 if x>0 else 30,.5,night,zz-.05,True)
    elif n=='ropa': c=[fabric(q) for q in ('#8c6f4a','#e2d4b4','#a07f55')]; [boulder((x+.2*i,y+.06*i,zz+.06),(.30,.22,.08),c[i],i,i,4,.5) for i in range(3)]
    elif n=='balanza': g=gd(); lathe([(.14,0),(.03,.04),(.022,1.1)],(x,y,zz),g,18); tubo3([(x-.42,y,zz+1.02),(x,y,zz+1.12),(x+.42,y,zz+1.06)],lambda t:.014,g,6); [(tubo3([(x+s*.42,y,zz+1.04),(x+s*.42+d,y,zz+.66)],lambda t:.004,g,4),) for s in (-1,1) for d in (-.12,.12)]; [lathe([(.001,0),(.10,.01),(.15,.05),(.14,.055),(.001,.02)],(x+s*.42,y,zz+.62),g,24) for s in (-1,1)]
    elif n=='corona': crown_=gd(); lathe([(.12,0),(.13,.02),(.14,.12),(.12,.12),(.11,.02)],(x,y,zz+.02),crown_,30)
    elif n=='flores': florj_=None; [boulder((x+r.normal(0,.4),y+r.normal(0,.2),zz+.22),(.05,.05,.04),simple(('#d8505a','#f0d060','#e8d0e8')[i%3],.5),i,0,3,.4) for i in range(26)]; planta(x,y,zz+.12,.42,sd%9,900,'#5a8a34',('#e8d0e8','#d8505a','#f0d060'))
    elif n=='rayo': light('AREA',(x-.6,y+1.6,6.4),(x,y,1.0),620,(1,.90,.64) if not night else (.84,.92,1),1.1); mark('luz9',(x,y+6,7.4))
    elif n=='sol': mark('sol9',(x,60,9)); light('AREA',(x*1.2,10,6),(0,1.5,1.2),760 if not night else 260,(1,.80,.50) if not night else (.7,.82,1),2.4)
    elif n=='nube': mark('nube9',(x,9,4.6)); bancos(night,sd%50,5,X=(x-3,x+3),Y=(9,12),Z=(3.6,5.6))
    elif n=='lluvia': mark('lluvia9',(0,1,1))
    elif n=='pozo': pozo_(x,y,zz)
    elif n=='cofre': wd=ashlar('#7a4e2a',2.0,.2,.01,.5); ir=simple('#4a4038',.4,.9); box((x,y,zz+.36),(.95,.58,.62),wd,.03); box((x,y,zz+.71),(1.02,.64,.09),wd,.03); [box((x+q,y-.005,zz+.40),(.06,.62,.72),ir,.01) for q in (-.34,.34)]; box((x,y-.02,zz+.762),(.26,.05,.015),simple('#120c08',.9),.002); monedas(x,y-.02,zz+.77,9,s=.12)
    elif n=='horno': fogata(x,y,zz+.05,1.6,220)
    elif n=='barro': [jar(x+.3*i,y+.12*(i%2),zz,.5,('#b8784a','#a5633a','#c08a5a')[i]) for i in range(3)]; boulder((x-.35,y,zz+.12),(.22,.18,.16),plaster('#9a5a3a'),3,0,4,.4)
    elif n=='yugo': wd=rock('#5a3d26','#8a6440',6,.2); tubo3([(x-.7,y,zz+.1),(x-.3,y,zz+.2),(x,y,zz+.12),(x+.3,y,zz+.2),(x+.7,y,zz+.1)],lambda t:.06,wd,10); [aro((x+s*.35,y,zz+.08),.16,.02,wd,'y') for s in (-1,1)]
    elif n=='piedrarod': boulder((x,y,zz+.6),(.7,.35,.7),rock('#7a6a58','#b8a48a',1.4,.25),4,0,5,.15)
    elif n=='molino':   # rueda de molino, apoyada en el suelo (Jueces 9:53)
        o=lathe([(.10,-.09),(.46,-.09),(.50,-.05),(.50,.05),(.46,.09),(.10,.09),(.10,-.09)],(0,0,0),rock('#8a8076','#c0b6a6',3.2,.15),56); o.data.transform(Matrix.Translation((x,y,zz+.36))@Matrix.Rotation(.5,4,'Z')@Matrix.Rotation(1.02,4,'X'))
    elif n=='vellon':   # lana recién cortada, extendida en el suelo (Jueces 6:37)
        m=plaster('#efe6d2',.95,.3); [boulder((x+.62*math.sqrt(r.rand())*math.cos(b_:=r.uniform(0,6.283)),y+.36*math.sqrt(r.rand())*math.sin(b_),zz+.05+.05*r.rand()),(q_:=float(r.uniform(.07,.12)),q_,q_*.62),m,i%9,i,4,.7) for i in range(150)]
    elif n=='torre':   # torre de Tebes, a lo lejos, con la mujer arriba (Jueces 9:51-53)
        g_=.50; w_=ashlar('#c2a77a',.52,.27,.016,.5,var=.2); dk=simple('#1a120c',.9)
        lathe([(1.75*g_,-.6),(1.62*g_,.5*g_),(1.55*g_,2.5*g_),(1.75*g_,2.6*g_),(1.75*g_,2.8*g_),(.01,2.8*g_)],(x,y,zz),w_,48,smooth=False); [box((x+1.62*g_*math.cos(b_),y+1.62*g_*math.sin(b_),zz+2.96*g_),(.34*g_,.5*g_,.36*g_),w_,.012,rz=b_) for b_ in np.linspace(0,6.283,13)[:-1]]
        box((x+.1,y-1.60*g_,zz+.72*g_),(.70*g_,.16,1.44*g_),dk,.012); [box((x+q_*g_,y-1.56*g_,zz+1.95*g_),(.16*g_,.12,.5*g_),dk,.01) for q_ in(-.75,.95)]
        who('womalza',x+.05,y-1.0*g_,4,zz+2.8*g_,3,1.12*g_,tunic='#b05a4a',veil='#efe6d2',hd=.9); mark('p7',(x+.05,y-.6,zz+4.4*g_))
    elif n=='molino':   # rueda de molino, apoyada en el suelo (Jueces 9:53)
        o=lathe([(.10,-.09),(.46,-.09),(.50,-.05),(.50,.05),(.46,.09),(.10,.09),(.10,-.09)],(0,0,0),rock('#8a8076','#c0b6a6',3.2,.15),56); o.data.transform(Matrix.Translation((x,y,zz+.36))@Matrix.Rotation(.5,4,'Z')@Matrix.Rotation(1.02,4,'X'))
    elif n=='vellon':   # lana recién cortada, extendida en el suelo (Jueces 6:37)
        m=plaster('#efe6d2',.95,.3); [boulder((x+.62*math.sqrt(r.rand())*math.cos(b_:=r.uniform(0,6.283)),y+.36*math.sqrt(r.rand())*math.sin(b_),zz+.05+.05*r.rand()),(q_:=float(r.uniform(.07,.12)),q_,q_*.62),m,i%9,i,4,.7) for i in range(150)]
    elif n=='torre':
        w_=ashlar('#c2a77a',.8,.42,.024,.5,var=.2); lathe([(1.75,-.6),(1.62,.5),(1.55,2.4),(1.72,2.5),(1.72,2.7),(.01,2.7)],(x,y,zz),w_,48,smooth=False); [box((x+1.60*math.cos(b_),y+1.60*math.sin(b_),zz+2.88),(.34,.5,.40),w_,.02,rz=b_) for b_ in np.linspace(0,6.283,13)[:-1]]
        dk=simple('#1a120c',.9); box((x+.15,y-1.60,zz+.75),(.72,.16,1.5),dk,.02); [box((x+q_,y-1.56,zz+1.95),(.16,.12,.5),dk,.01) for q_ in(-.55,.65)]
        e=who('womalza',x+.05,y-1.0,4,zz+2.72,3,1.05,tunic='#b05a4a',veil='#efe6d2',hd=.9); mark('p7',(x+.05,y-.9,zz+4.3))
    elif n=='ventana':   # casa sobre el muro, con ventana alta: Mical arriba y la cuerda (1 Samuel 19:12)
        pl=plaster('#d8c29a',.9,.5); st=ashlar('#b89a6e',.7,.36,.02,.5,var=.2); wx=x; [box(c_,s_,pl,.02) for c_,s_ in(((wx-1.75,y,2.2),(2.3,.4,4.4)),((wx+1.75,y,2.2),(2.3,.4,4.4)),((wx,y,.80),(1.3,.4,1.60)),((wx,y,3.78),(1.3,.4,1.5)))]
        box((wx,y-.02,.30),(5.9,.52,.6),st,.03); box((wx,y-.10,1.62),(1.5,.56,.10),simple('#6a4a2c',.7),.01); [box((wx+s_*.68,y-.12,2.36),(.09,.28,1.5),simple('#6a4a2c',.7),.01) for s_ in(-1,1)]; box((wx,y+1.5,2.6),(3.4,.1,3.6),plaster('#c8ae86'),.01)
        light('POINT',(wx+.35,y+.55,2.8),None,60 if night else 34,(1,.72,.40),.2); e=who('womda',wx+.16,y+.22,-6,0.80,5,.98,tunic='#b86a5a',veil='#f2e9d6',hd=.9); mark('p7',(wx+.16,y,2.45)); rp=rock('#8a6a3c','#c8a468',30,.1)
        q=mano(CUERDA[0],'R',(0,-.03,.03)) if CUERDA[0] else Vector((wx-.4,y-.6,1.3)); p_=mano(CUERDA[0],'L',(0,-.03,.03)) if CUERDA[0] else q
        a_,b_=(q,p_) if q.z>p_.z else (p_,q); tubo3([(wx-.12,y+.2,1.74),(wx-.18,y-.30,1.72),tuple((a_+Vector((wx-.18,y-.42,1.66)))/2),tuple(a_),tuple(b_),(b_.x+.02,b_.y+.05,.55),(b_.x+.10,b_.y,.06),(b_.x+.42,b_.y-.12,.03)],lambda t:.020,rp,10)
    elif n=='arcabueyes':   # el arca sobre el carro nuevo de madera, tirado por dos bueyes (2 Samuel 6:3, 1 Crónicas 13:7)
        s_=.92; M=Matrix.Translation((x,y,zz))@Matrix.Rotation(math.radians(-72),4,'Z')@Matrix.Scale(s_,4); wd=ashlar('#b98a52',2.2,.12,.008,.5,var=.25); w2=rock('#7a5530','#b08450',6,.2)
        T=lambda o:(o.data.transform(M),o)[1]; tb=lambda P_,R_,m=w2:T(tubo3(P_,lambda t:R_,m,10))
        for q_,c_ in((-.58,'#5a2f16'),(.58,'#7d5230')): c=M@Vector((q_,-1.75,0)); animal('buey',c.x+(.34 if q_<0 else 0),c.y,z_(x,y,c,zz),-72,s_*.96,c_,.35 if q_<0 else -.35)
        T(box((0,1.05,.74),(1.30,2.3,.09),wd,.01)); [T(box((q_*.63,1.05,.90),(.06,2.3,.22),wd,.01)) for q_ in(-1,1)]; [T(box((0,1.05+q_*1.13,.88),(1.3,.05,.18),wd,.01)) for q_ in(-1,1)]; tb([(-.92,1.05,.52),(.92,1.05,.52)],.05); [T(box((q_*.42,1.05,.64),(.10,1.9,.12),w2,.01)) for q_ in(-1,1)]
        for q_ in(-1,1):
            X_=q_*.82; tb([(X_,1.05+.52*math.cos(6.2832*i/40),.52+.52*math.sin(6.2832*i/40)) for i in range(41)],.045); [tb([(X_,1.05,.52),(X_,1.05+.50*math.cos(b_),.52+.50*math.sin(b_))],.026) for b_ in np.linspace(0,6.2832,9)[:-1]]; o=lathe([(.001,-.11),(.08,-.11),(.10,0),(.08,.11),(.001,.11)],(0,0,0),w2,18); o.data.transform(Matrix.Translation((X_,1.05,.52))@Matrix.Rotation(1.5708,4,'Y')); T(o)
        tb([(0,.2,.66),(0,-1.0,.98),(0,-2.55,1.52)],.045); tb([(-.92,-2.55,1.60),(-.46,-2.55,1.68),(0,-2.55,1.58),(.46,-2.55,1.68),(.92,-2.55,1.60)],.055)
        c=M@Vector((0,1.05,.79)); arkmodel(tuple(c),10,.92); mark('arca9',(c.x,c.y-.2,c.z+.85))
    elif n=='carrofuego':   # carro de fuego con caballos de fuego (2 Reyes 2:11)
        import corcel as Q,os; antes=set(bpy.data.objects); s_=.98; H=.50; M=Matrix.Translation((x,y,H))@Matrix.Rotation(math.radians(62),4,'Z')@Matrix.Rotation(math.radians(-9),4,'X')@Matrix.Scale(s_,4); MOV=os.environ.get('CARROFUEGO')
        if MOV=='sin': light('POINT',(x,y-.9,H+1.0),None,90 if night else 40,(1,.52,.18),.6); return
        Q.MODO[0]='galope'; Q.carro_real(M,0,4,True,False,0,False,'bronce',('#c8541a','#d8701e'),bool(MOV),(4,9)); Q.MODO[0]='galope' if MOV else 'piafa'
        m,t,n_,l=nt('fuego'); p=P_BSDF(n_); tc=n_.new('ShaderNodeTexCoord').outputs['Object']; nz_=noise(n_,l,5.5,8,.7,tc,1.2); nz_.noise_dimensions='4D'; nz_.name='FUEGO4D'; mv=n_.new('ShaderNodeMapping'); mv.name='FUEGOMAP'; l.new(tc,mv.inputs[0]); l.new(mv.outputs[0],nz_.inputs['Vector']); f=nz_.outputs[0]; c=ramp(n_,l,f,[(.32,'#7a0c00'),(.45,'#e23a00'),(.56,'#ff7a00'),(.70,'#ffc400')]); p.inputs['Base Color'].default_value=(.10,.012,.0,1); l.new(c.outputs[0],p.inputs['Emission Color']); e_=ramp(n_,l,f,[(.32,.22),(.52,.62),(.74,1.15)]); l.new(e_.outputs[0],p.inputs['Emission Strength']); p.inputs['Roughness'].default_value=.5
        hm=simple('#5a1800',.6,0,'#ff8a00',.8)
        for o in set(bpy.data.objects)-antes:
            if o.type in('MESH','CURVES'):
                for sl in o.material_slots: sl.material=m if o.type=='MESH' else hm
        for c_ in Q.CORCELES: c_['mt']=m
        light('POINT',(x,y-.9,H+1.0),None,90 if night else 40,(1,.52,.18),.6); q=M@Vector((0,.70,.50)); e=who('raise',q.x,q.y,20,q.z,1,.98,tunic='#c9b48c',haircol='#c8c4bc',hd=.9); mark('p0',(q.x,q.y-.05,q.z+1.7))
    else: raise KeyError(n)
CUERDA=[None]
def z_(x,y,c,zz): return ZF[0](c.x,c.y) if ZF[0] else zz
ZF=[None]
def P_BSDF(n): return next(q for q in n if q.type=='BSDF_PRINCIPLED')
def pozo_(x,y,zz):
    st=ashlar('#a8987e',.34,.22,.02,.5,var=.2); [box((x+.62*math.cos(a),y+.52*math.sin(a),zz+.30),(.36,.24,.6),st,.03,rz=a+1.57) for a in np.linspace(0,6.283,13)[:-1]]; lathe([(.001,.34),(.55,.34)],(x,y,zz),simple('#1c2c34',.1),30)
def figura(tok,i,sd,z,night,slot,main):
    pos=None; t=tok.rstrip('!')
    if '@' in t: t,p=t.split('@'); pos=[float(q) for q in p.split(',')]
    rol,_,po=t.partition(':'); po='alza' if po=='baila' and ROL[rol][0]!='W' else po; po=po or ('mira' if ROL[rol][0]!='N' else 'x'); R0=ROL[rol]; r=np.random.RandomState(sd+i*17)
    x,y=(pos[0],pos[1]) if pos else slot; rz=pos[2] if pos and len(pos)>2 else (max(-60,min(60,-x*30+r.uniform(-6,6))) if not main else max(-14,min(14,-x*12)))
    if len(pos or ())<3 and po in ('postra','ora') and not main and r.rand()<.0: rz+=180
    k=int(r.randint(0,12)); s=1.06 if main else 1.0; zz=z(x,y)
    if R0[0]=='G':
        guerrero(x,y,zz,rz,1.03 if rol!='gigante' else 1.40,k,'#8a8f98' if rol!='gigante' else '#b0843a',tun='#8a2a22' if rol=='romano' else ('#8a2a22','#3a4a6a','#6a4a2a')[sd%3],lanza=po=='lanza',escudo=po in('lanza','escudo'),grebas=True); return None
    if R0[0]=='A':
        e=who(POS.get(po,'jbless'),x,y,rz,zz+.06,0,1.12,tunic='#fff6e4',aba='#f0dcae',belt='#ffd98a',haircol='#a87a40',tone='#dcae84',hd=.95); alas(e,'#fff8ec','#ffe2b0',.3,1.05,0); light('POINT',(x,y-.8,zz+2.2),None,70,(1,.90,.62),.4); mark('p%d'%i,(x,y-.05,zz+1.85)); return e
    col=R0[-1].replace('%w',CW[(sd+i*3)%8]).replace('%',CT[(sd+i*3)%10]+('' if 'h=' in R0[-1] else ' h='+('osc','cast','osc','gcan')[(sd+i)%4]))
    if po=='honda':   # David joven, sin barba, haciendo girar la honda
        e=who('correj',x,y,rz,zz,k,s,tunic='#e8dcc0',haircol='#2a1a10',hd=.9); q=mano(e,'L',(0,-.04,.05)); cu=simple('#5a3a1e',.8); pegado(e,lambda:(tubo3([q+Vector((0,0,-.06)),q,q+Vector((.10,-.02,.22)),q+Vector((.34,.0,.42)),q+Vector((.66,.04,.50))],lambda t:.011,cu,8),tubo3([q,q+Vector((.13,-.04,.18)),q+Vector((.38,-.03,.36)),q+Vector((.66,.0,.46))],lambda t:.011,cu,8),boulder((q.x+.72,q.y+.02,q.z+.49),(.085,.065,.055),simple('#8a5a34',.8),2,0,4,.2),boulder((q.x+.72,q.y+.01,q.z+.53),(.05,.05,.045),simple('#b8b0a4',.6),2,0,4,.2)))
        lathe([(.001,0),(.10,.02),(.13,.12),(.09,.22),(.04,.25)],(x+.34,y-.05,zz),fabric('#a8845a'),20); mark(f'p{i}',(x,y-.05,zz+1.7)); return e
    if R0[0]=='W': pz=WPOS.get(po,R0[1]); pre=''
    elif R0[0]=='N': pz={'sienta':'childsit'}.get(po,R0[1]); pre=''; col='t='+('crema','lino','blanco','tierra','arena')[(sd+i)%5]
    elif R0[0]=='M': pz=POS.get(po,'manB') if po!='mira' else 'manB'; pre=''
    else: pz=POS.get(po,POS['mira']); pre={'V':'V:','S':'S:','J':'J:'}[R0[0]]
    dz=0
    if po=='trompa': rz=62 if x<=0 else -62
    if po=='trono': dz=.44; x,y,rz=(.55,2.98,-8) if not GLO[0] else (.05,2.28,0)
    elif pz in ('sitspeak','sitharp','sitwrite','womsit') and pz!='sitwrite': (boulder((x,y+.30,zz+.12),(.55,.42,.34),rock('#7a6a58','#b8a48a',1.6,.3),4,1,5,.35) if z is not Z0 else banca(x,y+.28,.8)); dz=.05
    elif pz=='sitwrite': (boulder((x,y+.30,zz+.12),(.5,.4,.34),rock('#7a6a58','#b8a48a',1.6,.3),4,1,5,.35) if z is not Z0 else banca(x,y+.30,.7))
    if rol=='eva':
        e=who(pz,x,y,rz,zz,k,s,tunic='#a8743c',haircol='#1f130c',hd=.9); [bpy.data.objects.remove(o) for o in list(bpy.data.collections[e['c']].objects) if o.name.split('.')[0].endswith('veil')]; mark(f'p{i}',(x,y-.05,1.75+zz)); return e
    d=P(f'p{i}={pre}{pz} {x:.2f} {y:.2f} {rz:.0f} {k} {col} s={s} z={dz}',z if z is not Z0 else None); e=d[f'p{i}']
    if rol in ('rey','reym','salomon') : crown(e)
    if rol=='reina': crown(e,s=.85)
    if po=='lee': scroll(e)
    if po=='toca': lira(e)
    if po=='trompa':
        from sc12 import cuerno as _cu
        _cu(e,1.25)
    if rol=='madre' and pz=='womA': bebe(e)
    if rol in ('pastor',) or po=='baston': staff(e,'L')
    if po=='carga': cargar(e,.65)
    if po in ('da',) and rol in ('mujer','hombre','joven','viejo') and sd%2: q=mano(e,'R',(0,-.05,0)); pegado(e,lambda:boulder((q.x,q.y-.04,q.z+.03),(.12,.11,.05),plaster('#c89a58'),3,1,4,.3))
    return e
Z0=lambda x,y:0
SL=[(-.15,1.8),(-1.15,1.55),(1.05,1.6),(-2.0,1.75),(1.9,1.75),(-.6,.95),(.75,.9),(-2.85,1.4),(2.75,1.4),(-1.6,.75),(1.7,.7),(-3.6,1.65),(3.5,1.65)]
RELL=('mujer:mira','hombre:mira','anciana:mira','joven:suelo','mujer:ora','viejo:mira','niño:x','hombre:suplica','niña:x','mujer:mira','siervo:mira','viuda:mira')
ANCHO={'alza':.95,'abre':.98,'habla':.86,'bendice':.86,'suplica':.8,'baila':.9,'corre':.85,'trompa':.85,'postra':.95,'suelo':.95,'explica':.86,'lanza':1.0,'escudo':1.1,'baston':.85,'carga':.85}
LEJOS=('campo','flores','desierto','ruinas','peña','monte','tiendas','campamento','pasto','egipto','cerro','sinai')
GLO=[0]
def monta(E,night):
    GLO[0]=E['set']=='gloria'
    import bes; bes.ORO_CARRO[0]=E['set']=='egipto' or 'José' in E.get('alt','')
    sd=E['sd']; z,_=SET(E['set'],night,sd); zf=z or Z0; F=[q for q in E['per'].split() if q]; m=[i for i,q in enumerate(F) if q.endswith('!')] or ([0] if F else []); r=np.random.RandomState(sd); esp=-1 if sd%2 else 1; DD=6.6; O=[]
    BJ=('suelo','ora','suplica','postra','x','sienta','toca','escribe'); px=lambda x,y:x/(y+DD)*8.0
    def pose_(q): t=q.rstrip('!').split('@')[0].partition(':'); return t[2] or ('x' if t[0][:2]=='ni' else 'mira')
    def pon(x,y,po): O.append((px(x,y),y,po in BJ,ANCHO.get(po,.74),0))
    for i,q in enumerate(F):
        if '@' in q: v=[float(w) for w in q.rstrip('!').split('@')[1].split(',')]; pon(v[0],v[1],pose_(q))
        elif pose_(q)=='trono': pon(.55,2.6,'habla')
    for q in E['cos'].split():
        n,_,p=q.partition('@')
        if p and n not in ('rayo','sol','nube','lluvia','palomas','tienda','arbol','seco','palma','muro'): v=[float(w) for w in p.split(',')]; O.append((px(*v),v[1],True,.62 if n in ('oro','pan','corona','rollo','lampara','ropa','jarra','cesta','espadas','cadenas','balanza','flores') else 1.0,1))
    def busca(po,main=False,extra=False):
        bj=po in BJ; w=ANCHO.get(po,.74); best=None
        ys=((1.15,) if not bj else (1.0,)) if main else ((.95,1.15,1.35) if bj else (1.5,1.8,2.15) if not extra else (1.7,2.1,2.5)+((3.3,4.2) if E['set'] in LEJOS else ()))
        for y in ys:
            for x_ in np.arange(-3.15,3.16,.15) if not main else np.arange(-.45,.46,.15):
                if E['set']=='rio' and min(zf(x_*(y+DD)/8.0+q_,y) for q_ in (-.3,0,.3))<zf(0,1.2)-.22: continue
                hol=9
                for (a,yy,b,ww,co) in O:
                    d=abs(x_-a); ne=(w+ww)/2*(.80 if b!=bj and (yy<y if b else y<yy) else 1.0)*(.8 if y>3 else 1); hol=min(hol,d-ne)
                c=(min(hol,0)*30)-abs(x_)*(.55 if not extra else .1)-abs(y-ys[0])*(.25 if not extra else 0)+float(r.uniform(-.25,.25))-(.25 if x_*esp<0 else 0)
                if best is None or c>best[0]: best=(c,x_*(y+DD)/8.0,y,hol)
        return best or (None if extra else (0,-.2,ys[0],0))
    lug={}
    ZF[0]=z; CUERDA[0]=None
    for i in m+[i for i in range(len(F)) if i not in m]:
        q=F[i]; po=pose_(q)
        if '@' in q or po=='trono': continue
        b=busca(po,i in m and i==m[0]); lug[i]=(b[1]+float(r.uniform(-.04,.04)),b[2]); pon(b[1],b[2],po)
    for i,q in enumerate(F):
        e_=figura(q,i,sd,(lambda X,Y,g=zf,h_=E.get('alza',{}).get(i,0):g(X,Y)+h_) if E.get('alza') else zf,night,lug.get(i,(0,1.8)),i in m)
        if i==0: CUERDA[0]=e_
    N=E.get('sol',0)
    if not N and E['set']!='santuario':
        n=max(0,min(4,8-len(F)-len(E['cos'].split())//3)); a=sd%len(RELL); ni='niñ' in E['per']; h=0
        for j in range(n+3):
            if h>=n: break
            q=RELL[(a+j*5)%len(RELL)]
            if q[:2]=='ni':
                if ni: q=('mujer:mira','hombre:mira','viejo:mira')[(sd+j)%3]
                ni=1
            po=pose_(q); b=busca(po,False,True)
            if b is None or b[3]<-.06: continue
            pon(b[1],b[2],po); figura(q,40+j,sd+j,zf,night,(b[1],b[2]),False); h+=1
    for i,q in enumerate(E['cos'].split()):
        n,_,p=q.partition('@'); x,y=[float(v) for v in p.split(',')] if p else (esp*(-1)**i*(2.4+.8*i),2.7); cosa(n,x,y,zf(x,y),night,sd+i)
    mx=None
    for a in m[::-1]: k='p%d'%a; mx=MK[k][0] if k in MK else mx
    mx=mx or (0,1.7,1.5)
    if 'monedas' in E['cos']: pass
    llave((mx[0]-1.6,-1.5,4.7),(mx[0],mx[1]+.05,1.2),180); light('AREA',(mx[0]+1.2,mx[1]+2.6,4.2),(mx[0],mx[1],1.4),120 if not night else 70,(1,.88,.62) if not night else (.75,.86,1),.8)
    it=E['tp']=='int'
    if night and not it and not any(q in E['cos'] for q in ('fogata','altar','horno')) and E['set'] not in ('nubes','gloria','estrellas','mar','marsolo'): [torchpole(x,2.9,zf(x,2.9),2.1,150) for x in (-2.7,2.8)]
    D=6.6-(.5 if N else 0)+.1*(sd%3); y=1.30+.03*(sd%3)
    if N and 'angel' not in E['per'] and any(pose_(F[i]) in BJ for i in m): D-=1.0; y-=.22
    if it: luces_salon(night,300); frente(night,240,95); camara(.0,D-.2,y,(-.4,.0,.4)[sd%3],1.72)
    else: frente(night,270,175,((1,.94,.84),(1,.92,.80),(1,.95,.88))[sd%3]); camara(.0,D,y+(.12 if E['set'] in('monte','nubes','estrellas','sinai') else 0),(-.4,.0,.4)[sd%3] if not N else 0,1.68+.06*(sd%3))
G={}
INT=('palacio','trono','casa','carcel','santuario'); MAR=('mar','tempestad','marsolo')
def lee(txt):
    for l in txt.strip().split('\n'):
        l=l.strip()
        if not l or l[0]=='#': continue
        a=[q.strip() for q in l.split('|')]; b,c=a[0].split(); c,_,rg=c.partition(':'); k=re.sub(r'\W','',b)[:5]+c+('v'+rg.split('-')[0] if rg else '')+'c'; s=a[1].split(); E=dict(b=b,c=int(c),k=k,set=s[0],sol='solo' in s,sd=zlib.crc32(k.encode())%9973,per=a[2],cos=a[3],alt=a[4],tit=a[5],dl=a[6] if len(a)>6 else '',tp='int' if s[0] in INT else 'mar' if s[0] in MAR else 'ext')
        for q in s[1:]:
            if q[0]=='#': E['sd']=int(q[1:])
        G[k]=E; globals()[k]=(lambda E:lambda night=False:monta(E,night))(E)
import re,glob as _g
for _f in sorted(_g.glob('/home/claude/b3/gu_*.txt')): lee(open(_f,encoding='utf-8').read())
def meta(k):
    E=G[k]; o={}; H=[]; C=E['cos']; ms=[i for i,q in enumerate(E['per'].split()) if q.endswith('!')] or [0]
    j=json_(k); H+=[(f'p{i}',46) for i in ms if f'p{i}' in j]
    if 'arca9' in j: H.append(('arca9',60))
    if 'luz9' in j and 'novia' not in E['per']: o['cielo']='luz9'
    if 'sol9' in j: o['rayos']=[('sol9',240)]; o['sinsol']=1; o['ys']=100
    if 'nube9' in j: H.append(('nube9',110))
    if 'lluvia9' in j or E['set']=='tempestad': o['lluvia']=1; o['sinsol']=1; o['ys']=80
    if E['set']=='cueva': o['sinsol']=1; o['ys']=60
    if 'altar' in C.split('@')[0] or ' altar@' in ' '+C or 'horno' in C: o['humo']=1.0
    if 'carrofuego' in C: o['brasas']=1; H=[]
    o['halo']=H; o['sx']=(110,240,330,480)[E['sd']%4]; return E['tp'],E['alt'],o
def json_(k):
    import json; return json.load(open(f'/home/claude/b3/out/{k}_d.json'))

# ---------------- escenas con decorado propio (la línea de gu_ da textos; aquí va el armado) ----------------
def marco6v45c(night=False):
    reset(); (skynight(moon=(-14,22),mst=1.3,low='#22406e',high='#050a1a',stars=1.2,cloud=.5) if night else skynight(moon=(-14,22),mst=1.6,low='#c08a78',high='#3a4a7a',stars=.35,cloud=.4)); HAZE[0]=HZ(night,'#a08a98' if not night else '#22304e',a=170,s=1.0); oleaje(night,.60,'#2a5a6c',13,70,-.62,.07,True); barca(-2.5,2.1,9,.62,night,-.05,False)
    who('jopen',1.75,1.35,-24,-.12,0,1.08,**JES); mark('p0',(1.75,1.3,1.75)); mark('jesus',(1.75,1.3,1.6))
    for n,x,y,rz,k,q in [('manC',-.85,1.95,62,3,dict(tunic='#efe8d8',aba='#3a62a8',haircol='#6a6055')),('jbless',-1.65,2.1,66,6,{}),('manB',-2.4,2.0,70,5,{}),('pull',-3.15,2.05,64,8,{}),('bowup',-3.85,2.05,60,2,{})]: who(n,x,y,rz,.62,k,**q)
    light('AREA',(3.6,4.4,4.6),(1.7,1.3,1.1),340,(1,.90,.74) if not night else (.80,.88,1),1.2); light('POINT',(-1.7,1.0,2.4),None,90,(1,.7,.4),.3); llave((.4,-2.4,4.0),(1.4,1.3,1.1),150,.9,(1,.94,.86)); light('AREA',(-2.6,-2.6,4.4),(-2.2,1.8,1.4),110,(1,.86,.68),1.2); frente(night,130,95,(.95,.92,.96)); camara(-.35,7.6,1.14,.4,1.34)
def lucas8v22c(night=False):
    reset(); HAZE[0]=('#7f8b94' if not night else '#141f38',170,.8,.62 if not night else .5)
    if night: skynight(moon=(24,-140),mst=.8,low='#1f3456',high='#050912',stars=.3,cloud=.8)
    else: skyday(elev=20,rot=-150,cloud=.92,cs=.9,sun=2.6,scol=(.92,.94,1),grad=[(0,'#c4c8c6'),(.12,'#8f9aa2'),(.34,'#55616e'),(1,'#2c3642')],ccol='#9aa2a8',cdark='#38424e',seed=7.7,cloudst=.95)
    mark('luna',(180,1000,150)); oleaje(night,1.0,'#1f4c58',5,70,-.3,.10,True)
    barca(-.1,1.2,-9,.62,night,.05,False); zc=.05+.62*1.09
    who('jopen',-1.35,.85,16,zc+.02,0,1.06,**JES); mark('p0',(-1.35,.85,zc+1.75)); mark('jesus',(-1.35,.85,2.4))
    for n,x,y,rz,k,q in [('kneelpray',-.35,.7,-60,8,dict(tunic='#e8e0cc',aba='#3a5a8a',haircol='#6a6055')),('raise',.5,1.2,-44,4,{}),('sitblind',1.0,.6,-52,2,{}),('pull',1.75,1.1,-56,7,{}),('bowup',2.35,1.0,-50,5,{}),('manC',-2.25,1.25,40,9,{})]: who(n,x,y,rz,zc,k,**q)
    if night: light('POINT',(-.2,-.1,zc+1.1),e=80,col=(1,.68,.34),size=.12)
    light('AREA',(0,-7,3.8),(-.2,.6,1.4),250 if not night else 160,(.96,.95,.96) if not night else (.76,.86,1),3.4); light('AREA',(-3.8,4.6,5.2),(-1.3,.8,1.7),360 if not night else 190,(1,.90,.70) if not night else (.75,.86,1),1.2)
    cam((-.05,-8.0,1.95),(-.05,0,1.52),41,8.4,6.3)
def marco4c(night=False):
    reset(); HAZE[0]=('#a9b4bc' if not night else '#1b2c4e',200,.75,.62 if not night else .5)
    if night: w=skynight(moon=(24,-140),mst=1.0,low='#2a4877',high='#070e22',stars=1.0,cloud=.4); moon(w,(.18,1,.17),.99988,5); glow(w,(.18,1,.17),'#a9c4f2',300,.6)
    else: w,*_=skyday(elev=16,rot=-160,cloud=.75,cs=.7,sun=3.6,scol=(1,.82,.56),grad=[(0,'#f0cfa0'),(.10,'#c9b8a8'),(.34,'#7f93ac'),(1,'#3f5878')],ccol='#d8c8b8',cdark='#5a6474',seed=4.4,cloudst=.8); glow(w,(.18,1,.10),'#ffe0a8',14,.7)
    mark('luna',(180,1000,150)); oleaje(night,.42,'#2a6470',9,z=0,crest=False)
    hm=lambda X,Y:-4+fbm(X*.007+9,Y*.007,5,8)**1.5*95*np.clip((Y-420)/120,0,1); grid(-700,700,400,800,340,110,hm,earth('#6d7a5a','#9aa078','#5a6a44',.4,.03))
    barca(.1,1.0,7,.62,night,-.02,False); zc=-.02+.62*1.09
    who('jopen',1.55,.72,-14,zc+.02,0,1.06,**JES); mark('p0',(1.55,.7,zc+1.75)); mark('jesus',(1.55,.7,2.4))
    for n,x,y,rz,k,q in [('kneelpray',.55,.55,58,8,dict(tunic='#e8e0cc',aba='#3a5a8a',haircol='#6a6055')),('raise',-.35,1.15,40,4,{}),('sitblind',-.75,.42,50,2,{}),('manC',-1.35,.95,50,7,{}),('manB',-2.15,.85,56,5,{}),('bowup',2.35,1.15,-40,9,{})]: who(n,x,y,rz,zc,k,**q)
    if night: light('POINT',(.2,-.2,zc+1.1),e=70,col=(1,.68,.34),size=.12)
    light('AREA',(0,-7,3.8),(.2,.6,1.4),230 if not night else 150,(1,.92,.80) if not night else (.76,.86,1),3.4); light('AREA',(3.6,4.6,5.2),(1.5,.7,1.7),320 if not night else 170,(1,.88,.62) if not night else (.75,.86,1),1.2)
    cam((.05,-8.0,1.95),(.05,0,1.52),41,8.4,6.3)

def genes3v1c(night=False):
    monta(G['genes3v1c'],night)
    from sc17 import serpiente
    x0,y0=-1.42,1.75; M_=simple('#4f6a2a',.26,.35); r_=rock('#8a7c68','#bdae92',1.6,.3); boulder((x0,y0,.28),(.46,.40,.34),r_,6,1,5,.3); boulder((x0+.05,y0+.02,.62),(.36,.32,.22),r_,9,1,5,.3)
    P=[]; N=70
    for i in range(N): t=i/(N-1); a=t*6.283*2.6; R=.30-.16*t; P.append((x0+R*math.cos(a),y0+R*.85*math.sin(a),.84+.14*t))
    bx,by,bz=P[-1]
    for k in range(1,22): t=k/21; P.append((bx+(.40*t**1.4),by-.10*math.sin(t*3.1)-.10*t,bz+.62*math.sin(min(1,t*1.12)*1.45)+.03*math.sin(t*6)))
    serpiente(P,M_,.052)
    e_=simple('#120c06',.2); hx,hy,hz=P[-1]; [boulder((hx+.05,hy+s*.045-.02,hz+.035),(.012,.012,.012),e_,1,0,3,0) for s in (-1,1)]
def genes7v17c(night=False):
    import sc11 as _11
    reset(); HAZE[0]=('#7f8b94' if not night else '#141f38',230,.8,.62 if not night else .5)
    if night: skynight(moon=(24,-140),mst=.9,low='#1f3456',high='#050912',stars=.25,cloud=.8)
    else: skyday(elev=20,rot=-150,cloud=.92,cs=.9,sun=2.6,scol=(.92,.94,1),grad=[(0,'#c4c8c6'),(.12,'#8f9aa2'),(.34,'#55616e'),(1,'#2c3642')],ccol='#9aa2a8',cdark='#38424e',seed=5.2,cloudst=.95)
    mark('luna',(180,1000,150)); mark('lluvia9',(0,4,4)); oleaje(night,1.0,'#1f4c58',5,80,-.3,.10,True)
    _11.casco_arca(Matrix.Translation((.6,24,-1.5))@Matrix.Rotation(math.radians(-13),4,'Z')@Matrix.Rotation(math.radians(2.5),4,'X')@Matrix.Rotation(math.radians(-1.8),4,'Y'),14.5,4.0,4.5)
    mark('p0',(.4,22,4.2)); wl=simple('#ffcf80',.3,0,'#ffb050',5 if night else 1.6)
    light('AREA',(0,-7,4.6),(.4,20,2.6),1400 if not night else 700,(.96,.95,.96) if not night else (.76,.86,1),4); light('AREA',(-16,30,16),(.6,24,3),5200 if not night else 2600,(1,.94,.82) if not night else (.75,.86,1),6)
    cam((0,-6.5,2.5),(.3,24,2.7),33,30,9)
def danie3v1c(night=False):
    monta(G['danie3v1c'],night)
    import col
    m0=set(bpy.data.materials); eo,ob,ce,H_=col.estatua(3.7,(4.4,40,.1),-6)
    for o in ob: bpy.data.objects.remove(o)
    eo.hide_render=False; eo.hide_viewport=False; oro=simple('#e0a52e',.28,1.0); haze(oro)
    for i in range(len(eo.data.materials)): eo.data.materials[i]=oro
    box((4.4,40,-.35),(4.4,4,1.0),ashlar('#c9b08a',1.2,.5,.02,.4),.05); light('AREA',(-8,20,16),(4.4,40,4),4200 if not night else 3000,(1,.86,.55),6)
def bestia(colores=('#a08a58','#5a4a30','#231b10'),mira=(.4,1.8),lleva=(0,7.2,-1.25),s=1.0,ojos='#ffb020'):
    """la bestia de siete cabezas y diez cuernos (mismo armado que el dragón de Apocalipsis 12), saliendo del agua"""
    import sc26 as _26,textwrap
    L=open('/home/claude/b3/sc26.py',encoding='utf-8').read().split('\n'); i0=next(i for i,l in enumerate(L) if l.startswith("    m,t,n,l=nt('escamas')")); i1=next(i for i,l in enumerate(L) if i>i0 and l.startswith('    for a_ in (0,1):')); T_=[l for l in L[i0:i1] if "'cola'" not in l and "'cuerpo')" not in l]
    cod=textwrap.dedent('\n'.join(T_)).replace('#c8281c',colores[0]).replace('#8a1410',colores[1]).replace('#2c0606',colores[2]).replace('#ffb020',ojos); a=set(bpy.data.objects); g=dict(vars(_26)); inv=(np.array([mira[0],mira[1],1.6])-np.array(lleva))/s; g.update(X=float(inv[0]),Y=float(inv[1]))
    exec(cod+"\nboulder((3.2,3.9,.75),(1.5,1.1,1.15),m,4,0,6,.12)",g); M=Matrix.Translation(lleva)@Matrix.Scale(s,4)
    for o in set(bpy.data.objects)-a: o.matrix_world=M@o.matrix_world
def apoca13c(night=False):
    monta(G['apoca13c'],night); bestia(lleva=(-.5,8.4,-1.5),s=1.12); light('AREA',(-6,2,7),(2.4,11,2.2),1500 if not night else 900,(1,.80,.62) if not night else (.7,.8,1),4)
def apoca6v1c(night=False):
    monta(G['apoca6v1c'],night)
    for (x,y,c,cr,t) in ((-3.2,3.1,'#f2efe8','#d8d2c6','#fffdf4'),(-1.75,4.6,'#a8341e','#5a140c','#8a1f24'),(1.9,4.6,'#1c1a1c','#0c0a0c','#3a3436'),(3.3,3.1,'#b8b070','#8a8448','#7a7a5a')):
        rz=52 if x<0 else -52; animal('caballo',x,y,.0,rz,1.0,c,.6 if x<0 else -.5,cr); who('jride',x-.02*(1 if x>0 else -1),y-.02,rz,.37,int(y*2),.97,tunic=t,haircol='#2a1a10',hd=.95)
def hecho10v9c(night=False):
    monta(G['hecho10v9c'],night); x0,y0,z0=1.55,4.1,.62; tl=fabric('#f4efe2')
    f=lambda X,Y:z0+.62*(np.abs(X-x0)/1.55)**2.4+np.where(Y<y0,.14,.55)*(np.abs(Y-y0)/.85)**2.2+.02*np.sin(X*9+Y*5)
    o=grid(x0-1.55,x0+1.55,y0-.85,y0+.85,90,50,f,tl); o.modifiers.new('s','SOLIDIFY').thickness=.03; cu=simple('#b89a68',.8)
    for a in (-1,1):
        for b in (-1,1): tubo_=__import__('sc17').tubo3; q=(x0+a*1.55,y0+b*.85,z0+(.75 if b<0 else 1.17)); tubo_([q,(x0+a*1.0,y0+b*.5,z0+3.4)],lambda t:.018,cu,8,'soga')
    animal('buey',x0-.55,y0-.05,z0+.03,50,.42,'#8a5a3a',.1); fiera('ciervo',x0+.62,y0+.1,z0+.05,-58,.42,.2); fiera('leon',x0+.08,y0+.25,z0+.02,-40,.38,.2); rebano([(x0+.15,y0-.35,30,.45,0)],lambda X,Y:X*0+z0+.03); [paloma((x0-.9+.9*i,y0-.2,z0+1.15+.1*i),.30,(-1)**i*50,.4) for i in range(3)]
    light('AREA',(x0-1,-1.5,4.6),(x0,y0,z0),180 if not night else 120,(1,.95,.84),1.4)
def zacar5c(night=False):
    monta(G['zacar5c'],night); pp=plaster('#ecdcb2'); tn=simple('#2a1c12',.8); M=Matrix.Translation((-2.5,5.6,1.95))@Matrix.Rotation(math.radians(9),4,'Y')@Matrix.Rotation(math.radians(8),4,'Z')
    w,h=3.3,1.25; o=grid(-w/2,w/2,-h/2,h/2,120,20,lambda X,Y:.10*np.sin(X*2.1)+.0*Y,pp); R=Matrix.Rotation(math.radians(80),4,'X'); o.data.transform(M@R); o.modifiers.new('s','SOLIDIFY').thickness=.015
    for a in (-1,1): q=lathe([(.001,-h/2-.16),(.05,-h/2-.15),(.05,-h/2),(.15,-h/2),(.15,h/2),(.05,h/2),(.05,h/2+.15),(.001,h/2+.16)],(0,0,0),pp,28); q.data.transform(M@Matrix.Translation((a*(w/2+.06),-.02,0)))
    r=np.random.RandomState(5)
    for c in range(5):
        for l in range(9):
            x=-w/2+.42+.60*c; L_=.46*r.uniform(.6,1); z=.46-.115*l; y=-.10*math.sin(0)-.022
            yy=-(.10*math.sin((x)*2.1)); q=box((x,yy*-1*0-.03-.10*0,z),(L_,.006,.026),tn,0); q.data.transform(Matrix.Translation((0,-.10*math.sin(x*2.1)*math.sin(math.radians(80))*1.0,0))); q.data.transform(M)
    light('AREA',(-2.4,-1.5,4.2),(-2.1,4.4,2.4),260 if not night else 190,(1,.93,.78),1.6)
def job41c(night=False):
    monta(G['job41c'],night)
    from sc17 import tubo3
    m,t,n,l=nt('leviatan'); p=P(n) if False else next(x for x in n if x.type=='BSDF_PRINCIPLED'); tc=n.new('ShaderNodeTexCoord').outputs['Object']; v=n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=5; l.new(tc,v.inputs['Vector']); r_=ramp(n,l,v.outputs[0],[(.0,'#4f7a72'),(.45,'#24423f'),(.8,'#0a1615')]); l.new(r_.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.28; b=bump(n,l,v.outputs[0],.9,.08); b.invert=True; l.new(b.outputs[0],p.inputs['Normal'])
    y=13; hu=simple('#d8ccb0',.4)
    for (cx,w,h,r) in ((-6.2,1.1,1.0,.42),(-3.4,1.4,1.7,.56),(.2,1.6,2.1,.66)):
        a=[(cx-w*math.cos(t),y+.4*math.sin(t*.7),-1.2+(h+1.0)*math.sin(t)) for t in np.linspace(0,math.pi,17)]; tubo3(a,lambda t,r=r:r*(.75+.25*math.sin(t*3.14)),m,26,'anillo')
        for q in range(3,14): z=a[q]; k=(q-8)*math.pi/16; c=lathe([(.10,0),(.05,.22),(.002,.42)],(0,0,0),m,7); c.data.transform(Matrix.Translation((z[0]+math.sin(k)*r*.9,z[1],z[2]+math.cos(k)*r*.9))@Matrix.Rotation(k,4,'Y'))
    ne=[(3.6,y,-1.2),(3.3,y,.3),(3.5,y-.1,1.25),(4.1,y-.3,1.85),(4.8,y-.6,2.0)]; tubo3(ne,lambda t:.72-.26*t,m,28,'cuello'); hx,hy,hz=4.9,y-.7,2.0; M=Matrix.Translation((hx,hy,hz))@Matrix.Rotation(math.radians(-128),4,'Z')@Matrix.Rotation(math.radians(16),4,'Y')
    for c,s_ in (((0,0,0),(.72,.50,.42)),((.75,0,-.04),(.72,.34,.22)),((.66,0,-.36),(.66,.28,.12))): q=boulder((0,0,0),s_,m,3,0,5,.08); q.data.transform(M@Matrix.Translation(c)@(Matrix.Rotation(.20,4,'Y') if c[2]<-.3 else Matrix()))
    oj=simple('#ffd040',.2,0,'#ffb020',7); [(lambda q:q.data.transform(M@Matrix.Translation((.34,s*.36,.22))))(boulder((0,0,0),(.09,.06,.075),oj,1,0,3,.02)) for s in(-1,1)]
    [(lambda q:q.data.transform(M@Matrix.Translation((.5+.13*j,s*.22,-.17))@Matrix.Rotation(3.14,4,'X')))(lathe([(.035,0),(.002,.16)],(0,0,0),hu,7)) for j in range(6) for s in(-1,1)]
    light('AREA',(2,4,8),(1,y,1.2),2200 if not night else 1300,(.95,.95,1),5)

# ---- las escenas del Calvario, una por cada momento (Juan 19 y Lucas 23) ----
def _mk(l):
    for i,p in enumerate(l): mark(f'p{i}',p)
def _titulo(x,y,rz,z0,s=1.0):
    """letrero en hebreo, griego y latín (Juan 19:20)"""
    F=bpy.data.fonts.load('/home/claude/b3/letra.ttf',check_existing=True); M=Matrix.Translation((x,y,z0))@Matrix.Rotation(math.radians(rz),4,'Z'); o=box((0,-.03,0),(1.02*s,.045,.44*s),plaster('#d8c8a0'),.012); o.data.transform(M); tn=simple('#26160c',.9)
    for tx,sz,dz in (('\u05d9\u05e9\u05d5\u05e2 \u05d4\u05e0\u05e6\u05e8\u05d9 \u05de\u05dc\u05da \u05d4\u05d9\u05d4\u05d5\u05d3\u05d9\u05dd'[::-1],.088,.125),('ΙΗΣΟΥΣ Ο ΝΑΖΩΡΑΙΟΣ Ο ΒΑΣΙΛΕΥΣ ΤΩΝ ΙΟΥΔΑΙΩΝ',.043,0),('IESVS NAZARENVS REX IVDAEORVM',.060,-.125)):
        cu=bpy.data.curves.new('t','FONT'); cu.font=F; cu.body=tx; cu.size=sz*s; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.extrude=.002; oo=bpy.data.objects.new('t',cu); S().collection.objects.link(oo); cu.materials.append(tn); oo.matrix_world=M@Matrix.Translation((0,-.057,dz*s))@Matrix.Rotation(math.pi/2,4,'X')
def _tinieblas(night,a='#7a4a38',b='#3c3036',c='#1c1f28',d='#0b0d13'):
    """hubo tinieblas sobre la tierra desde la hora sexta: cielo cubierto y oscuro a mediodía"""
    if night: return
    for o in [o for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='SUN']: o.data.energy*=.35
    skyday(elev=14,rot=-138,cloud=1.0,cs=.7,sun=1.5,scol=(1,.72,.5),grad=[(0,a),(.10,b),(.30,c),(1,d)],ccol='#3a363c',cdark='#0e1016',seed=4.6,cloudst=.9)
def _luzcal(night,t,e=560): light('AREA',(-1.4,-4.0,7.0),t,e*(.85 if night else 1),(1,.86,.66) if not night else (.80,.88,1),1.6)
def juan19v17c(night=False):
    import sc58 as _5
    z=_5.loma(night,4.4,am=1.0,cl=.8); _5.crucif(.75,3.1,-6,0,1.85,z,True); zc=z(.75,3.1)+1.85+1.30; _titulo(.75,3.08,-6,zc,1.35)
    R=_5.P('pilato=V:manC -2.35 1.15 62 2 t=blanco a=rub h=gcan; sacer=S:orator -1.35 1.25 -70 4 t=blanco a=vino; griego=manB -.35 1.05 170 1 t=cel; mujer=womA 1.95 1.15 -168 3 t=ocre v=blanco; niño=childA 2.55 .85 -172 2; viejo=V:manC 3.15 1.35 -155 6 t=crema a=verde h=cano; g1=guerrero 3.75 2.1 -130 1',z)
    _mk([(-2.35,1.1,z(-2.35,1.1)+1.8),(-1.35,1.2,z(-1.35,1.2)+1.8)]); mark('cruz',(.75,3.0,zc)); _luzcal(night,(.75,2.9,2.8)); llave((-1.6,-2.0,4.0),(-.4,1.2,1.2),120); (torchpole(-3.4,1.6,z(-3.4,1.6),1.9,110) if night else None); frente(night,190,150); camara(.35,8.7,2.42,.0,1.55)
def juan19v23c(night=False):
    import sc58 as _5
    z=_5.loma(night,6.1,am=.9); _5.crucif(.45,3.6,-4,0,1.85,z,True)
    R=_5.P('g3=guerrero 1.75 1.75 -40 3; g4=guerrero -2.05 1.85 48 2; madre=womA 2.95 2.5 -150 1 t=cel v=blanco; juan=manB 3.45 2.3 -150 3 t=crema a=verde h=cast; m2=womA -3.35 2.6 150 4 t=rosa v=blanco',z)
    # la túnica sin costura, extendida en el suelo, y los dados
    x0,y0=-.10,.95; tl=fabric('#e8ddc4'); f=lambda X,Y:.02+.035*(.5+.5*np.sin(X*17+Y*9))*np.clip(1-(np.abs(X)/.62)**4,0,1)
    V=[];Fc=[];nx,ny=80,60
    for j in range(ny):
        for i in range(nx):
            u=-1+2*i/(nx-1); v=-1+2*j/(ny-1); an=.27+.15*(1-(v+1)/2)+(.30*math.exp(-((v-.62)/.20)**2)); X=u*an*1.25; Y=v*.50; a=math.radians(74); X,Y=X*math.cos(a)-Y*math.sin(a),X*math.sin(a)+Y*math.cos(a); V.append((x0+X*1.5,y0+Y*1.1,z(x0+X*1.5,y0+Y*1.1)+float(f(X,Y))+.02))
    Fc=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]; o=mesh('tunica',V,Fc,tl)
    try: o.modifiers.new('s','SOLIDIFY').thickness=.02
    except Exception: pass
    hu=simple('#efe6cf',.4); [box((x0+dx,y0+dy,z(x0+dx,y0+dy)+.10),(.065,.065,.065),hu,.008) for dx,dy in ((.10,-.30),(.24,-.24))]
    for n,x,y,rz,k in (('sitblind',-1.05,.95,62,1),('sitblind',.95,.95,-62,4)):
        who(n,x,y,rz,z(x,y)+.02,k,1.03,tunic='#8a2a22',haircol='#1d130c',hd=.95)
        zc=z(x,y)
    casco=simple('#8a8f98',.3,.9); [lathe([(.15,0),(.15,.06),(.13,.14),(.08,.19),(.001,.21)],(x,y,z(x,y)+.01),casco,28) for x,y in ((-1.75,.75),(1.62,.72))]
    _mk([(-1.05,.9,z(-1,.9)+1.0),(.95,.9,z(.9,.9)+1.0)]); _luzcal(night,(.3,2.6,2.0),520); llave((-1.4,-1.8,3.9),(0,1.0,.6),130); (fogata(-2.7,1.2,z(-2.7,1.2),.8,120) if night else None); frente(night,200,160); camara(0,8.2,1.74,.0,1.80)
def juan19v28c(night=False):
    import sc58 as _5
    from sc17 import tubo3
    z=_5.loma(night,8.8,am=.95,cl=1.0,lo='#5a4a52'); _5.crucif(.15,2.9,-4,0,1.75,z,True); zj=z(.15,2.9); _tinieblas(night,'#8a5a44','#4e4046','#2a2e3a','#12151d')
    R=_5.P('g1=guerrero 1.55 2.0 -146 1; madre=womkneel -1.35 1.45 146 1 t=cel v=blanco; juan=manB -2.0 1.65 140 3 t=crema a=verde h=cast; magda=womkneel -.55 1.15 160 2 t=rojo v=crema; g2=guerrero 2.85 1.7 -140 2; m3=womA -3.05 1.7 136 4 t=gris v=gris',z)
    q=mano(R['g1'],'R',(0,-.05,.0)); fin=Vector((.27,2.60,zj+2.44)); tubo3([(q[0]+(q[0]-fin.x)*.18,q[1]+(q[1]-fin.y)*.18,q[2]-(fin.z-q[2])*.18),tuple(fin)],lambda t:.013,rock('#5a4a2a','#8a7444',6,.2),10); boulder(tuple(fin),(.085,.075,.075),rock('#a88a50','#d0b070',9,.35),3,0,4,.35); jar(2.15,1.25,z(2.15,1.25),.62)
    _mk([(.15,2.8,zj+2.6),(-1.35,1.4,z(-1.3,1.4)+1.05)]); _luzcal(night,(.15,2.7,2.6),500); llave((-1.6,-2.0,4.0),(-.8,1.3,1.1),100); (torchpole(3.5,2.2,z(3.5,2.2),2.0,110) if night else None); frente(night,170,150); camara(-.05,7.5,1.86,.0,1.62)
def juan19v31c(night=False):
    import sc58 as _5
    from sc17 import tubo3
    z=_5.loma(night,3.3,am=.95,cl=1.0,lo='#5a4a52'); _5.crucif(.35,2.9,8,0,1.75,z,True); _5.crucif(3.0,3.3,-14,3,1.65,z,tunic='#94826a',haircol='#15100c'); zj=z(.35,2.9)
    R=_5.P('g1=guerrero -.95 1.95 128 1; juan=manB -2.45 1.35 128 3 t=crema a=verde h=cast; madre=womkneel -3.05 1.05 128 1 t=cel v=blanco; g2=guerrero 1.75 1.85 -150 2; g3=guerrero 2.75 1.75 -158 3; mujer=womA -3.75 1.65 124 4 t=rosa v=blanco',z)
    q=mano(R['g1'],'R',(0,-.05,.0)); fin=Vector((.20,2.66,zj+2.02)); d=(Vector(q)-fin); tubo3([tuple(Vector(q)+d*.45),tuple(fin-(-d).normalized()*0+d.normalized()*.20)],lambda t:.017,rock('#5a3a22','#7a5634',6,.2),10); hj=lathe([(.001,.24),(.030,.10),(.016,.0),(.001,0)],(0,0,0),simple('#b8bcc2',.22,1),16); hj.data.transform(Matrix.Translation(fin+d.normalized()*.22)@(-d).to_track_quat('Z','Y').to_matrix().to_4x4())
    _mk([(-2.45,1.3,z(-2.4,1.3)+1.8),(-.95,1.9,z(-.9,1.9)+1.8)]); mark('cruz',(.35,2.8,zj+2.4)); _luzcal(night,(.3,2.7,2.5),520); llave((-1.6,-2.0,4.0),(-1.2,1.3,1.2),105); (torchpole(-1.7,2.6,z(-1.7,2.6),2.0,110) if night else None); frente(night,180,150); camara(0,7.7,1.80,.0,1.62)
def lucas23v32c(night=False):
    """Jesús y el ladrón que cree, mirándose de cruz a cruz; el otro mira hacia otro lado"""
    import sc58 as _5
    z=_5.loma(night,7.7,am=1.0,cl=.75); _5.crucif(-.55,2.9,-20,0,1.75,z,True); _5.crucif(1.95,2.7,24,1,1.68,z,tunic='#a08e70',haircol='#1d130c'); _5.crucif(-3.15,3.5,-34,3,1.6,z,tunic='#94826a',haircol='#15100c')
    R=_5.P('mujer=womkneel -1.55 1.15 158 1 t=cel v=blanco; m2=womA -2.35 1.05 150 4 t=rosa v=blanco; g1=guerrero .65 1.65 170 1; g2=guerrero 3.35 1.75 -140 2',z)
    light('AREA',(1.2,-1.4,5.0),(1.95,2.7,2.6),150 if not night else 110,(1,.90,.70),.9)
    _mk([(-.55,2.8,z(-.5,2.9)+2.75),(1.95,2.6,z(1.9,2.7)+2.65)]); _luzcal(night,(.5,2.7,2.6),560); llave((-1.6,-2.0,4.0),(-.8,1.2,1.1),85); (torchpole(-3.6,1.7,z(-3.6,1.7),2.0,110) if night else None); frente(night,190,150); camara(-.05,7.0,2.05,.0,1.72)
def lucas23v44c(night=False):
    import sc58 as _5
    z=_5.loma(night,9.4,am=1.0,cl=1.0,lo='#3a3236',hi='#0c0e16'); _tinieblas(night); _5.crucif(.85,3.1,-10,0,1.85,z,True); _5.crucif(3.35,3.6,-20,1,1.7,z,tunic='#a08e70',haircol='#1d130c'); _5.crucif(-1.95,3.8,14,3,1.7,z,tunic='#94826a',haircol='#15100c')
    guerrero(-.55,1.55,z(-.55,1.55),148,1.05,0,'#9a9ea6',tun='#8a2a22',cresta='#a02c28',lanza=False,escudo=False); R=_5.P('g2=guerrero 2.35 1.75 -150 2; m1=womkneel -1.75 1.15 146 1 t=cel v=blanco; m2=womA -2.65 1.25 142 4 t=gris v=gris; h=publican -3.45 1.45 138 5 t=tierra; m3=womkneel 1.45 1.05 -166 2 t=rojo v=crema',z)
    _mk([(-.55,1.5,z(-.55,1.5)+1.85)]); mark('jesus',(.85,3.0,z(.8,3.1)+2.8)); light('AREA',(-.6,-1.5,7.2),(.85,3.0,2.7),330,(1,.88,.68) if not night else (.80,.88,1),.7); llave((-1.6,-2.0,4.0),(-.4,1.3,1.2),85); (torchpole(-1.15,2.7,z(-1.15,2.7),2.0,120) if night else None); frente(night,120,130); camara(.05,7.7,1.92,.0,1.62)

def job41v12c(night=False):
    a=G['job41c']; G['job41c']=dict(G['job41v12c'])
    try: job41c(night)
    finally: G['job41c']=a
def juan3v9c(night=False):
    """la serpiente de bronce en el asta, entre las tiendas (Números 21, Juan 3:14)"""
    monta(G['juan3v9c'],night); from sc17 import serpiente,tubo3
    x0,y0=1.05,4.3; wd=rock('#5a3d26','#8a6440',6,.2); tubo3([(x0,y0,-.2),(x0,y0,2.75)],lambda t:.055,wd,12); tubo3([(x0-.62,y0,2.36),(x0+.62,y0,2.36)],lambda t:.042,wd,10); br=simple('#c8812e',.24,1.0); Pt=[]
    for i in range(90): t=i/89; a=t*6.283*2.6; Pt.append((x0+.15*math.cos(a),y0+.15*math.sin(a),1.02+1.22*t))
    Pt+=[(x0+.05-.05*k,y0-.14-.05*k,2.30+.075*k-.010*k*k) for k in range(1,6)]; serpiente(Pt,br,.056); mark('serpiente',(x0,y0,1.9)); light('POINT',(x0-.4,y0-1.1,2.4),e=46,col=(1,.8,.45),size=.25)
def mateo27v27c(night=False):
    from sc62 import corona_
    monta(G['mateo27v27c'],night); e=[q for n,q in INST if n=='manB' or n=='manC'][0]; corona_(e)
    for x,y,rz,k in ((-.95,1.05,48,1),(1.05,.95,-50,4)): who('kneelpray',x,y,rz,0,k,1.04,tunic='#8a2a22',aba='#8a2a22',haircol='#1d130c',hd=.95); lathe([(.15,0),(.15,.06),(.13,.14),(.08,.19),(.001,.21)],(x+(.55 if x>0 else -.55),y-.25,.01),simple('#8a8f98',.3,.9),28)
def lucas24v50c(night=False):
    monta(G['lucas24v50c'],night); e=INST[0][1]; e.location.z+=.72; e.location.y+=1.6; e.location.x=.1; bpy.context.view_layer.update(); mark('jesus',(.1,4.7,e.location.z+1.7)); light('POINT',(.1,4.0,e.location.z+.2),None,60,(1,.90,.66),.5)
def marco15v21c(night=False):
    """a la hora tercera, los sacerdotes y los que pasan se burlan"""
    import sc58 as _5
    z=_5.loma(night,2.7,am=1.0,cl=.35); _5.crucif(.0,3.0,0,0,1.85,z,True); _5.crucif(-2.55,3.4,20,1,1.7,z,tunic='#a08e70',haircol='#1d130c'); _5.crucif(2.6,3.4,-20,3,1.7,z,tunic='#94826a',haircol='#15100c')
    R=_5.P('s1=S:orator -1.25 1.35 150 1 t=blanco a=vino; s2=S:manC -2.05 1.15 140 2 t=blanco a=azul; f=pharisee 1.05 1.25 -158 4 t=blanco a=negro h=osc; h=raise 1.95 1.15 -150 5 t=mostaza; simon=publican -3.35 1.5 118 6 t=gris a=pardo h=osc; g=guerrero 3.35 1.75 -140 2; m=womA .15 .75 178 3 t=cel v=blanco',z)
    _mk([(-1.25,1.3,z(-1.25,1.3)+1.8)]); mark('cruz',(0,2.9,z(0,3)+2.7)); _luzcal(night,(0,2.8,2.7),560); llave((-1.6,-2.0,4.0),(-.2,1.2,1.2),110); (torchpole(-3.8,2.2,z(-3.8,2.2),2.0,110) if night else None); frente(night,210,150); camara(0,8.1,2.0,.0,1.66)
def exodo14c(night=False):
    """Faraón alcanza a Israel junto al mar con sus carros dorados (Éxodo 14:5-14). La fabrica ex14.py (carros en capa propia con movimiento y polvo)"""
    import corcel as Q; Q.CORCELES.clear(); Q.MS.clear(); Q.CC.clear()
    reset(); (skynight(moon=(24,26),mst=1.1,low='#33456e',high='#060b1f',stars=1.6,cloud=.4) if night else cielo(night,17,-128,.55,5.3,'#e6c89c',a=260,scol=(1,.84,.60))); HAZE[0]=HZ(night,'#dcc29a',a=230,s=.7)
    CR=[(3.35,5.0,-58,1.08),(8.0,6.6,-60,1.0),(2.6,9.4,-52,1.02),(5.6,11.2,-54,1.0),(10.6,10.8,-60,1.0),(-.2,14.0,-46,1.0),(9.8,16.0,-56,1.0),(4.2,17.5,-50,1.0),(14.5,18.5,-60,1.0),(.6,23,-44,1.0),(8.6,24,-52,1.0),(16,27,-58,1.0),(4.6,31,-48,1.0)]
    f0=lambda X,Y:(fbm(X*.22+2,Y*.22,14,6)-.5)*.34+(fbm(X*1.4,Y*1.4,7,5)-.5)*.10-1.7*np.clip((-4.3-X-.10*np.clip(Y,0,40))/3.0,0,1)
    def huella(X,Y):
        d=np.zeros_like(X); pis=fbm(X*3.1+9,Y*3.1,5,4)
        for x,y,rz,s in CR[:6]:
            a=math.radians(rz); u=np.array([-math.sin(a),math.cos(a)]); v=np.array([math.cos(a),math.sin(a)]); L=(X-x)*u[0]+(Y-y)*u[1]; T=(X-x)*v[0]+(Y-y)*v[1]; q=np.clip((L-.75)/.3,0,1)*np.clip((26-L)/8,0,1); T=T+.10*np.sin(L*.5+x)*np.clip(L/6,0,1)
            for w in(-.74*s,.74*s): e=np.abs(T-w); d+=q*(-.055*np.exp(-(e/.055)**2)+.030*np.exp(-((e-.12)/.055)**2))
            q2=np.clip((L+2.6)/.6,0,1)*np.clip((26-L)/8,0,1)*np.exp(-(T/.62)**4)
            for w,ph in((-.52,0),(-.28,.5),(.28,.25),(.52,.75)): c=((L/.62+ph)%1-.5)*.62; e=np.hypot(c,T-w*s); d+=q2*(-.050*np.exp(-(e/.075)**2)+.022*np.exp(-((e-.13)/.045)**2))
        return d
    ond=lambda X,Y:.011*np.sin(X*9+Y*17+5*fbm(X*.7,Y*.7,3,4))*np.clip((fbm(X*.5+4,Y*.5,8,4)-.42)*5,0,1)
    bo=lambda X,Y,m=.8:np.clip(np.minimum(np.minimum(X+6.5,15-X),np.minimum(Y+3.5,17-Y))/m,0,1)
    f=lambda X,Y:f0(X,Y)+huella(X,Y)*bo(X,Y)
    E_=earth('#8a6a4a','#c29e70','#6d6440',.03,.8); grid(-60,60,-9,90,620,440,lambda X,Y:f0(X,Y)-.16*bo(X,Y),E_); grid(-6.5,15,-3.5,17,900,860,lambda X,Y:f(X,Y)+ond(X,Y)*bo(X,Y)-.03*(1-bo(X,Y,.35)),E_); z=seat(f0)
    grid(-140,-3.6,-9,240,300,320,lambda X,Y:-.52+(fbm(X*.5,Y*.7,4,5)-.5)*.10,water('#14506a' if not night else '#0c2c4a',.06,1.6,.45,.07,(1,2,1))); montes(('#8a6a4a','#bc9468','#7a5f44'),.05,34,y0=95,z0=-4)
    rocks(150,(-3.4,9,-4,4),f,rock('#7a5a44','#a8825f',1.1,.2),(.02,.12),6); rocks(420,(-4,12,-4,14),f,rock('#8a6a4e','#b8946c',2.0,.1),(.008,.035),7)
    # Israel junto al mar
    R=P('moises=V:raise -1.55 1.35 26 0 t=blanco a=rojo h=cano; aaron=V:manC -2.35 1.75 66 3 t=crema a=azul h=cano; m1=womkneel -.75 .85 20 1 t=cel v=blanco; n1=childA -2.0 .85 70 2; m2=womA -.35 1.55 128 4 t=mostaza v=blanco; h1=run -3.35 1.25 -78 5 t=tierra a=pardo h=osc; v1=V:bow -2.85 .60 40 6 t=gris h=cano; h2=raise -1.0 2.35 140 7 t=arena a=ocre h=osc; m3=womA -3.0 2.35 -60 2 t=rosa v=blanco; h3=V:manB -.1 2.2 120 6 t=lino a=verde h=gcan',z); staff(R['moises'],'R',1.9)
    pillar(-3.2,44,30,1.7,2.8,'#ffffff' if not night else '#ff9a48',layers=5,alpha=.85,tw=1.2,z0=1.0,**(dict(em=('#ff6a14',.42)) if night else {}))
    _mk([(-1.55,1.3,z(-1.55,1.3)+1.8)]); mark('faraon',(3.4,5.4,z(3.4,5.4)+2.3)); llave((-2.6,-1.5,4.7),(-1.3,1.45,1.3),190); light('AREA',(4.5,3.0,6.0),(2.6,4.8,1.3),900 if not night else 620,(1,.86,.58) if not night else (.72,.84,1),2.2)
    if night: torchpole(-3.5,2.4,z(-3.5,2.4),2.1,140); light('AREA',(2,10,8),(3,14,1),1500,(.6,.75,1),6)
    frente(night,260,170); camara(.45,8.5,1.50,.0,2.30)
    # ejército de Faraón: queda aparte en CARROS para dibujarlo en capas
    antes=set(bpy.context.scene.objects); nI=len(INST); W=[]
    import os; et=os.environ.get('E14','')
    for i,(x,y,rz,s) in enumerate(CR):
        if et=='pases' or (et=='capab' and i) or (et=='capaa' and not 0<i<5) or (et=='capaf' and i<5): W.append([]); continue
        a=set(bpy.context.scene.objects); Q.carro_real(Matrix.Translation((x,y,z(x,y)))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Scale(s,4),(0,1,2,3)[i%4],i*11,i<5,True,i,i==0)
        if i==0: crown([q for n,q in INST if n=='guerrero'][-1],'#f0b93a')
        W.append([o for o in bpy.context.scene.objects if o not in a])
    a=set(bpy.context.scene.objects); r=np.random.RandomState(7)
    for i in range(0 if et in('pases','capab','capaa') else 14): x,y=float(r.uniform(1,17)),float(r.uniform(24,42)); guerrero(x,y,z(x,y),float(r.uniform(-60,-36)),1.05,i,'#c98f2e',tun='#d8cbae',lo=True,escudo=i%2==0,grebas=False)
    W.append([o for o in bpy.context.scene.objects if o not in a]); G['exodo14c_w']=(W,nI,CR)

# ---- 29 dic: escenas corregidas (arca en carro de bueyes, carro de fuego, David por la ventana)
G['1samu19c']['alza']={0:.22}
