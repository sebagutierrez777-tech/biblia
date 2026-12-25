import sys; sys.path.insert(0,'/home/claude/b3')
import sprites as Q
from sprites import *
def pez_(c1,c2,met=.35):
    m=simple(c1,.28,met); m2=simple(c2,.35,met*.6); pr=[(.001,-.72),(.07,-.70),(.16,-.60),(.24,-.40),(.275,-.15),(.25,.12),(.17,.36),(.09,.54),(.055,.62)]; o=lathe(pr,(0,0,0),m,48); o.data.transform(Matrix.Translation((0,0,.5))@Matrix.Rotation(1.5708,4,'Y')@Matrix.Diagonal((1,.55,1,1))); [tubo3([(-.36,-.128,.70),(-.31,-.158,.55),(-.35,-.12,.36)],lambda t:.010,m2,6)]; mesh('co',[(.52,0,.5),(.95,-.02,.78),(.84,0,.5),(.95,.02,.22)],[(0,1,2),(0,2,3)],m2,False).modifiers.new('s','SOLIDIFY').thickness=.03; mesh('al',[(-.2,0,.72),(.12,0,.98),(.28,0,.72)],[(0,1,2)],m2,False).modifiers.new('s','SOLIDIFY').thickness=.03; mesh('ab',[(-.1,-.1,.36),(.1,-.2,.16),(.16,-.1,.36)],[(0,1,2)],m2,False).modifiers.new('s','SOLIDIFY').thickness=.03; boulder((-.52,-.085,.56),(.045,.03,.045),simple('#f4f0e2',.3),1,0,4,.0); boulder((-.53,-.112,.56),(.026,.02,.026),simple('#100c08',.1),1,0,4,.0)
wd=lambda:rock('#5a3d26','#8a6440',6,.2)
def tronco():
    for a,b,r in (((-.8,0,.3),(.8,0,.42),.17),((-.1,0,.36),(.15,-.1,.85),.06)): lathe([(.001,0),(r,0),(r*.9,(Vector(b)-Vector(a)).length),(.001,(Vector(b)-Vector(a)).length)],(0,0,0),wd(),20).data.transform(Matrix.Translation(a)@(Vector(b)-Vector(a)).to_track_quat('Z','Y').to_matrix().to_4x4())
def ola():
    m=water('#2a8aa4',.05,2.0,.3,.05,(1,1,1)); fo=simple('#f3f8f8',.8); H=lambda x:.95*math.exp(-((x+.15)/.55)**2)+.45*math.exp(-((x-.75)/.32)**2)+.25*math.exp(-((x+1.0)/.25)**2)
    V=[];n,k=90,30
    for i in range(n):
        x=-1.35+2.7*i/(n-1); h=max(.02,H(x)*min(1,(1.35-abs(x))*4))
        for j in range(k): t=j/(k-1); V.append((x+.34*h*t**2,.5-1.0*t if t<.5 else -.15*(t-.5)*2*h-.0,h*(2*t if t<.5 else 1-.25*(t-.5)*2)) if False else (x+.42*h*t**2.2,.55-.75*t+.10*h*t,h*math.sin(t*1.75)))
    o=mesh('ol',V,[(i*k+j,(i+1)*k+j,(i+1)*k+j+1,i*k+j+1) for i in range(n-1) for j in range(k-1)],m); o.modifiers.new('s','SOLIDIFY').thickness=.04
    V2=[];q=16
    for i in range(n):
        x=-1.35+2.7*i/(n-1); h=max(.02,H(x)*min(1,(1.35-abs(x))*4))
        for j in range(q): t=j/(q-1); V2.append((x+.42*h*.985+.10*h*t,-.20+.10*h-.28*t*(.3+h),h*.985*(1-t**1.6)))
    mesh('fr2',V2,[(i*q+j,i*q+j+1,(i+1)*q+j+1,(i+1)*q+j) for i in range(n-1) for j in range(q-1)],m)
    r=np.random.RandomState(3)
    for i in range(230):
        x=r.uniform(-1.25,1.25); h=H(x)*min(1,(1.35-abs(x))*4)
        if h<.12: continue
        u=abs(r.normal(0,.22)); boulder((x+.44*h+r.normal(0,.03),-.24+.08*h-.30*u*h-r.rand()*.05,h*(1-u*.9)+r.normal(0,.02)),(.035+.05*r.rand()*(1-u),)*3,fo,i,0,3,.5)
