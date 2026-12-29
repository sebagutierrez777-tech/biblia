from sc6 import *
import actor as ac
BC={}
A3=lambda *v:np.array(v,float)
def bestia(kind='caballo',paso=0,h=.022):
    """malla de caballo, asno o buey mirando a -Y (caché por postura)"""
    k=(kind,round(paso,2))
    if k in BC: return BC[k]
    ox=kind=='buey'; as_=kind=='asno'; T=1.28 if ox else 1.0; P1=[]
    c=lambda a,b,r1,r2:P1.append((A3(*a),A3(*b),r1,r2))
    c((0,-.42,1.12),(0,.48,1.14),.27*T,.285*T); c((0,-.55,1.10),(0,-.45,1.12),.235*T,.26*T); c((0,.55,1.18),(0,.60,1.16),.265*T,.25*T)
    if ox: c((0,-.62,1.24),(0,-1.02,1.34),.24,.16); c((0,-1.02,1.36),(0,-1.42,1.16),.150,.095)
    else: c((0,-.60,1.25),(0,-1.00,1.74),.20,.115); c((0,-1.0,1.76),(0,-1.42,1.44),.112,.064); c((0,-1.06,1.68),(0,-1.18,1.56),.098,.085)
    for s in(-1,1):
        if ox: c((s*.10,-1.0,1.46),(s*.24,-1.0,1.44),.04,.02)
        elif as_: c((s*.05,-.97,1.84),(s*.10,-.93,2.12),.036,.014)
        else: c((s*.05,-.98,1.84),(s*.062,-1.0,1.97),.028,.009)
        f=paso*s; c((s*.13*T,-.46,1.02),(s*.13*T,-.48-.20*f,.56+.05*abs(f)),.115,.054); c((s*.13*T,-.48-.20*f,.56+.05*abs(f)),(s*.13*T,-.46-.42*f+.16*max(0,-f),.10+.10*max(0,-f)),.046,.034); e=(-.46-.42*f+.16*max(0,-f),.10+.10*max(0,-f)); c((s*.13*T,e[0]-.01,e[1]-.02),(s*.13*T,e[0]-.035,e[1]-.075),.042,.054)
        f=-paso*s; c((s*.14*T,.54,1.06),(s*.14*T,.42-.24*f,.72),.175,.085); c((s*.14*T,.42-.24*f,.72),(s*.13*T,.66-.30*f,.48),.078,.046); c((s*.13*T,.66-.30*f,.48),(s*.13*T,.60-.40*f,.10+.08*max(0,-f)),.040,.034); e=(.60-.40*f,.10+.08*max(0,-f)); c((s*.13*T,e[0]-.01,e[1]-.02),(s*.13*T,e[0]-.035,e[1]-.075),.042,.054)
    if ox or as_: c((0,.84,1.22),(0,.92,.62),.03,.018); c((0,.92,.62),(0,.93,.48),.045,.02)
    else: c((0,.80,1.27),(0,.98,1.02),.045,.065); c((0,.98,1.02),(0,1.04+.12*abs(paso),.50),.070,.030)
    def f(G):
        d=None
        for a,b,r1,r2 in P1:
            q=ac.cone(G,a,b,r1,r2); d=q if d is None else ac.smin(d,q,.055)
        return d
    V,F=ac.mc(f,(-.52,-1.62,-.02),(.52,1.30,2.2),h); BC[k]=(V,F); return V,F
def animal(kind,x,y,z,rz=0,s=1,col='#5a3a24',paso=0,crin='#1a120c'):
    """caballo y asno con músculos, pelaje, crin y cola (corcel.py); el buey conserva su forma y gana pelaje"""
    import corcel as Q; M=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Scale(s,4)
    if kind=='buey':
        antes=set(bpy.data.objects); animal_viejo(kind,x,y,z,rz,s,col,paso,crin); m=Q.pelaje(col,'#%02x%02x%02x'%tuple(int(int(col[i:i+2],16)*.45) for i in(1,3,5)))
        for o in set(bpy.data.objects)-antes:
            if o.name.split('.')[0]=='ov':
                o.data.materials.clear(); o.data.materials.append(m); n_=len(o.data.vertices); v=np.zeros(n_*3,np.float32); o.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); I=np.array(M.inverted()); v=v@I[:3,:3].T+I[:3,3]; c=np.zeros((n_,4),np.float32); c[:,3]=1
                c[:,0]=np.clip(np.maximum(np.clip((.58-v[:,2])/.40,0,1)*.7,np.clip((-1.33-v[:,1])/.06,0,1)*.9),0,1); c[:,1]=v[:,2]<.075; a_=o.data.attributes.new('C','FLOAT_COLOR','POINT'); a_.data.foreach_set('color',c.ravel())
        return M
    Q.MODO[0]='asno' if kind=='asno' else 'piafa'; t=0 if abs(paso)<.35 else 2 if abs(paso)<.6 else 4; t=t+12 if paso<0 and t else t
    Q.corcel(M,0,t,True,False,'#6a4a2c','simple',col,crin if kind!='asno' else '#2e2620'); Q.MODO[0]='piafa'; return M
