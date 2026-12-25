from sc40 import *
COL=dict(rojo='#a8482a',azul='#3f5a8a',verde='#4e6a4a',mora='#6a2f5a',ocre='#c08a3a',rosa='#8a4a5a',gris='#6f6a66',pardo='#6a4a2a',blanco='#f2ead6',crema='#d8c49a',cel='#4f7a9a',negro='#3a3230',cano='#dcd6ca',gcan='#a39c90',cast='#5a3a24',osc='#1f130c',real='#5c2a62',oro='#d2a138',viuda='#5a5058',rub='#a8743c',lino='#e6dcc4',tierra='#9a8a68',agua='#5a9a9a',vino='#6a2430',mostaza='#b8962a',arena='#b8a27c')
def _c(v): return v if v[0]=='#' else COL[v]
def P(spec,z=None):
    """'id=pose x y rz k clave=valor…' separados por ';'. Prefijos: J: Jesús, V: varón mayor, S: sacerdote."""
    R={}
    for q in spec.replace('\n',' ').split(';'):
        a=q.split()
        if not a: continue
        i=None; p=a[0]
        if '=' in p: i,p=p.split('=')
        pre=''; 
        if ':' in p: pre,p=p.split(':')
        x,y,rz=map(float,a[1:4]); k=int(a[4]); kw=dict(J=lambda:dict(JES),V=lambda:barba(),S=lambda:dict(LEV,hd=.95,haircol='#a39c90'))[pre]() if pre else {}; s=1.05 if pre in('J','V') and i else 1.0; dz=0
        for t in a[5:]:
            c,v=t.split('=')
            if c=='s': s=float(v)
            elif c=='z': dz=float(v)
            elif c=='hd': kw['hd']=float(v)
            else: kw[dict(t='tunic',a='aba',v='veil',b='belt',h='haircol',c='tone')[c]]=_c(v)
        if i and not pre: kw.setdefault('hd',.9)
        if p=='guerrero':
            guerrero(x,y,(z(x,y) if z else 0)+dz,rz,s,k,'#8a8f98',tun='#8a2a22',lanza=False,escudo=False,grebas=True); e=[q for n,q in INST if n=='guerrero'][-1]
            if i: R[i]=e; mark(i,(x,y-.05,1.75+dz+(z(x,y) if z else 0)))
            continue
        e=who(p,x,y,rz,(z(x,y) if z else 0)+(.02 if 'sit' in p and dz==0 else 0)+dz,k,s,**kw)
        if pre=='S': turbante(e)
        if i: R[i]=e; mark(i,(x,y-.05,(1.05 if p in('kneelpray','womkneel','sitblind','childsit','bow','bowup') else 1.35 if 'sit' in p else 1.75)*s+dz+(z(x,y) if z else 0)))
    return R
PZ=dict(mira=('manC','womA','manB','jopen','womA','publican','manC','womA'),ora=('jpray','womA','raise','manC','jbless','womA','jpray'),fiesta=('raise','womA','jbless','raise','womA','manC'),triste=('publican','womA','jpray','manC','womA'),oye=('manC','womA','manB','jpray','womA','manC'))
FR=dict(mira=('sitblind','childA','womkneel','childB'),ora=('kneelpray','womkneel','childA'),fiesta=('childA','womkneel','childB'),triste=('womkneel','kneelpray','sitblind'),oye=('sitblind','womkneel','childsit','sitblind'))
def coro(sd,z=None,izq=5,der=5,x0=1.55,dx=.78,m='mira',fr=1,y0=.6,dy=.5,t=None):
    """gente a los lados, vuelta hacia el centro"""
    r=np.random.RandomState(sd)
    for sg,n in ((-1,izq),(1,der)):
        a=r.randint(0,8); f=r.randint(0,2)
        for i in range(n):
            x=sg*(x0+dx*i+r.uniform(-.08,.08)); y=y0+dy*((i+f)%2)+r.uniform(-.06,.08); p=PZ[m][(a+i)%len(PZ[m])]; k=int(r.randint(0,12)); kw=dict(tunic=_c(t)) if t else {}
            if p=='womA' and r.rand()<.55: kw.update(tunic=('#a8482a','#3f6a8a','#8a4a5a','#4f7a6a','#b8805a','#6a5a7a')[r.randint(0,6)],veil=('#efe6d0','#efe2c4','#d8c8a4')[r.randint(0,3)])
            who(p,x,y,-sg*(42+4*i),z(x,y) if z else 0,k,**kw)
            if fr and i%2==(f if n<4 else 1) and i<n-1: x+=sg*.38; y=r.uniform(-.1,.12); q=FR[m][(a+i)%len(FR[m])]; who(q,x,y,-sg*(44+4*i),(z(x,y) if z else 0)+(.02 if 'sit' in q else 0),int(r.randint(0,9)))