def roca(): st=rock('#5a5a5e','#9a9a98',1.8,.3); boulder((0,0,.45),(.72,.6,.62),st,5,3,6,.6); boulder((.6,-.2,.2),(.36,.32,.32),st,8,2,5,.6); r=np.random.RandomState(2); [boulder((math.cos(a)*.95,math.sin(a)*.7-.1,.04),(.12,.09,.06),simple('#f3f8f8',.8),i,0,3,.4) for i,a in enumerate(r.uniform(3.0,6.4,46))]
A2={
 'pez':(lambda:pez_('#8fb4c4','#5f8aa0'),420,300,.5,3.2,1.0,60),'pezoro':(lambda:pez_('#f0b428','#e07a1a',.6),420,300,.5,3.2,1.0,60),'tronco':(tronco,420,300,.45,3.6,1.4,60),
 'ola':(ola,480,360,.5,5,1.5,60),'roca':(roca,420,380,.42,4.6,1.9,60),
 'barcaj':(lambda:barca(0,0,168,.55,False,0,vela=True),620,700,2.0,18,6.4,60),'barcap':(lambda:barca(0,0,168,.55,False,0,vela=False),620,560,1.2,16,6.6,60),
 'leonf':(lambda:fiera('leon',0,0,0,-8,1.0,.2),460,480,.72,4.2,1.5,55),'osof':(lambda:fiera('oso',0,0,0,-8,1.05,.1),460,480,.70,4.2,1.5,55),'ovejaf':(lambda:rebano([(0,0,-20,1.2,0)],lambda X,Y:X*0),460,480,.6,4.2,1.5,55),
 'mata':(lambda:(lambda st:[boulder((x,y,h*.55),(r,r*.75,h),st,i+3,i,6,.55) for i,(x,y,r,h) in enumerate(((-.62,0,.46,.36),(.05,-.12,.56,.44),(.70,.02,.44,.32),(-.2,-.45,.26,.16),(.48,-.46,.22,.14)))])(rock('#8a7a64','#c4b294',1.8,.3)),620,320,.34,4.8,1.6,55),
}
def esc_(f,n,w=720,h=1040,sp=40):
    f(); s=S(); s.render.resolution_x=w; s.render.resolution_y=h; s.cycles.samples=sp; render(O+n+'.png'); print('OK',n,flush=True)
def f_prado(): z=ext(False,433.0,30,.4,'#d8e0c0',.62,30,flo=2600,arb=((-7,13,1.6),(8,15,1.7),(-12,18,1.5))); frente(False,200,120); cam((0,-6,7.2),(0,3.4,0),30,12,8)
def f_mar(col='#2f7f98',tor=False):
    reset(); (cielo(False,38,-140,.5,4.4,'#bcd4dc',a=260) if not tor else cielo(False,30,-140,1.0,7.7,'#5a6a78',a=120)); HAZE[0]=None; sea(0,-30,False,col); light('AREA',(-6,-4,12),(0,4,0),900 if not tor else 300,(1,.96,.86) if not tor else (.7,.8,1),4); cam((0,-3,15),(0,2.2,0),30,14,16)
def f_babel():
    z=desi(False,441,30,.4,'#ecd6a6',50,('#b08a58','#d8b880')); [house(x,y,4.6,4.2,q,plaster('#d0a878'),.6,a,[(-1,2.2,.6,.7)]) for x,y,q,a in ((-9,22,3.0,8),(-14,27,3.4,4),(10,24,3.2,-8),(15,29,3.0,-4),(-6.5,31,2.6,2),(7,33,2.8,-2))]; frente(False,200,120); cam((0,-9,2.6),(0,10,4.4),34,20,16)
def f_jerico():
    z=desi(False,447,28,.4,'#ecd2a0',50,('#a8804e','#d4b078')); wl=ashlar('#b8906a',1.2,.6,.03,.5,var=.2); [box((x,24,2.2),(4.4,2,4.4+(i%2)*1.4),wl,.05) for i,x in enumerate(np.arange(-20,22,4.4))]; [palm3(x,y,q,z(x,y)-.1) for x,y,q in ((-6.5,12,4.6),(7.2,14,4.9),(-10,17,5))]; frente(False,200,120); cam((0,-9,5.6),(0,12,3.0),32,20,16)
def f_arpa():
    z=ext(True,453.0,30,.3,'#d8e0c0',.5,34,arb=((-6.2,9,1.7),(7,11,1.6))); R=P('david=V:sitharp .0 4.2 0 4 t=blanco a=azul h=osc z=.20',z); lira(R['david']); boulder((0,4.5,z(0,4.5)+.12),(.7,.55,.34),rock('#6a6a6a','#a8a498',2,.3),5,0,5,.3); rebano([(-2.2,5.5,50,1,0),(2.4,5.8,-60,1,1),(3.4,7,-40,1,0),(-3.4,7.4,70,1,1)],lambda X,Y:np.vectorize(lambda a,b:z(a,b))(X,Y)); fogata(-1.3,3.4,z(-1.3,3.4),.8,150); llave((-2,1,4),(0,4.2,1),170); cam((0,-5.5,2.4),(0,4.2,3.0),32,10,10)
def f_piedra():
    for n,c in (('blo0','#d0a070'),('blo1','#c08a5c'),('blo2','#dab488')):
        reset(); HAZE[0]=None; cielo(False,40,-140,.3,2.2,'#d0d0c0',a=260); st=rock(c,'#e8cfa4',1.6,.18); o=box((0,0,0),(6,1,1),ashlar(c,1.9,2.2,.05,.5,var=.16),.07); light('AREA',(-3,-5,5),(0,0,0),420,(1,.94,.84),2); cam((0,-9,0),(0,0,0),54,9,16); s=S(); s.render.film_transparent=True; s.render.image_settings.color_mode='RGBA'; s.render.resolution_x=960; s.render.resolution_y=180; s.cycles.samples=40; render(O+n+'.png'); print('OK',n,flush=True)
F_={'prado':f_prado,'mar':f_mar,'tormar':lambda:f_mar('#24505e',True),'babel':f_babel,'jerico':f_jerico,'arpa':f_arpa}
if __name__=='__main__':
    for a in sys.argv[1:]:
        try:
            if a=='piedra': f_piedra()
            elif a in F_: esc_(F_[a],a)
            else: f,w,h,cy,D,ch,fo=A2[a]; sprite(a,f,w,h,cy,D,ch,fo)
        except Exception:
            import traceback; traceback.print_exc()