def animal_viejo(kind,x,y,z,rz=0,s=1,col='#5a3a24',paso=0,crin='#1a120c'):
    V,F=bestia(kind,paso); m=plaster(col,.8,.55); p=P(m.node_tree.nodes); p.inputs['Sheen Weight'].default_value=.06; o=mesh('ov',V,F,m); M=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Scale(s,4); o.data.transform(M); L=[o]; dk=simple(crin,.6)
    if kind!='buey':
        r=np.random.RandomState(3); n=900 if kind=='caballo' else 260; t=r.rand(n); B=np.stack([r.normal(0,.012,n),-.62-.40*t+.13,1.44+.46*t],1); le=.20 if kind=='caballo' else .05; S_=np.zeros((n,5,3)); sd=np.where(r.rand(n)<.85,1,-1)
        for q in range(5): u=q/4; S_[:,q]=B+np.stack([sd*(.02+.10*u**.7)*le/.2,.06*u*le/.2+r.normal(0,.006,n),np.full(n,(.05*u-.20*u*u)*le/.2)],1)
        R=np.array(M); S_=S_@R[:3,:3].T+R[:3,3]; cu=bpy.data.hair_curves.new('crin'); cu.add_curves([5]*n); cu.attributes['position'].data.foreach_set('vector',S_.reshape(-1).astype(np.float32)); ra=cu.attributes.get('radius') or cu.attributes.new('radius','FLOAT','POINT'); ra.data.foreach_set('value',np.tile(np.array([.006,.006,.005,.004,.001])*s,n).astype(np.float32)); cu.materials.append(hairm(crin)); link(bpy.data.objects.new('crin',cu))
    for sx in (-1,1):
        e=lathe([(.001,-.018),(.018,0),(.001,.018)],(0,0,0),simple('#0c0806',.1),10); hz=(sx*.105,-1.13,1.40) if kind=='buey' else (sx*.083,-1.12,1.72); e.data.transform(M@Matrix.Translation(hz))
        if kind=='buey':
            hm=simple('#d8c9a4',.45); pr=None
            for a,b,r1,r2 in (((sx*.10,-1.02,1.50),(sx*.24,-1.04,1.56),.035,.028),((sx*.24,-1.04,1.56),(sx*.30,-1.12,1.72),.028,.006)): a,b=Vector(a),Vector(b); d=b-a; h_=lathe([(r1,0),(r2,d.length)],(0,0,0),hm,12); h_.data.transform(M@Matrix.Translation(a)@d.to_track_quat('Z','Y').to_matrix().to_4x4())
    return M
