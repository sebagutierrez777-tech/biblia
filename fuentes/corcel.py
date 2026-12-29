# corcel.py: caballo de guerra egipcio con musculatura, pelaje, arneses, crin y cola, en 48 posturas (piafa: levanta las patas en diagonal y mueve la cabeza)
import sys;sys.path.insert(0,'/home/claude/b3')
import os
from bes import *
K=48; CF='/home/claude/b3/pas/corcel_%s%02d.npz'; KG=12
def nod(t):
    if MODO[0]=='galope': return math.radians(13+6*math.sin(2*math.pi*t/KG))
    if MODO[0]=='asno': return math.radians(9+2*math.sin(2*math.pi*t/K))
    return math.radians(3.5*math.sin(4*math.pi*t/K+.6)+7*math.sin(2*math.pi*t/K))
MODO=['piafa']
def Rn(t,y0=-.50,z0=1.24):
    a=nod(t); return Matrix.Translation((0,y0,z0))@Matrix.Rotation(a,4,'X')@Matrix.Translation((0,-y0,-z0))
def bob(t):
    if MODO[0]=='galope': return .055*math.sin(2*math.pi*t/KG+.9)+.03
    return .022*abs(math.sin(2*math.pi*2*t/K))
def ik(a,b,l1,l2,adel):
    """rodilla o corvejón entre a y b (plano y-z); adel=True dobla hacia adelante (-y)"""
    d=b-a; L=np.linalg.norm(d); m=(l1+l2)*.995
    if L>m: b=a+d*(m/L); d=b-a; L=m
    h=math.sqrt(max(0,l1*l1-((L*L+l1*l1-l2*l2)/(2*L))**2)); u=d/L; q=np.array((0,u[2],-u[1])); q=q if (q[1]<0)==adel else -q
    return a+u*((L*L+l1*l1-l2*l2)/(2*L))+q*h,b
def paso_g(u,y0,ad,at,alto):
    """recorrido del menudillo en un tranco: apoyo de adelante hacia atrás y vuelo recogido"""
    if u<.30: w=u/.30; return np.array((0,y0-ad+(ad+at)*w,.125))
    w=(u-.30)/.70; e=w*w*(3-2*w); return np.array((0,y0+at-(ad+at)*e,.125+alto*math.sin(math.pi*w**.85)))