def fondo_gente(n,x0,x1,y0,z=None,m='mira',f=3): multitud(n,x0,x1,y0,PZ[m],z,f=f)
def _casas(cas,z):
    M=dict(p=plaster('#dcc8a4'),l=ashlar('#b89a6c',.85,.42,.02,.5,var=.18),o=plaster('#c9a878'),b=plaster('#ece0c8'))
    for i,(x,y,h_,m) in enumerate(cas): s=-1 if x>0 else 1; house(x,y,5.2 if abs(x)>4.5 else 4.6,4.4,h_,M[m],s*1.2,s*6,[(-s*.95,h_*.68,.6,.7)])
def ext(night,sd=3.3,el=28,cl=.5,dia='#d2ceb4',g=.45,H=44,am=.3,hi=1900,cas=(),arb=(),reb=(),flo=0,arido=False):
    reset(); kw=dict(suelo=('#94784e','#c2a470','#74803a',g,.8)); 
    if arido: kw.update(mc=('#8a6a4a','#bc9468','#7a5f44')); g=.12
    w,h,z=rural(night,sd,el,-126,cl,dia,g,H,am,hi,**kw); _casas(cas,z)
    for i,(x,y,s) in enumerate(arb): olivo(x,y,z(x,y),s,i+2,.8 if y<6 else .5)
    if reb: rebano([(x,y,(-1)**i*60+i*7,1,i%3==0) for i,(x,y) in enumerate(reb)],h)
    if flo: flores(h,flo)
    return z
def _atras(sd):
    r=np.random.RandomState(int(sd*10)); m=list('oplbo'); r.shuffle(m); q=r.uniform(-1.4,1.4); return [(-3.4+q*.6,12+r.uniform(0,3),r.uniform(2.9,4.3),m[0]),(3.0+q,12.5+r.uniform(0,4),r.uniform(2.9,4.3),m[1]),(9.5,12+r.uniform(0,2),r.uniform(3,4.2),m[2]),(-9.5,12+r.uniform(0,2),r.uniform(3,4.2),m[3])]+([(q*.5,20,5.2,m[4])] if r.rand()<.6 else [])
def cal(night,sd=5.1,izq='p',der='l',dia='#d0c8b2',atras=True,dh=0,osc=False):
    reset()
    if osc and night: HAZE[0]=None; skynight(moon=(28,24),mst=.55,low='#2a4877',high='#070e22',stars=1.6); fl=ashlar('#b89c70',.85,.62,.02,.45,axis='xy',var=.14); grid(-20,20,-9,60,360,360,lambda X,Y:(fbm(X*1.1,Y*1.1,5,5)-.5)*.05,fl); montes(('#8a7a50','#b0a068','#6f7f44'),.4,34,y0=60,z0=-5)
    else: calle_(night,sd,dia)
    _casas([(-6.5,5.2,3.3+dh,izq)]*bool(izq)+[(6.6,5.3,3.4-dh,der)]*bool(der)+(_atras(sd) if atras else []),lambda x,y:0)