def rueda(M,r,mt,rays_=6):
    V=[];F=[];n,k=40,8
    for i in range(n):
        for j in range(k): a,b=6.2832*i/n,6.2832*j/k; q=r+.028*math.cos(b); V.append((.03*math.sin(b),q*math.cos(a),q*math.sin(a)))
    F=[(i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k) for i in range(n) for j in range(k)]; o=mesh('ru',V,F,mt); o.data.transform(M)
    for i in range(rays_//2): o=lathe([(.016,-r),(.016,r)],(0,0,0),mt,8); o.data.transform(M@Matrix.Rotation(math.pi*i/(rays_//2),4,'X'))
    o=lathe([(.001,-.09),(.05,-.09),(.05,.09),(.001,.09)],(0,0,0),mt,14); o.data.transform(M@Matrix.Rotation(1.5708,4,'Y'))
def carro_viejo(x,y,z,rz,s=1,col=('#4a2f20','#6b4630'),paso=.9,gente=True,k=0):
    for i,sx in enumerate((-.36,.36)): 
        q=Matrix.Rotation(math.radians(rz),4,'Z')@Vector((sx*s,-1.5*s,0)); animal('caballo',x+q.x,y+q.y,z,rz,s,col[i%2],paso if i else -paso)
    M=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Scale(s,4); wd=ashlar('#6a4426',2,.12,.01,.5); br=simple('#b07a34',.35,.9)
    for sx in (-1,1): rueda(M@Matrix.Translation((sx*.68,.75,.48)),.48,simple('#4a2f1c',.6))
    V=[];F=[];n=26
    for i in range(n):
        a=math.pi*(-.12+1.24*i/(n-1)); h=.95 if .2<i/(n-1)<.8 else .55+.4*min(i,n-1-i)/(n*.2)
        for zz in (.50,.50+h*.88): V.append((.55*math.cos(a),.62-.55*math.sin(a),zz))
    F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)]; o=mesh('caja',V,F,br); o.data.transform(M); o.modifiers.new('s','SOLIDIFY').thickness=.03*s; o=box((0,.72,.49),(1.05,.85,.05),wd,.01); o.data.transform(M)
    o=lathe([(.03,0),(.03,2.4)],(0,0,0),wd,10); o.data.transform(M@Matrix.Translation((0,.4,.55))@Matrix.Rotation(1.5708+.18,4,'X')); o=box((0,-1.55,1.18),(1.1,.07,.07),wd,.01); o.data.transform(M)
    if gente:
        q=M@Vector((0,.72,.52)); guerrero(q.x,q.y,q.z,rz,s*.95,k,met='#8a6a3a',lanza=False,lo=True)
def carro(x,y,z,rz,s=1,col=('#4a2f20','#6b4630'),paso=.9,gente=True,k=0):
    import corcel as Q; Q.MODO[0]='piafa'; M=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Scale(s,4); eg=ORO_CARRO[0]
    if s>2.5: return carro_viejo(x,y,z,rz,s,col,paso,gente,k)
    Q.carro_real(M,0,0,s<1.3,gente,k,False,'oro' if eg else 'bronce',col,False,(4,16) if gente or abs(paso)>.95 else (0,2))
ORO_CARRO=[False]
CASCO='#b98237'
def coraza(e,mt,z0,z1,off=.014,solo=None,name='cor'):
    c=bpy.data.collections[e['c']]; bo=next(o for o in c.objects if '_body' in o.name); return bo
def pieza(e,cond,off,mt,sol=.006):
    """placa de armadura: copia la piel de una zona y la separa hacia afuera"""
    c=bpy.data.collections[e['c']]; bo=next(o for o in c.objects if '_body' in o.name); me=bo.data; V=np.array([v.co for v in me.vertices]); N=np.array([v.normal for v in me.vertices]); m=cond(V); F=[tuple(p.vertices) for p in me.polygons if all(m[i] for i in p.vertices)]
    if not F: return
    u=sorted({i for f in F for i in f}); mp={a:b for b,a in enumerate(u)}; bpy.context.view_layer.update(); ATT[0]=e.get('ii'); o=mesh('pie',(V+N*off)[u],[tuple(mp[i] for i in f) for f in F],mt); o.modifiers.new('m','SMOOTH').iterations=4; o.modifiers.new('s','SOLIDIFY').thickness=sol; o.modifiers['s'].offset=1; o.data.transform(e.matrix_world); ATT[0]=None; return o
def escamas(col,sc=26):
    m,t,n,l=nt('esc'); p=P(n); g=n.new('ShaderNodeTexCoord').outputs['Object']; v=n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=sc; v.inputs['Randomness'].default_value=.15; mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,.7); l.new(g,mp.inputs[0]); l.new(mp.outputs[0],v.inputs['Vector']); r=ramp(n,l,v.outputs[0],[(.1,1.15),(.65,.35)]); f=n.new('ShaderNodeMix'); f.data_type='RGBA'; f.blend_type='MULTIPLY'; f.inputs[0].default_value=1; f.inputs[6].default_value=lin(col); l.new(r.outputs[0],f.inputs[7]); l.new(f.outputs[2],p.inputs['Base Color']); p.inputs['Metallic'].default_value=.92; p.inputs['Roughness'].default_value=.36; b=bump(n,l,v.outputs[0],-.8,.015); l.new(b.outputs[0],p.inputs['Normal']); return m
