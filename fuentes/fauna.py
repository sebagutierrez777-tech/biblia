from sc10 import *
FC={}
def _malla(kind,paso,h):
    k=(kind,round(paso,2))
    if k in FC: return FC[k]
    L=[]; c=lambda a,b,r1,r2:L.append((A3(*a),A3(*b),r1,r2)); sm=.06
    def pata(x,y,zt,rt,rk,rp,zk,f,atras=False,kn=.0):
        """pata con rodilla y pie"""
        a=(x,y,zt); b=(x,y-.16*f+(-.05 if atras else 0)+kn,zk); d=(x,y-.36*f+(.05 if atras else 0),rp*1.0+.10*max(0,-f)); c(a,b,rt,rk); c(b,(d[0],d[1],d[2]+rp*.6),rk,rp*.86); c((d[0],d[1]-.02,d[2]+rp*.2),(d[0],d[1]-rp*.7,d[2]),rp,rp*1.05)
    if kind=='elefante':
        sm=.10; c((0,-.75,2.0),(0,.85,1.95),.70,.74); c((0,-.3,1.75),(0,.6,1.72),.70,.70); c((0,-1.25,2.35),(0,-1.55,2.35),.46,.44); c((0,-1.50,2.62),(0,-1.62,2.50),.28,.28)
        T=[(0,-1.85,2.20),(0,-2.12,1.75),(0,-2.16,1.20),(0,-2.10,.70),(0,-2.26,.42)]; R=[.25,.19,.14,.105,.085]
        for i in range(4): c(T[i],T[i+1],R[i],R[i+1])
        for s in (-1,1): f=paso*s; pata(s*.40,-.80,1.5,.27,.21,.22,.75,f*.8); pata(s*.42,.95,1.5,.30,.21,.22,.75,-f*.8,True)
        c((0,1.55,1.9),(0,1.72,1.0),.05,.03); box_=((-1.2,-2.6,-.02),(1.2,2.0,3.1))
    elif kind=='jirafa':
        c((0,-.45,2.35),(0,.45,2.15),.36,.33); c((0,-.62,2.55),(0,-1.25,4.15),.24,.115); c((0,-1.22,4.22),(0,-1.62,4.02),.125,.07); c((0,-1.2,4.25),(0,-1.36,4.18),.13,.11)
        for s in (-1,1): c((s*.055,-1.16,4.34),(s*.075,-1.13,4.55),.026,.034); c((s*.09,-1.12,4.30),(s*.23,-1.08,4.36),.045,.018); f=paso*s; pata(s*.19,-.45,2.1,.15,.075,.065,1.08,f); pata(s*.18,.52,2.0,.18,.080,.065,1.05,-f,True)
        c((0,.76,2.2),(0,.92,1.35),.035,.02); c((0,.92,1.35),(0,.93,1.15),.04,.03); box_=((-.6,-1.85,-.02),(.6,1.2,4.7))
    elif kind=='leon':
        sm=.05; c((0,-.40,.86),(0,.42,.84),.215,.195); c((0,-.50,.90),(0,-.66,1.08),.20,.17); c((0,-.72,1.16),(0,-.80,1.14),.155,.145); c((0,-.88,1.10),(0,-.99,1.07),.085,.070)
        for s in (-1,1): c((s*.105,-.70,1.28),(s*.125,-.70,1.33),.042,.030); f=paso*s; pata(s*.13,-.42,.78,.125,.070,.062,.42,f*.8); pata(s*.14,.46,.78,.155,.075,.062,.42,-f*.8,True,-.05)
        c((0,.60,.90),(0,1.0,.62),.035,.022); c((0,1.0,.62),(0,1.22,.66),.022,.02); c((0,1.22,.66),(0,1.32,.69),.045,.02); box_=((-.5,-1.25,-.02),(.5,1.5,1.6))
    elif kind=='camello':
        c((0,-.55,1.42),(0,.50,1.42),.33,.31); c((0,-.02,1.72),(0,.06,1.90),.26,.11); c((0,-.80,1.42),(0,-1.22,1.32),.18,.13); c((0,-1.22,1.32),(0,-1.42,1.92),.125,.095); c((0,-1.42,2.0),(0,-1.80,1.90),.115,.075); c((0,-1.70,1.86),(0,-1.82,1.84),.085,.075)
        for s in (-1,1): c((s*.07,-1.36,2.08),(s*.10,-1.33,2.17),.03,.016); f=paso*s; pata(s*.17,-.58,1.25,.14,.078,.088,.68,f); pata(s*.17,.56,1.28,.19,.078,.088,.70,-f,True)
        c((0,.80,1.45),(0,.90,.95),.035,.02); c((0,.90,.95),(0,.91,.80),.035,.025); box_=((-.55,-2.05,-.02),(.55,1.15,2.35))
    elif kind=='ciervo':
        c((0,-.32,.98),(0,.38,.98),.165,.165); c((0,-.42,1.06),(0,-.66,1.42),.115,.075); c((0,-.66,1.46),(0,-.90,1.36),.075,.042)
        for s in (-1,1): c((s*.05,-.62,1.52),(s*.15,-.58,1.62),.028,.012); f=paso*s; pata(s*.085,-.34,.88,.075,.036,.030,.46,f); pata(s*.09,.40,.90,.10,.038,.030,.48,-f,True)
        c((0,.52,1.03),(0,.60,.92),.04,.02); box_=((-.35,-1.05,-.02),(.35,.75,1.75))
    elif kind=='oso':
        sm=.07; c((0,-.45,.88),(0,.45,.86),.33,.36); c((0,-.72,1.02),(0,-.86,1.06),.22,.19); c((0,-.98,1.00),(0,-1.12,.96),.10,.075)
        for s in (-1,1): c((s*.13,-.80,1.24),(s*.14,-.80,1.26),.06,.05); f=paso*s; pata(s*.20,-.48,.72,.17,.12,.10,.40,f*.7); pata(s*.21,.50,.72,.20,.13,.10,.40,-f*.7,True)
        box_=((-.6,-1.35,-.02),(.6,1.0,1.5))
    def f(G):
        d=None
        for a,b,r1,r2 in L: q=ac.cone(G,a,b,r1,r2); d=q if d is None else ac.smin(d,q,sm)
        return d
    FC[k]=ac.mc(f,*box_,h); return FC[k]