def conos(t):
    ga=MODO[0]=='galope'; asn=MODO[0]=='asno'; N=Rn(t); B=bob(t); L=[]
    def c(a,b,r1,r2,z=0,k=.05): L.append((np.array(a,float),np.array(b,float)+np.array((0,0,1e-5)),r1,r2,z,k))
    up=lambda p:(p[0],p[1],p[2]+B)
    def cu(a,b,r1,r2,z=0,k=.05): c(up(a),up(b),r1,r2,z,k)
    def ch(a,b,r1,r2,z=0,k=.03): c(up(N@Vector(a)),up(N@Vector(b)),r1,r2,z,k)
    cu((0,-.38,1.11),(0,.28,1.10),.262,.258); cu((0,.28,1.12),(0,.55,1.18),.252,.235)
    cu((0,-.34,1.34),(0,-.06,1.31),.075,.06)
    for s in(-1,1):
        cu((s*.09,.48,1.21),(s*.10,.74,1.13),.185,.150); cu((s*.085,-.50,1.09),(s*.07,-.63,1.02),.150,.115); cu((s*.13,-.26,1.32),(s*.165,-.50,1.03),.085,.100)
        # pata delantera
        f=math.sin(4*math.pi*t/K)*s; l=max(0,f)**.8; a=math.radians(4+58*l); S_=np.array((s*.150,-.47,1.00+B)); kn=S_+np.array((-s*.012,-math.sin(a)*.44,-math.cos(a)*.44)); b=math.radians(-2-78*l)+a*.35; fe=kn+np.array((0,-math.sin(b)*.37,-math.cos(b)*.37)) if l>0 else np.array((s*.138,-.50,.135)); 
        if l==0: kn=np.array((s*.140,-.495,.545+B*.5))
        if ga: kn,fe=ik(S_,paso_g((t/KG+(.42 if s>0 else .56))%1,-.47,.62,.46,.46)+np.array((s*.140,0,0)),.47,.41,True); l=1. if fe[2]>.2 else 0.
        c(S_,kn,.108,.056,0,.045); c(kn+(0,-.008,.02),kn+(0,-.008,-.03),.058,.052,1,.02); c(kn,fe,.044,.036,1,.02); d=(fe-kn)/np.linalg.norm(fe-kn); c(fe,fe,.046,.046,1,.02); hv=d*.075+np.array((0,-.035,0))*(1-l)+np.array((0,.02,0))*l; c(fe,fe+hv,.036,.044,1,.015); c(fe+hv*1.0,fe+hv*1.0+d*.035+np.array((0,-.012,0)),.050,.060,2,.008)
        # pata trasera
        f=-math.sin(4*math.pi*t/K)*s; l=max(0,f)**.8; h0=np.array((s*.135,.60,1.08+B)); st=np.array((s*.155,.40-.07*l,.80+.07*l+B)); hk=np.array((s*.130,.70-.12*l,.50+.17*l)); fe=np.array((s*.130,.655-.10*l,.135+.20*l)); d=(fe-hk)/np.linalg.norm(fe-hk)
        if ga:
            fo=paso_g((t/KG+(0. if s>0 else .12))%1,.60,.66,.52,.36); st=np.array((s*.155,.42+(fo[1]-.60)*.22,.80+B+max(0,fo[2]-.125)*.28)); hk,fe=ik(st,fo+np.array((s*.130,0,0)),.42,.39,False); d=(fe-hk)/np.linalg.norm(fe-hk); l=1. if fe[2]>.2 else 0.
        c(h0,st,.165,.118,0,.05); c(st,hk,.105,.052,0,.035); c(hk+(0,.03,.03),hk,.036,.050,1,.02); c(hk,fe,.044,.038,1,.02); c(fe,fe,.047,.047,1,.02); hv=d*.07+np.array((0,-.04,0))*(1-l)+np.array((0,.03,0))*l; c(fe,fe+hv,.037,.045,1,.015); c(fe+hv,fe+hv+d*.035+np.array((0,-.01,0)),.050,.059,2,.008)
        ch((s*.035,-1.07,1.67),(s*.028,-1.20,1.54),.078,.052); ch((s*.034,-1.462,1.385),(s*.036,-1.478,1.375),.026,.022,3,.015); ch((s*.055,-1.085,1.755),(s*.052,-1.13,1.715),.036,.030); (ch((s*.055,-.975,1.85),(s*.125,-.93,2.13),.040,.012,0,.012) if asn else ch((s*.052,-.985,1.85),(s*.060,-1.005 if not ga else -.93,1.985),.032,.008,0,.012)); ch((s*.05,-1.0,1.74),(s*.075,-.72,1.36),.045,.075)
    cu((0,-.42,1.20),(0,-.62,1.32),.205,.180); ch((0,-.60,1.31),(0,-.82,1.55),.178,.130,0,.05); ch((0,-.82,1.55),(0,-1.0,1.77),.130,.096); ch((0,-.50,1.43),(0,-.94,1.86),.050,.045)
    ch((0,-1.0,1.78),(0,-1.15,1.68),.100,.088); ch((0,-1.13,1.69),(0,-1.41,1.415),.082,.055); ch((0,-1.40,1.425),(0,-1.465,1.36),.060,.052,3,.02)
    return L