TW=[None]
def inte(night,col='#cdb48c',fri='#7a3a2a',ven=((-4.7,-3.1),(3.1,4.7)),H=4.1,tap=('#3f4f5a','#b8985a'),lam=(-1.2,1.2),rep=None,cols=None,el=36,jar_=True):
    reset(); HAZE[0]=None
    if night: skynight(moon=(28,14),mst=.5,low='#2a4877',high='#070e22',stars=1.4)
    else: skyday(elev=el,rot=-60,st=.14,cloud=.35,sun=9,scol=(1,.88,.64),ang=.009)
    cuarto(night,col,'#957a5a',[(a,b,1.3,3.0) for a,b in ven],H=H); tw=TW[0]=ashlar('#6a4426',2.4,.2,.01,.5,axis='xy')
    if fri: box((0,4.12,.5),(13,.04,1.0),plaster(fri),.005); box((0,4.11,1.03),(13,.05,.06),plaster('#e0c890'),.005)
    if tap: box((0,1.2,.012),(4.8,2.8,.02),fabric(tap[0]),.004); box((0,1.2,.02),(4.3,2.3,.02),fabric(tap[1]),.004)
    for x in lam: lampobj((x,4.05,2.35),2.2,True,64); box((x,4.08,2.30),(.5,.3,.07),tw,.01)
    if rep is not None:
        for zz in (1.95,2.55): box((rep,3.98,zz),(2.6,.36,.06),tw,.01); [jar(rep-1.0+.42*i,3.95,zz+.03,.42,('#a5633a','#b8784a','#8a6a4a')[i%3]) for i in range(6)]
    if cols: [column(x,3.6,H-.2,.19,plaster('#e2d6bc'),0,'ion',plaster('#e2d6bc')) for x in cols]
    if jar_: jar(5.6,2.4,0,1.05); jar(-5.6,2.4,0,1.0,'#8a6a4a')
def cint(night,x=0,D=7.4,y=1.38,e=560,dia=None):
    light('AREA',(0,-6.4,3.4),(0,.6,.9),e*.55 if night else e,(1,.80,.55) if night else (1,.91,.76),3); (light('AREA',dia,(x,.8,.8),320,(1,.93,.76),1.5) if dia and not night else None); cam((x,-D,1.68),(x,0,y),41,D+.7,6.3)
def pal(night,cor='#5c2a62',mur='#e0d2b2',tro=True,Y=3.2,x=0):
    mb,ce,gd,fl=salon(night,-66,5.0,cor,mur)
    if tro: [box((x,Y-.1,.14+.28*i),(3.6-.8*i,2.2-.5*i,.28),mb,.02) for i in range(2)]; box((x,Y,1.0),(1.2,.9,.16),gd,.03); box((x,Y+.42,1.75),(1.25,.12,1.7),ce,.04); [box((x+s*.58,Y,1.25),(.12,.8,.10),gd,.02) for s in(-1,1)]; box((x,Y,1.11),(1.0,.76,.08),fabric('#8a2f3a'),.03)
    return mb,ce,gd
def cpal(night,x=0,D=7.5,y=1.6,e=310): luces_salon(night,e); cam((x,-D,1.85),(x,0,y),41,D+1.3,6.3)
def desi(night,sd=3,el=24,cl=.35,dia='#d8c8a4',H=46,col=('#8a6a4a','#b8956c')):
    reset(); cielo(night,el,-126,cl,sd+.3,dia,a=240); h=desierto(night,sd,col); montes(('#8a6a4a','#bc9468','#7a5f44'),.05,H,y0=62,z0=-4); return seat(h)
def cost(night,sd=1.5,el=22,barcas=(),mont=True):
    reset(); HAZE[0]=HZ(night,'#b8c8d0',a=420,s=.6); coast(night,-126,el,sd); h=sand(); sea(-.42,2.8,night)
    if mont: grid(-700,700,420,900,320,120,lambda X,Y:-14+fbm(X*.007+sd,Y*.007,5,8,True)**2*80*np.clip((Y-420)/160,0,1),earth('#7a7a5e','#a8a07c','#6a7a4e',.4,.03))
    rocks(60,(-9,9,-4,2.4),h,rock(),(.03,.22),5); [barca(x,y,rz,.55,night,-.35,vela=bool(v)) for x,y,rz,v in barcas]; return seat(h)