def guerrero(x,y,z,rz,s=1,k=0,met='#8d9096',tun=None,lanza=True,escudo=False,lo=False,cresta=None,grebas=True,**kw):
    ts=['#7a2f28','#8a6a42','#3f5a6a','#6a4a2a','#a88a5a','#5a5f3a']; e=who('guerrero',x,y,rz,z,k,s,tunic=tun or ts[k%6],belt='#4a2f1c',lo=lo,hd=.15 if lo else .7,**kw); bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; hp=Vector(c['head']); bo=next(o for o in c.objects if '_body' in o.name); hv=np.array([v.co for v in bo.data.vertices]); top=hv[(abs(hv[:,0]-hp.x)<.12)][:,2].max(); mt=simple(met,.34,.92)
    ey=top-.115; pieza(e,lambda V:(V[:,2]>ey+.030)&(abs(V[:,0]-hp.x)<.13)|((V[:,2]>ey-.11)&(V[:,1]>hp.y+.015)&(abs(V[:,0]-hp.x)<.12)&(V[:,2]>hp.z+.0)),.020,mt)
    if grebas: pieza(e,lambda V:(V[:,2]<.47)&(V[:,2]>.10),.010,mt)
    tu=next((o for o in c.objects if '_tunic' in o.name),None)
    if tu:
        V=np.array([v.co for v in tu.data.vertices]); bz=1.06; q=(V[:,2]>bz)&(abs(V[:,0])<.235); F=[tuple(p.vertices) for p in tu.data.polygons if all(q[i] for i in p.vertices)]; N=np.array([v.normal for v in tu.data.vertices]); u=sorted({i for f in F for i in f}); mp={a:b for b,a in enumerate(u)}
        if F: ATT[0]=e.get('ii'); o=mesh('pie',(V+N*.012)[u],[tuple(mp[i] for i in f) for f in F],escamas(met,30 if s<1.3 else 24)); o.modifiers.new('m','SMOOTH').iterations=6; o.modifiers.new('s','SOLIDIFY').thickness=.008; o.modifiers['s'].offset=1; o.data.transform(e.matrix_world); ATT[0]=None
    if cresta: ATT[0]=e.get('ii'); V=[];F=[]; 
    if cresta:
        for i in range(15): a=math.pi*(-.05+.95*i/14); cy=hp.y+.005; V+=[(hp.x-.012,cy-.115*math.cos(a),ey+.02+.125*math.sin(a)),(hp.x+.012,cy-.115*math.cos(a),ey+.02+.125*math.sin(a)),(hp.x,cy-.185*math.cos(a),ey+.02+.20*math.sin(a))]
        F=[q for i in range(14) for q in ((3*i,3*i+3,3*i+5,3*i+2),(3*i+1,3*i+2,3*i+5,3*i+4))]; o=mesh('cre',V,F,fabric(cresta)); o.data.transform(e.matrix_world); ATT[0]=None
    if lanza:
        ATT[0]=None; w=e.matrix_world@(Vector(c['wrist.L'])+Vector((0,-.085,.0))); L=2.35*s if lanza is True else lanza; lathe([(.016*s,0),(.016*s,L)],(w.x,w.y,z),rock('#5a3d26','#7a5a3a',6,.2),10); lathe([(.016*s,L-.02),(.045*s,L+.06*s),(.028*s,L+.16*s),(.001,L+.34*s)],(w.x,w.y,z),simple('#a8adb4',.28,.95),12)
    if escudo:
        ATT[0]=e.get('ii'); w=e.matrix_world@(Vector(c['wrist.R'])+Vector((-.03,-.10,.10))); M=Matrix.Translation(w)@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Rotation(1.45,4,'X'); o=lathe([(.001,.11*s),(.10*s,.10*s),(.13*s,.05*s),(.36*s,.02*s),(.40*s,-.01*s),(.38*s,-.03*s),(.001,.03*s)],(0,0,0),simple(met,.36,.9),44); o.data.transform(M); ATT[0]=None
    return e
if __name__=='__main__':
    reset(w=1200,h=480); skyday(elev=32,rot=-130,st=.12,sun=4.6); grid(-30,30,-9,40,2,2,lambda X,Y:X*0,earth()); animal('caballo',-3.6,0,0,70,1,'#5a3422',.8); animal('asno',-1.7,.2,0,60,.78,'#8a8078',0,'#2a2420'); animal('buey',.2,.6,0,60,.95,'#8a5a38'); carro(4.6,1.8,0,-60,1); guerrero(1.9,-.8,0,-10,1.62,0,'#b98237',tun='#6a2f28',escudo=True); guerrero(3.0,-1.5,0,-20,1,2,cresta='#a02c28'); who('cruz',-5.2,0,20,0,0); cam((0,-10,1.7),(0,0,1.4),44); S().cycles.samples=20; render('/home/claude/b3/v.png')