def malla(t,h=.0165):
    t%=KG if MODO[0]=='galope' else K; f=CF%('' if MODO[0]=='piafa' else MODO[0][0],t)
    if os.path.exists(f): z=np.load(f); return z['V'],z['F'],z['C'],z['G']
    L=conos(t)
    def d_(G):
        d=None
        for a,b,r1,r2,z,k in L: q=ac.cone(G,a,b,r1,r2); d=q if d is None else ac.smin(d,q,k)
        return d
    V,F=ac.mc(d_,(-.50,-1.85 if MODO[0]=='galope' else -1.70,-.03),(.50,1.30 if MODO[0]=='galope' else 1.02,2.26 if MODO[0]=='asno' else 2.16),h); V=np.asarray(V,float)
    D=np.stack([ac.cone(V,a,b,r1,r2) for a,b,r1,r2,z,k in L],1); Z=np.array([q[4] for q in L]); W=np.exp(-np.maximum(D,-.02)/.018); W/=W.sum(1,keepdims=True); zo=np.stack([(W*(Z==i)).sum(1) for i in range(4)],1)
    B=bob(t); Q=V-np.array((0,0,B)); Ni=np.array(Rn(t).inverted()); H=Q@Ni[:3,:3].T+Ni[:3,3]; hd=np.clip((-Q[:,1]-.50)/.18,0,1)*(Q[:,2]>1.0); H=Q*(1-hd[:,None])+H*hd[:,None]   # coordenadas en reposo
    x,y,z=H.T; C=np.zeros((len(V),3)); G=np.zeros((len(V),3))   # C.r oscuro (cabos, hocico) · C.g casco · C.b manta | G.r cuero G.g oro G.b franja
    C[:,0]=np.clip(zo[:,1]*.85+zo[:,3]*.9+np.clip((.62-z)/.35,0,1)*.4*(z<.62),0,1); C[:,1]=zo[:,2]>.5
    body=(z>.80); m=body&(y>-.20)&(y<.34)&(z>1.03+.10*np.abs(np.sin((y+.2)*17.5))*.35); C[:,2]=m; G[:,2]=m&((np.abs(y+.185)<.016)|(np.abs(y-.325)<.016)|(z<1.085+.035*np.abs(np.sin((y+.2)*17.5))))
    ax=np.array((0,-.50,.543)); ax/=np.linalg.norm(ax); u=(H-np.array((0,-1.0,1.78)))@np.array((0,-.70,-.714)); hh=(y<-.98)&(z>1.2)
    br=hh&(np.abs(u-.30)<.020); ch_=br&False
    n1=(y<-.42)&(z>.9)&(np.abs((y+.60)*.80+(z-1.33)*(-.60)+.02)<.036); gi=(np.abs(y+.27)<.030)&(z>.78)&(z<1.5); pe=(z>.98)&(z<1.045)&(y<-.27)
    G[:,0]=br|ch_|gi|pe|n1; G[:,1]=n1&(np.abs((y+.60)*.80+(z-1.33)*(-.60)+.02)<.026)|(pe&(np.abs(z-1.012)<.012))|(br&(np.abs(u-.30)<.006))
    V=V.astype(np.float32); np.savez(f,V=V,F=np.asarray(F,np.int32),C=C.astype(np.float32),G=G.astype(np.float32)); return V,np.asarray(F),C,G