def ant(night,*xs,y=2.4,z=None,e=140):
    if night: [torchpole(x,y,z(x,y) if z else 0,2.1,e) for x in xs]
def mesa(x,y,w=1.6,d=.7,h=.62,man='#efe6d0'):
    tw=ashlar('#6a4426',2.4,.2,.01,.5,axis='xy'); box((x,y,h),(w,d,.07),tw,.015); [box((x+a*(w/2-.09),y+b*(d/2-.09),h/2),(.08,.08,h),tw,.01) for a in(-1,1) for b in(-1,1)]; (box((x,y,h+.042),(w-.14,d-.12,.012),fabric(man),.004) if man else None); return h+.05
def banca(x,y,w=.8,rz=0): box((x,y,.22),(w,.5,.44),ashlar('#6a4426',2,.2,.01,.5),.03,rz=rz)
def cesta(x,y,z=0,cs=('#c8372e','#d8622a','#e0a03a'),s=1,n=30,r=.05):
    lathe([(.001,0),(.22*s,0),(.31*s,.20*s),(.29*s,.20*s),(.001,.03)],(x,y,z),ashlar('#8a6a38',.10,.035,.006,.35,var=.3),34)
    if cs=='pan': [boulder((x+dx*s,y+dy*s,z+.21*s),(.13,.10,.055),plaster('#c89a58'),i,i*.8,4,.3) for i,(dx,dy) in enumerate(((-.1,0),(.1,.05),(0,-.11),(.02,.1)))]
    elif cs: fruta((x,y,z+.19*s),n,cs,r*s,int(abs(x)*7)%9,(.13*s,.13*s,.05))
