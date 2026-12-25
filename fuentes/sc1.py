from env import *
def areopago(night=False):
    reset(); 
    HAZE[0]=('#a9bfdc',700,.45,.75) if not night else ('#1b2c50',420,.6,.5)
    if not night: skyday(elev=28,rot=-118,st=.10,cloud=.5,sun=4.2,scol=(1,.86,.68),seed=1.3)
    else: skynight(moon=(38,-105),mst=.75,low='#2a4470',high='#070d22',amb=1.1)
    st=rock('#8a7a66','#c2b196',.8,.35)
    def h(X,Y): 
        t=np.clip((Y-3.2)/7,0,1); return (fbm(X*.45+3,Y*.45,5,6)-.5)*.55+(fbm(X*2,Y*2,8,4)-.5)*.10-t*t*(3-2*t)*22
    grid(-14,14,-7.5,12,520,360,h,st); rocks(140,(-8,8,-4.5,3),h,st,(.03,.22),3)
    grass(420,(-9,9,-5,3.4),h,'#7a7a40',.13,4,mask=lambda x,y:max(0,float(fbm(np.array(x*.8),np.array(y*.8),9,3))-.42)*3)
    # valle y ciudad
    gr=earth('#7d6f4c','#a3936a','#4f5a30',.35,.06); hv=lambda X,Y:-26+fbm(X*.02,Y*.02,3,6)*14; grid(-420,420,10,700,200,200,hv,gr)
    r=np.random.RandomState(4); wl=[plaster(c) for c in ('#d8c8a8','#c9b18a','#e0d4ba')]; rf=plaster('#8f5a40')
    for i in range(300):
        x,y=r.uniform(-130,130),r.uniform(55,190); z=float(hv(np.array(x),np.array(y))); w,d,hh=r.uniform(4,8),r.uniform(4,8),r.uniform(2.5,5); a=r.uniform(-20,20); box((x,y,z+hh/2),(w,d,hh),wl[i%3],0,a)
        V=[(-w*.55,-d*.55,0),(w*.55,-d*.55,0),(w*.55,d*.55,0),(-w*.55,d*.55,0),(-w*.55,0,1.6),(w*.55,0,1.6)]; o=mesh('r',V,[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],rf,False); o.location=(x,y,z+hh); o.rotation_euler=(0,0,math.radians(a))
    # acrópolis
    cx,cy=34,235; rk=rock('#8b7a62','#b8a585',.09,.10)
    def ha(X,Y):
        d=np.sqrt(((X-cx)/78)**2+((Y-cy)/50)**2)+(fbm(X*.05,Y*.05,6,6)-.5)*.35; k=np.clip((1.12-d)/.22,0,1); k=k*k*(3-2*k); return -22+k*(27+(fbm(X*.12,Y*.12,2,5)-.5)*5*(1-np.clip((.75-d)*5,0,1)))
    grid(cx-110,cx+110,cy-75,cy+70,440,300,ha,rk); Z=5.0
    mb=ashlar('#e3d6ba',3,1.2,.02,.7,.3,var=.05); 
    def temple(x0,y0,L,W,H,nl,nw,rz):
        ob=[]; pre=set(bpy.data.objects)
        for i,s in enumerate((0,.5,1.0)): box((0,0,.25+.5*i),(L+4-2*s*1.2,W+4-2*s*1.2,.5),mb,.03)
        for i in range(nl):
            for sy in (-1,1): column(-L/2+1+(L-2)*i/(nl-1),sy*(W/2-1),H,1.0,mb,1.5)
        for j in range(1,nw-1):
            for sx in (-1,1): column(sx*(L/2-1),-W/2+1+(W-2)*j/(nw-1),H,1.0,mb,1.5)
        box((0,0,1.5+H/2),(L*.72,W*.62,H),plaster('#b09a78'),0); box((0,0,1.5+H+1.4),(L+.6,W+.6,2.8),mb,.05); box((0,0,1.5+H+3),(L+1.8,W+1.8,.5),mb,.03)
        zz=1.5+H+3.2; a,b,p=L/2+.9,W/2+.9,4.2; mesh('ro',[(-a,-b,zz),(a,-b,zz),(a,b,zz),(-a,b,zz),(-a,0,zz+p),(a,0,zz+p)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],plaster('#a87a5c'),False)
        M=Matrix.Translation((x0,y0,Z))@Matrix.Rotation(math.radians(rz),4,'Z')
        for o in set(bpy.data.objects)-pre: o.data.transform(M) if o.data.users==1 else None
    temple(cx+8,cy,66,30,10.4,17,8,-24); temple(cx-38,cy+20,22,12,7,7,4,-12)
    # gente
    zf=lambda x,y:float(h(np.array(x),np.array(y)))-.02
    def w(n,x,y,rz,k,**q): who(n,x,y,rz,zf(x,y),k,**q)
    w('orator',-1.75,-.9,48,0,tunic='#d9cdb2',aba='#7b3b2c',haircol='#30211a',hd=.9)
    for n,x,y,rz,k in [('manC',1.15,-.9,-62,2),('manB',2.05,-.2,-70,5),('jose',2.95,-1.0,-80,3),('womA',1.55,.75,-50,4),('kneelpray',.35,.65,-40,8),('publican',3.05,.8,-68,7),('orator',4.0,-.1,-85,9),('manC',-3.6,.3,62,6),('womA',-4.35,-.6,75,1),('sitblind',.75,-2.0,-88,6)]: 
        if n!='jose' and not(n=='orator' and x>3): w(n,x,y,rz,k)
    w('manB',3.75,-.6,-78,6); w('manC',-2.9,1.4,40,9,haircol='#8a8378')
    if night:
        for x,y in ((-2.9,-1.5),(2.55,-1.5)):
            brazier(x,y,zf(x,y),1.0,80)
    cam((-.1,-11.2,1.7),(.05,0,1.42),48,10.6,5.6)