COLF=dict(elefante='#7d766f',jirafa='#d2a45e',leon='#b98a4e',camello='#b58d5c',ciervo='#9a6438',oso='#4a3222')
def fiera(kind,x,y,z,rz=0,s=1,paso=.6,col=None,melena=True,h=None):
    V,F=_malla(kind,paso,h or dict(elefante=.045,jirafa=.035,camello=.028).get(kind,.022)); col=col or COLF[kind]
    if kind=='jirafa':
        m,t,n,l=nt('jir'); p=P(n); g=n.new('ShaderNodeTexCoord').outputs['Object']; vo=n.new('ShaderNodeTexVoronoi'); vo.feature='DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value=4.6/s; l.new(g,vo.inputs['Vector']); r=ramp(n,l,vo.outputs[0],[(.05,'#e2c48c'),(.10,'#8a5226')]); l.new(r.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.7
    else: m=plaster(col,.75,.72); p=P(m.node_tree.nodes); p.inputs['Sheen Weight'].default_value=.05
    M=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Scale(s,4); o=mesh('ov',V,F,m); o.data.transform(M)
    E=dict(elefante=(.36,-1.72,2.42,.030),jirafa=(.115,-1.36,4.26,.024),leon=(.075,-.905,1.19,.017),camello=(.095,-1.56,2.02,.020),ciervo=(.066,-.76,1.46,.015),oso=(.085,-.99,1.10,.014))[kind]; bk=simple('#0b0806',.1)
    for a in (-1,1): e=lathe([(.001,-1),(.7,-.7),(1,0),(.7,.7),(.001,1)],(0,0,0),bk,12); e.name='ov'; e.data.transform(M@Matrix.Translation((a*E[0],E[1],E[2]))@Matrix.Scale(E[3],4))
    if kind=='leon': e=boulder((0,0,0),(.034,.020,.022),simple('#2a1712',.4),2,0,3,.1); e.data.transform(M@Matrix.Translation((0,-1.055,1.105)))
    if kind=='elefante':
        for a in (-1,1):
            W=[];Q=[];n1,n2=16,14
            for i in range(n1):
                for j in range(n2): u=i/(n1-1); v=-1+2*j/(n2-1); r=.62*math.sin(min(1,u*1.0)*1.5708); W.append((a*(.40+.20*u+.05*math.sin(v*5)),-1.28+.72*u*(1-.35*v*v)+.0,2.42+.62*v*math.sin(.35+u*2.2)*(1.0 if v<0 else .72)))
            Q=[(i*n2+j,(i+1)*n2+j,(i+1)*n2+j+1,i*n2+j+1) for i in range(n1-1) for j in range(n2-1)]; e=mesh('ov',W,Q,m); e.modifiers.new('s','SOLIDIFY').thickness=.035; e.data.transform(M)
            iv=simple('#e8dcc0',.35); T=[(a*.22,-1.80,2.05),(a*.30,-2.10,1.75),(a*.30,-2.45,1.66),(a*.26,-2.72,1.78)]; RR=[.07,.055,.04,.008]
            for q in range(3): A_,B_=Vector(T[q]),Vector(T[q+1]); d=B_-A_; e=lathe([(RR[q],0),(RR[q+1],d.length)],(0,0,0),iv,14); e.name='ov'; e.data.transform(M@Matrix.Translation(A_)@d.to_track_quat('Z','Y').to_matrix().to_4x4())
    if kind=='ciervo':
        hm=simple('#8a6a44',.6)
        for a in (-1,1):
            for A_,B_,r1,r2 in (((a*.035,-.62,1.52),(a*.16,-.52,1.76),.016,.012),((a*.16,-.52,1.76),(a*.22,-.62,2.0),.012,.004),((a*.10,-.57,1.64),(a*.12,-.74,1.78),.010,.003),((a*.16,-.52,1.76),(a*.27,-.44,1.90),.010,.003)): A_,B_=Vector(A_),Vector(B_); d=B_-A_; e=lathe([(r1,0),(r2,d.length)],(0,0,0),hm,8); e.name='ov'; e.data.transform(M@Matrix.Translation(A_)@d.to_track_quat('Z','Y').to_matrix().to_4x4())
    if kind=='leon' and melena:
        r=np.random.RandomState(4); n=9000; a=r.uniform(0,6.283,n); q=r.uniform(0,1,n); yy=-.80+.36*q; cz=1.15-.26*q; rad=.150+.05*q; B=np.stack([rad*np.cos(a),yy,cz+rad*1.05*np.sin(a)],1); keep=~((np.sin(a)<-.93)&(q<.2)); B=B[keep]; a=a[keep]; n=len(B); D=np.stack([np.cos(a)*1.0,np.full(n,.55)+r.normal(0,.12,n),np.sin(a)*.9-.25],1)+r.normal(0,.10,(n,3)); D/=np.linalg.norm(D,axis=1,keepdims=True); Ls=r.uniform(.10,.20,n)*(1+.35*(np.sin(a)<0)); S_=np.zeros((n,5,3))
        for k in range(5): u=k/4; S_[:,k]=B+D*(Ls*u)[:,None]+np.array([0,.02,-.10])*(u*u)*Ls[:,None]*5*.5
        R=np.array(M); S_=S_@R[:3,:3].T+R[:3,3]; cu=bpy.data.hair_curves.new('ov'); cu.add_curves([5]*n); cu.attributes['position'].data.foreach_set('vector',S_.reshape(-1).astype(np.float32)); ra=cu.attributes.get('radius') or cu.attributes.new('radius','FLOAT','POINT'); ra.data.foreach_set('value',np.tile(np.array([.0035,.0035,.003,.002,.0006])*s,n).astype(np.float32)); cu.materials.append(hairm('#6a3c1c')); link(bpy.data.objects.new('ov',cu))
    return M