def panes(x,y,z,n=3,dx=.26): [boulder((x+dx*(i-(n-1)/2),y+.04*(i%2),z+.05),(.14,.11,.055),plaster('#c89a58'),i,0,4,.35) for i in range(n)]
def rolloab(x,y,z,w=.8,rz=0,inc=0):
    pp=plaster('#ead8ac'); M=Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(inc,4,'X'); o=grid(-w/2,w/2,-.17,.17,40,8,lambda X,Y:.004+.05*np.clip((np.abs(X)-w*.4)/(w*.1),0,1)**2,pp); o.data.transform(M); [lathe([(.001,-.20),(.032,-.20),(.032,.20),(.001,.20)],(0,0,0),pp,18).data.transform(M@Matrix.Translation((a*w*.51,0,.035))@Matrix.Rotation(1.5708,4,'X')) for a in(-1,1)]; ik=simple('#2a1a10',.9); r=np.random.RandomState(3); [box((-w*.26+w*.26*(i%3),.11-.030*(i//3),.007),(w*.17+.04*r.rand(),.008,.001),ik,0).data.transform(M) for i in range(21)]
def rollom(e,w=.5):
    """rollo abierto en las dos manos"""
    a,b=mano(e,'L',(0,-.05,.04)),mano(e,'R',(0,-.05,.04)); m=(a+b)/2; pegado(e,lambda:rolloab(m.x,m.y-.05,m.z+.02,w,0,.6)); return m
def cama(x,y,spec=None,z=0,col='#7a8ab0',rz=86,k=2,**kw):
    tw=ashlar('#6a4426',2.4,.2,.01,.5,axis='xy'); wl=fabric('#efe6d2'); box((x,y,z+.24),(2.4,.92,.14),tw,.03); [box((x+a*1.08,y+b*.38,z+.12),(.12,.12,.24),tw,.01) for a in(-1,1) for b in(-1,1)]; box((x,y,z+.38),(2.3,.86,.16),wl,.05); boulder((x-1.0,y,z+.52),(.22,.34,.12),wl,4,0,5,.25); e=acostado('jfold',x,y,z+.47,rz,k,1.0,.15,**(kw or barba())); o=grid(-.72,.72,-.46,.46,60,30,lambda X,Y:.60+.05*np.sin(X*7+Y*3)-.9*np.clip(np.abs(Y)-.30,0,1)**1.3,fabric(col,'#d8dce8',9)); o.data.transform(Matrix.Translation((x+.5,y,z+.06))); return e
def saco(x,y,z=0,s=1,c='#b89a68'): boulder((x,y,z+.24*s),(.24*s,.20*s,.27*s),fabric(c),int(abs(x)*5)%7,0,5,.35)
def lam(x,y,z=0,e=60,s=2.0): lampobj((x,y,z),s,True,e)
def lamano(e,sd='R',en=70):
    """lámpara en la mano"""
    q=mano(e,sd,(0,-.06,.04)); p=Vector(q); lampobj(tuple(p),1.7,True,en*.62); mark('lampara',tuple(p)); return p
def llave(p,t,e=150,s=.9,c=(1,.93,.76)): light('AREA',p,t,e,c,s)
def cadenas(x,y,z=0,n=8,dx=.085): ir=simple('#6a6a6e',.4,.9); [aro((x+dx*i,y+.05*math.sin(i*1.3),z+.03),.050,.011,ir,'z' if i%2 else 'y') for i in range(n)]
def espada(e,sd='R',ang=0):
    q=mano(e,sd,(0,-.03,.02)); st=simple('#c8ccd2',.22,.97); gd=simple('#8a5a2a',.4,.8); pegado(e,lambda:(tubo3([q-Vector((0,0,.09)),q+Vector((0,0,.05))],lambda t:.016,gd,8),box((q.x,q.y,q.z+.06),(.16,.03,.025),gd,.005),box((q.x,q.y,q.z+.40),(.040,.009,.66),st,.003)))
def monedas(x,y,z,n=20,c='#e0b040',s=.10):
    m=simple(c,.25,.97); r=np.random.RandomState(3); [lathe([(.001,0),(.032,0),(.032,.008),(.001,.008)],(0,0,0),m,16).data.transform(Matrix.Translation((x+r.normal(0,s),y+r.normal(0,s*.8),z+r.uniform(0,.03)))@Matrix.Rotation(r.uniform(-.3,.3),4,'X')) for i in range(n)]
def rayo_luz(x,y,e=300,c=(1,.90,.66),h=5.6): light('AREA',(x-.4,y+.6,h),(x,y,1.2),e,c,.7)
_go=go
def go(out,spp=72):
    bpy.context.view_layer.update(); L=[]
    for n,q in INST:
        try: L.append(tuple(q.matrix_world@(Vector(bpy.data.collections[q['c']]['head'])+Vector((0,0,.10)))))
        except Exception: pass
    MK['cab']=L; _go(out,spp)
def cargar(e,s=1,c='#b08a58'):
    """saco amarrado a la espalda"""
    bpy.context.view_layer.update(); h_=Vector(bpy.data.collections[e['c']]['head']); n0=set(bpy.context.scene.objects); rp=simple('#8a6a40',.9); boulder((h_.x,h_.y+.34*s,h_.z-.16),(.30*s,.24*s,.30*s),fabric(c),3,0,5,.35); [tubo3([(h_.x+a*.13,h_.y+.22,h_.z-.02),(h_.x+a*.13,h_.y-.05,h_.z-.13),(h_.x+a*.12,h_.y-.10,h_.z-.36)],lambda t:.013,rp,6) for a in(-1,1)]; [o.data.transform(e.matrix_world) for o in set(bpy.context.scene.objects)-n0]
def camara(x=0,D=7.4,y=1.38,ox=0,h=1.68,f=41,ty=0): cam((x+ox,-D,h),(x,ty,y),f,D+.7+ty,6.3)
def luz_int(night,e=520,p=(0,-6.4,3.4)): light('AREA',p,(0,.6,.9),e*.55 if night else e,(1,.80,.55) if night else (1,.91,.76),3)
def cielo_noche(night,luna=(28,24),el=9,rot=-60,seed=4.8,oro=True):
    """amanecer de día, estrellas de noche"""
    if night: return skynight(moon=luna,mst=.7,low='#2a4877',high='#060b1f',stars=2.2,milky=.8)
    return skyday(elev=el,rot=rot,cloud=.5,cs=.9,sun=3.2,scol=(1,.76,.48),grad=[(0,'#ffcf8a'),(.12,'#f0a278'),(.34,'#a08ca8'),(1,'#36528c')],ccol='#ffdcb4',cdark='#8a6474',seed=seed,cloudst=.95)[0]
def rio(night,sd=7,cx=.4,am=1.0,an=1.5,el=28,dia='#cfd0b8',g=.7,H=48,arb=(),deriva=.10,cl=.5):
    """campo con un río que serpentea; devuelve z y el centro sr(y)"""
    reset(); cielo(night,el,-126,cl,sd+.3,dia,a=230); sr=lambda Y:cx+am*np.sin(Y*.35+.4)+deriva*np.maximum(Y-4,0); aw=lambda Y:an-.02*np.clip(Y,0,30); f=lambda X,Y:(fbm(X*.22+sd,Y*.22,3,6)-.5)*.6-1.0*np.exp(-(((X-sr(Y))/aw(Y))**4))+.96*np.clip((Y-9)/8,0,1)*np.clip(np.abs(X-sr(Y))/6,0,1)+.12; grid(-60,60,-9,110,640,600,f,earth('#7f7446','#a89a5c','#5f7f34',g,.8)); z=seat(f); wt=water('#3a8a92' if not night else '#1f3f62',.03,3.4,.34,.05,(1,1.5,1)); ys=np.linspace(-7,40,200); V=[]
    for y in ys: c=sr(y); V+=[(c-an*1.8,y,-.36),(c+an*1.8,y,-.36)]
    mesh('arroyo',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(199)],wt); montes(('#6f7f4a','#98a064','#55703a'),.6,H,y0=55,z0=-4); r=np.random.RandomState(sd); rk=rock('#6d6456','#a0988a',1.4,.5); [boulder((sr(y)+s*(aw(y)+r.uniform(-.1,.35)),y,z(sr(y)+s*(an+.2),y)+.04),(r.uniform(.12,.34),r.uniform(.12,.3),r.uniform(.08,.2)),rk,i,r.rand()*3,5,.35) for i,(y,s) in enumerate([(q*.8-.6,(-1)**q) for q in range(18)])]
    [tree((x,y,z(x,y)-.1),H_,H_*.75,i+4,leaf='#4f6f34',leaf2='#84a050',leaves=22000 if y<6 else 9000,ls=.08 if y<6 else .13,tw=.3) for i,(x,y,H_) in enumerate(arb)]; flores(lambda X,Y:np.where(np.abs(X-sr(Y))<aw(Y)+.35,-2,f(X,Y)),600); [juncos([(sr(y)+s*(an+.35),y,z(sr(y)+s*(an+.35),y),.2)],22,.8,i+2,'#6f8a40') for i,(y,s) in enumerate(((.1,-1),(2.6,1),(4.4,-1)))]; mark('agua',(sr(1.0),1.0,-.34)); return z,sr
def cruz(x,y,z=0,h=3.4,col=('#4a3222','#7a5638')):
    wd=ashlar(col[1],.26,3,.01,.45,axis='xz',var=.12); box((x,y,z+h/2),(.24,.20,h),wd,.02); box((x,y-.02,z+h*.74),(h*.56,.20,.22),wd,.02); mark('cruz',(x,y,z+h*.74))
def muro_puerta(x,y,m,w=1.3,h=2.5,W=5.0,H=3.8):
    """muro con vano abierto"""
    box((x-(W+w)/4,y,H/2),((W-w)/2,.5,H),m,.03); box((x+(W+w)/4,y,H/2),((W-w)/2,.5,H),m,.03); box((x,y,(H+h)/2),(w+.04,.5,H-h),m,.03)
def nino_corre(x,y,rz,z=None,**kw): return who('run',x,y,rz,z(x,y) if z else 0,2,.66,hd=.02,**dict(dict(tunic='#f0e6cf',haircol='#2a1810'),**kw))