def pelaje(col,osc,manta='#8f1f26',claro=False):
    m,t,n,l=nt('pelo'); p=P(n); tc=n.new('ShaderNodeTexCoord').outputs['Object']
    def at(nm): a=n.new('ShaderNodeAttribute'); a.attribute_name=nm; s=n.new('ShaderNodeSeparateColor'); l.new(a.outputs['Color'],s.inputs[0]); return s.outputs
    C,G=at('C'),at('G')
    def mix(f,a,b,mo='MIX'):
        x=n.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type=mo
        if hasattr(f,'node'): l.new(f,x.inputs[0])
        else: x.inputs[0].default_value=f
        for i,q in((6,a),(7,b)):
            if hasattr(q,'node'): l.new(q,x.inputs[i])
            else: x.inputs[i].default_value=lin(q)
        return x.outputs[2]
    r1=ramp(n,l,noise(n,l,3.2,8,.62,tc,.3).outputs[0],[(.25,.66),(.55,1.0),(.8,1.28)]); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(60,14,60); l.new(tc,mp.inputs[0]); pel=noise(n,l,3.0,5,.7,mp.outputs[0]); r2=ramp(n,l,pel.outputs[0],[(.3,.80),(.7,1.16)])
    c=mix(1.,mix(1.,col,r1.outputs[0],'MULTIPLY'),r2.outputs[0],'MULTIPLY')
    if claro:   # tordo rodado
        v=n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=11; l.new(tc,v.inputs['Vector']); r3=ramp(n,l,v.outputs[0],[(.2,1.06),(.75,.80)]); c=mix(.55,c,mix(1.,c,r3.outputs[0],'MULTIPLY'))
    c=mix(C[0],c,osc); c=mix(C[1],c,'#2a211b'); wv=noise(n,l,90,3,.6,tc); c=mix(C[2],c,mix(1.,manta,ramp(n,l,wv.outputs[0],[(.3,.72),(.7,1.2)]).outputs[0],'MULTIPLY')); c=mix(G[2],c,'#e0a832'); c=mix(G[0],c,'#3a1f12'); c=mix(G[1],c,'#e6ab30'); l.new(c,p.inputs['Base Color'])
    def ma(op,a,b,d=None):
        x=n.new('ShaderNodeMath'); x.operation=op
        for i,q in enumerate((a,b,d)):
            if q is None: continue
            if hasattr(q,'node'): l.new(q,x.inputs[i])
            else: x.inputs[i].default_value=q
        return x.outputs[0]
    l.new(ma('MULTIPLY',ma('MAXIMUM',G[1],ma('MULTIPLY',G[2],.7)),1.),p.inputs['Metallic']); l.new(ma('ADD',ma('MULTIPLY',pel.outputs[0],.22),ma('MULTIPLY_ADD',C[2],.30,.42)),p.inputs['Roughness']); p.inputs['Sheen Weight'].default_value=.22; p.inputs['Sheen Roughness'].default_value=.4; p.inputs['Coat Weight'].default_value=.0; p.inputs['Coat Roughness'].default_value=.35
    b0=bump(n,l,noise(n,l,7,4,.55,tc,.6).outputs[0],.55,.035); b1=bump(n,l,pel.outputs[0],.35,.004,b0); b2=bump(n,l,ma('ADD',ma('ADD',C[2],G[0]),G[1]),.8,.010,b1); l.new(b2.outputs[0],p.inputs['Normal']); return m