def carnero(x,y,z,rz,h_=None,s=1.1):
    a=set(bpy.context.scene.objects); rebano([(x,y,rz,s,0)],lambda X,Y:X*0+z); hm=simple('#a08a62',.5); M=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Scale(s,4)
    for sx in (-1,1):
        V=[];F=[];n,k=26,8
        for i in range(n):
            t=i/(n-1); an=-.6+t*5.2; r=.115*(1-.35*t); c_=Vector((sx*(.075+.10*t),-.42+r*math.sin(an)*-1+.03,.90+r*math.cos(an))); rr=.030*(1-t)+.006
            for j in range(k): b=j/k*6.283; V.append((c_.x+rr*math.cos(b),c_.y+rr*math.sin(b)*math.cos(an),c_.z+rr*math.sin(b)*math.sin(an)))
        F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)]; e=mesh('ov',V,F,hm); e.data.transform(M)
def testfauna(night=False):
    reset(); HAZE[0]=None; skyday(elev=40,rot=-130,cloud=.4,sun=5); grid(-20,20,-9,40,60,60,lambda X,Y:X*0,earth())
    for k,x,y,s in (('elefante',-5.2,3.0,1),('jirafa',-2.0,3.4,1),('camello',.6,2.0,1),('leon',-1.2,-.6,1),('ciervo',1.3,-.8,1),('oso',3.4,-.2,1)): fiera(k,x,y,0,-62,s)
    fiera('leon',5.0,1.2,0,10); carnero(-3.6,-.8,0,-60); cam((0,-10,2.0),(0,0,1.9),36,10,8)