def hebras(n,semilla,larg,cola=False,viento=False):
    r=np.random.RandomState(semilla); q=9; S_=np.zeros((n,q,3))
    if not cola:
        t=r.rand(n); B=np.stack([r.normal(0,.013,n),-.52-.46*t,1.475+.44*t],1); sd=np.where(r.rand(n)<.86,1,-1); w=larg*r.uniform(.7,1.15,n)
        for i in range(q): u=i/(q-1); S_[:,i]=B+np.stack([sd*(.035+.10*u**.6+.02*np.sin(u*5+t*20)),.10*u*w/.3+.012*np.sin(u*6+t*31),(.05*u-1.0*u*u*.9)*w],1)
        k=max(6,n//7); j=r.rand(k); S_[:k,0]=np.stack([r.normal(0,.02,k),np.full(k,-1.02),np.full(k,1.86)],1)   # flequillo
        for i in range(1,q): u=i/(q-1); S_[:k,i]=S_[:k,0]+np.stack([r.normal(0,.012,k)*u*2,-.15*u-.02*j,np.full(k,.02*u-.17*u*u)],1)
    else:
        a=r.rand(n)*6.283; ra=.035*np.sqrt(r.rand(n)); B=np.stack([ra*np.cos(a),np.full(n,.86),1.24+ra*np.sin(a)],1); w=r.uniform(.72,1.1,n)
        for i in range(q): u=i/(q-1); S_[:,i]=B+np.stack([(np.cos(a)*(.03+.09*u)+.05*np.sin(u*4))*1.0,.05+.34*np.sin(u*2.0)+np.sin(a)*.05*u-.05*u,(.10*u-1.02*u**1.45)*w],1)
    if viento:   # al galope el aire las echa hacia atrás
        k_=r.rand(n); sd_=np.where(r.rand(n)<.5,1,-1)
        for i in range(q):
            u=i/(q-1); b=S_[:,0]
            if cola: S_[:,i]=b+np.stack([r.normal(0,.05,n)*u+.05*np.sin(u*5+k_*6),(.80+.35*k_)*u,(.10*u-(.30+.25*k_)*u*u)+.05*np.sin(u*7+k_*6)],1)
            else: S_[:,i]=b+np.stack([sd_*(.02+.055*u)+r.normal(0,.012,n)*u,(.17+.16*k_)*u,.05*u-.16*u*u+.018*np.sin(u*6+k_*3)],1)
    return S_
def pelos(nm,S_,mt,rad):
    n,q,_=S_.shape; cu=bpy.data.hair_curves.new(nm); cu.add_curves([q]*n); cu.attributes['position'].data.foreach_set('vector',S_.reshape(-1).astype(np.float32)); ra=cu.attributes.get('radius') or cu.attributes.new('radius','FLOAT','POINT'); ra.data.foreach_set('value',np.tile(rad*np.linspace(1,.15,q),n).astype(np.float32)); cu.materials.append(mt); return cu
MS={}
def mesh_t(t,arreo='guerra'):
    k=(MODO[0],t%(KG if MODO[0]=='galope' else K),arreo)
    if k not in MS:
        V,F,C,G=malla(t); G=G.copy(); C=C.copy()
        if arreo!='guerra': b=(V[:,1]<-1.05)&(V[:,2]>1.0); G[~b]=0; C[:,2]=C[:,2] if arreo=='manta' else 0; G[:,1]=0
        if arreo=='manta': pass
        me=bpy.data.meshes.new('ovc'); me.vertices.add(len(V)); me.vertices.foreach_set('co',np.asarray(V,np.float32).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel().astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,F.shape[1],dtype=np.int32)); me.update(calc_edges=True); me.shade_smooth()
        for nm,Q in(('C',C),('G',G)): a=me.attributes.new(nm,'FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.concatenate([Q,np.ones((len(Q),1))],1).astype(np.float32).ravel())
        me.materials.append(None); MS[k]=me
    return MS[k]
def viste(o,mt): o.material_slots[0].link='OBJECT'; o.material_slots[0].material=mt; return o
PC={}
def pelo_ob(nm,gen,mt,rad):
    if nm not in PC: cu=pelos(nm,gen(),None,rad); PC[nm]=cu
    q=bpy.data.objects.new('crin',PC[nm]); link(q); q.pass_index=7; return viste(q,mt)
CORCELES=[]; CC={}
def nuevo():
    sc=bpy.context.scene
    if not sc.get('corcel'): sc['corcel']=1; [q.clear() for q in(CORCELES,CC,MS,PC)]
def corcel(M,capa=0,fase=0,fino=True,penacho=True,manta='#8f1f26',arreo='guerra',col=None,crin=None):
    """M: matriz de mundo (con escala). capa 0 castaño oscuro, 1 tordo, 2 alazán, 3 negro"""
    nuevo()
    if col: capa=col
    if (capa,manta) not in CC:
        a,b,cr,cl=(col,'#%02x%02x%02x'%tuple(int(int(col[i:i+2],16)*.38) for i in(1,3,5)),crin or '#1a120c',sum(int(col[i:i+2],16) for i in(1,3,5))>400) if col else [('#4a2a18','#120c08','#0e0906',False),('#b9b2a6','#4c4844','#d9d2c4',True),('#7a3f1c','#3a1d0e','#5a2c12',False),('#1c1614','#0a0807','#080606',False)][capa]; CC[capa,manta]=(pelaje(a,b,manta,cl),hairm(cr,.32),simple('#050302',.05))
    mt,hm,oj=CC[capa,manta]; o=bpy.data.objects.new('ov',mesh_t(fase,arreo)); link(o); viste(o,mt); H=[]; T=[]; asn=MODO[0]=='asno'; ga=MODO[0]=='galope'; sm=capa if isinstance(capa,int) else 0
    f_=(fino,ga,asn)
    H.append(pelo_ob(f'crin{sm}{f_}',lambda:hebras((900 if asn else 2600) if fino else 420,3+sm,.07 if asn else .30,False,ga),hm,.0042 if fino else .010)); T.append(pelo_ob(f'cola{sm}{f_}',lambda:hebras((500 if asn else 1700) if fino else 300,9+sm,1,True,ga),hm,.0044 if fino else .011))
    for sx in(-1,1): e=lathe([(.001,-.021),(.015,-.014),(.021,0),(.015,.014),(.001,.021)],(sx*.083,-1.118,1.722),oj,12); H.append(e)
    if penacho:
        az,ro,or_=simple('#1f4a8a',.35,.3),simple('#b3282a',.6),simple('#e6ab30',.22,1)
        o_=lathe([(.001,0),(.038,.0),(.045,.03),(.022,.055),(.001,.06)],(0,0,0),or_,16); o_.data.transform(Matrix.Translation((0,-1.035,1.865))@Matrix.Rotation(.25,4,'X')); H.append(o_); r=np.random.RandomState(4)
        for i in range(9 if fino else 5):
            a=(i/(8 if fino else 4)-.5)*1.15; P_=[(0,0,0)]+[(math.sin(a)*.42*u*(1+.15*u),.16*u*u,.44*u*math.cos(a*.6)-.10*u**3) for u in np.linspace(.15,1,7)]; f_=tubo3p([Vector((0,-1.035,1.905))+Vector(p) for p in P_],lambda u:.006+.026*math.sin(math.pi*min(1,u*1.02)**1.3),(az,ro,or_)[i%3]); H.append(f_)
    c=dict(o=o,mt=mt,arreo=arreo,H=H,T=T,M=M.copy(),f=fase); CORCELES.append(c); pose(c,0); return c
def tubo3p(P_,rf,mt):
    from sc17 import tubo3
    return tubo3(P_,rf,mt,8,'pen')
def pose(c,t):
    u=(c['f']+t)%(KG if MODO[0]=='galope' else K); c['o'].data=mesh_t(u,c['arreo']); viste(c['o'],c['mt']); c['o'].matrix_world=c['M']; B=Matrix.Translation((0,0,bob(u))); 
    for h in c['H']: h.matrix_world=c['M']@B@Rn(u)
    w=2*math.pi*u/(KG if MODO[0]=='galope' else K)
    for h in c['T']: h.matrix_world=c['M']@B@Matrix.Translation((0,.86,1.24))@Matrix.Rotation(.16*math.sin(w),4,'Z')@Matrix.Rotation(.07*math.sin(2*w+1),4,'X')@Matrix.Translation((0,-.86,-1.24))

K_G=48; GIRO=2*math.pi*34/6   # en 48 cuadros avanza 18 m
def lineal(o):
    ac_=o.animation_data.action; fc=[]
    try: fc=list(ac_.fcurves)
    except Exception:
        for la in ac_.layers:
            for st in la.strips:
                for cb in st.channelbags: fc+=list(cb.fcurves)
    for c in fc:
        c.extrapolation='LINEAR'
        for kp in c.keyframe_points: kp.interpolation='LINEAR'
# ---- carro real de oro
def oro_lab(col='#e2a62c',sc=1.):
    m,t,n,l=nt('oro'); p=P(n); tc=n.new('ShaderNodeTexCoord').outputs['Object']; r=ramp(n,l,noise(n,l,9*sc,6,.65,tc).outputs[0],[(.25,.55),(.6,1.05),(.8,1.2)]); f=n.new('ShaderNodeMix'); f.data_type='RGBA'; f.blend_type='MULTIPLY'; f.inputs[0].default_value=1; f.inputs[6].default_value=lin(col); l.new(r.outputs[0],f.inputs[7]); l.new(f.outputs[2],p.inputs['Base Color']); p.inputs['Metallic'].default_value=1; q=ramp(n,l,noise(n,l,26*sc,5,.7,tc).outputs[0],[(.3,.20),(.75,.42)]); l.new(q.outputs[0],p.inputs['Roughness'])
    v=n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=34*sc; l.new(tc,v.inputs['Vector']); b=bump(n,l,v.outputs[0],.25,.006); l.new(b.outputs[0],p.inputs['Normal']); return m
def carro_real(M,capa=0,fase=0,fino=True,jinete=True,k=0,real=False,estilo='oro',cols=None,rodar=False,fases=None):
    from sc17 import tubo3
    or_,o2,lap,roj,cue=(oro_lab(),oro_lab('#c98a20',1.6),simple('#17407f',.28,.35),simple('#a3222a',.5),simple('#3a1f12',.55)) if estilo=='oro' else (oro_lab('#9a6232'),oro_lab('#7a4a26',1.6),simple('#5a1f1a',.45),simple('#8a5a2a',.5),simple('#3a1f12',.55)); wd=ashlar('#6a4426',2,.12,.01,.5); L=[]
    def pon(o): o.data.transform(M); L.append(o); return o
    for s in(-1,1): corcel(M@Matrix.Translation((s*.40,-1.52,0)),capa,fases[(s+1)//2] if fases else fase+((2 if rodar else 5) if s>0 else 0),fino,estilo=='oro','#8f1f26' if real else ('#1f3f78','#7a5a1c','#8f1f26')[k%3],'guerra' if estilo=='oro' or jinete else 'simple',cols[(s+1)//2] if cols else None)
    n=64; top=lambda i:1.42-.34*(1-min(1,min(i,n-1-i)/(n*.26)))**1.5; an=lambda i:math.pi*(-.12+1.24*i/(n-1)); pt=lambda i,z,r=.56:(r*math.cos(an(i)),.62-r*math.sin(an(i)),z)
    m_=14; V=[pt(i,.50+(top(i)-.50)*j/(m_-1),.56+.035*math.sin(math.pi*j/(m_-1))) for i in range(n) for j in range(m_)]; F=[(i*m_+j,(i+1)*m_+j,(i+1)*m_+j+1,i*m_+j+1) for i in range(n-1) for j in range(m_-1)]; o=mesh('caja',V,F,or_); o.modifiers.new('s','SOLIDIFY').thickness=.022; pon(o)
    pon(tubo3([pt(i,top(i)) for i in range(n)],lambda u:.026,o2,10)); pon(tubo3([pt(i,.51,.575) for i in range(n)],lambda u:.024,o2,10)); pon(tubo3([pt(i,.60,.592) for i in range(n)],lambda u:.013,lap,8)); pon(tubo3([pt(i,.50+(top(i)-.50)*.86,.585) for i in range(n)],lambda u:.012,lap,8))
    for i in range(4,n-3,5):   # pétalos de loto en relieve
        a=an(i); q=Matrix.Translation(Vector(pt(i,.66,.592)))@Matrix.Rotation(math.pi/2-a,4,'Z').inverted(); z0=.66; h=(top(i)-z0)*.52; P_=[pt(i+d*1.9,z0+h*zz,.601) for d,zz in((0,0),(-1,.55),(0,1),(1,.55),(0,0))]; pon(tubo3(P_,lambda u:.009,(o2,lap,roj)[i%3],6))
    dv=lathe([(.001,0),(.13,.0),(.13,.018),(.105,.03),(.001,.036)],(0,0,0),o2,30)
    for s in(-1,1):
        a=math.pi/2-s*1.08; c=Vector((.60*math.cos(a),.62-.60*math.sin(a),1.02)); d=Vector((math.cos(a),-math.sin(a),0)).to_track_quat('Z','Y').to_matrix().to_4x4()
        for r_,h_,mt in((.155,.0,o2),(.120,.012,lap),(.062,.026,or_)): pon(lathe([(.001,h_),(r_,h_),(r_*.96,h_+.014),(.001,h_+.02)],(0,0,0),mt,30)).data.transform(M@Matrix.Translation(c)@d@M.inverted())
    dv.data.transform(M@Matrix.Translation((0,.05,1.02))@Matrix.Rotation(1.5708,4,'X')); L.append(dv)
    pon(box((0,.74,.49),(1.08,.92,.05),wd,.01)); pon(tubo3([(-.80,.84,.50),(.80,.84,.50)],lambda u:.030,wd,10))
    pon0=pon
    for s in(-1,1):
        R=.50; x=s*.74; nn=48
        if rodar:
            A_=bpy.data.objects.new('eje',None); link(A_); A_.matrix_world=M@Matrix.Translation((x,.84,.50)); B_=bpy.data.objects.new('gira',None); link(B_); B_.parent=A_; TI=Matrix.Translation((-x,-.84,-.50))
            for t_,a_ in((-1,-GIRO/K_G),(K_G+1,GIRO*(1+1/K_G))): B_.rotation_euler=(a_,0,0); B_.keyframe_insert('rotation_euler',frame=t_)
            lineal(B_)
            def pon(o,B_=B_,TI=TI): o.data.transform(TI); o.parent=B_; L.append(o); return o
        else: pon=pon0
        pon(tubo3([(x,.84+R*math.cos(6.2832*i/nn),.50+R*math.sin(6.2832*i/nn)) for i in range(nn+1)],lambda u:.030,o2,10)); pon(tubo3([(x,.84+(R+.022)*math.cos(6.2832*i/nn),.50+(R+.022)*math.sin(6.2832*i/nn)) for i in range(nn+1)],lambda u:.020,cue,8))
        for i in range(6): a=6.2832*i/6+.3; pon(tubo3([(x,.84+.05*math.cos(a),.50+.05*math.sin(a)),(x,.84+R*math.cos(a),.50+R*math.sin(a))],lambda u:.024-.009*math.sin(math.pi*u),wd if i%2 else o2,8))
        o=lathe([(.001,-.10),(.045,-.10),(.075,-.03),(.075,.03),(.045,.10),(.001,.11)],(0,0,0),or_,20); o.data.transform(Matrix.Translation((x,.84,.50))@Matrix.Rotation(1.5708,4,'Y')); pon(o)
    pon=pon0; pon(tubo3([(0,.40,.50),(0,.0,.52),(0,-.7,.78),(0,-1.75,1.36)],lambda u:.036-.010*u,wd,10)); pon(tubo3([(x_,-1.78+.0*x_,1.40+.10*math.cos(x_*7.8)) for x_ in np.linspace(-.72,.72,25)],lambda u:.024,o2,10))
    if jinete:
        q=M@Vector((0,.74,.52)); rz=math.degrees(M.to_euler().z); s_=M.to_scale().x; guerrero(q.x,q.y,q.z,rz,s_*(1.02 if real else .97),k,met='#e0aa38' if real else '#b8893a',tun='#efe6d2' if real else ('#d8cbae','#a8452e','#2f5a86')[k%3],lanza=False,lo=not fino,grebas=False)
        for s in(-1,1):
            for b_ in(-.07,.07): pon(tubo3([(s*(.40)+b_,-2.52 if not rodar else -2.15,1.56 if not rodar else 1.47),(s*.34+b_*.6,-1.75,1.52),(s*.16,-.2,1.46),(s*.12,.44,1.50)],lambda u:.0075,cue,6))
    return L
