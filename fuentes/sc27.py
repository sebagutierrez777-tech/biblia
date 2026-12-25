from sc26 import *
def pablocasa3(night=False):
    reset(); HAZE[0]=None
    if night: skynight(moon=(26,14),mst=.6,low='#2a4877',high='#070e22',stars=1.2)
    else: skyday(elev=40,rot=-60,st=.14,cloud=.3,sun=9,scol=(1,.86,.62),ang=.008)
    pl,st=cuarto(night,'#cdb48c','#8f6a50',[(1.6,3.6,1.2,3.0)],H=4.0); fr=plaster('#7a3424'); box((0,4.12,.52),(13,.04,1.04),fr,.005); box((0,4.11,1.07),(13,.05,.06),plaster('#e0c890'),.005); wd=ashlar('#5a3a22',2.2,.2,.01,.5,axis='xy'); pp=plaster('#ead8ac'); cl=plaster('#a5633a')
    # el escriba (Baruc) copia lo que el profeta le dicta
    box((-.45,1.18,.23),(.72,.55,.46),ashlar('#6a4426',2,.2,.01,.5),.03); e=who('sitwrite',-.45,.92,10,.05,2,tunic='#e0d2b0',aba='#4e5a3a',belt='#4a2f1c',haircol='#2a1a10',tone='#b07c52',hd=.9); mark('escriba',(-.45,.9,1.3)); a,b=mano(e,'L',(0,0,0)),mano(e,'R',(0,0,0)); zt=min(a.z,b.z)-.075; tx,ty=(a.x+b.x)/2,min(a.y,b.y)-.02
    box((tx,ty-.05,zt-.03),(1.9,.72,.06),wd,.012); [box((tx+p*.86,ty-.05+q*.28,(zt-.06)/2),(.08,.08,zt-.06),wd,.01) for p in(-1,1) for q in(-1,1)]
    o=grid(-.42,.42,-.15,.15,50,6,lambda X,Y:.004+.05*np.clip((np.abs(X)-.34)/.08,0,1)**2,pp); o.data.transform(Matrix.Translation((b.x+.02,b.y-.05,zt+.004))); [lathe([(.001,-.17),(.030,-.17),(.030,.17),(.001,.17)],(0,0,0),pp,18).data.transform(Matrix.Translation((b.x+.02+s_*.43,b.y-.05,zt+.034))@Matrix.Rotation(1.5708,4,'X')) for s_ in (-1,1)]; ink=simple('#2a1a10',.9); r=np.random.RandomState(3); [box((b.x-.24+.18*(i%3)+.01,b.y+.05-.022*(i//3),zt+.0085),(.10+.05*r.rand(),.006,.001),ink,0) for i in range(21)]
    lathe([(.001,0),(.036,0),(.04,.05),(.022,.065),(.016,.065),(.001,.03)],(b.x+.56,b.y+.06,zt),simple('#2a1a14',.4),20); pegado(e,lambda:tubo3([(b.x+.01,b.y-.07,b.z-.03),(b.x+.06,b.y-.02,b.z+.17)],lambda t:.004+.006*t,simple('#c9b480',.7),6,'pluma')); lampobj((tx-.72,ty+.02,zt),1.9,True,60); mark('lampara',(tx-.72,ty,zt+.1)); light('POINT',(tx-.3,ty-.35,zt+.55),e=22,col=(1,.74,.42),size=.12)
    p=who('jspeak',1.35,.65,-38,0,0,tunic='#e0d2b0',aba='#5a4a6a',belt='#4a2f1c',haircol='#8a8278',tone='#a8744c',hd=.95); mark('pablo',(1.35,.6,1.7)); light('AREA',(2.4,-1.0,4.0),(1.2,.7,1.3),70,(1,.88,.66),.7)
    for n,x,y,rz,k,kw in (('jread',-2.25,.65,48,4,dict(tunic='#c9b48c',aba='#4e5a3a',belt='#3a2416',haircol='#2a1a10',tone='#b07c52',hd=.6)),('womA',-3.15,.55,52,2,dict(tunic='#b8805a',veil='#d8c8a4')),('manC',-3.95,.95,54,7,dict(tunic='#e0d4b8',aba='#2f5a6a')),('sitblind',2.45,.1,-50,5,{}),('publican',3.05,.95,-50,9,dict(tunic='#d8ccb0',aba='#7a4a2a')),('womA',3.85,.6,-56,4,{}),('childsit',-1.75,-.1,40,1,{})): q=who(n,x,y,rz,.02 if 'sit' in n else 0,k,**kw); (scroll(q) if n=='jread' else None)
    # estante de rollos y vasijas de barro para guardarlos
    for zz in (1.2,1.85,2.5): box((-2.6,4.0,zz),(2.5,.4,.06),wd,.01); [lathe([(.001,-.19),(.036,-.19),(.036,.19),(.001,.19)],(0,0,0),pp,16).data.transform(Matrix.Translation((-3.7+.075*i+.12*(i//9),3.98,zz+.07+.065*(i%2)))@Matrix.Rotation(1.5708,4,'X')) for i in range(26) if (i*7+int(zz*10))%5]
    [box((x,4.0,1.9),(.08,.42,1.6),wd,.01) for x in (-3.85,-2.6,-1.35)]; [(jar(x,y,0,s_,c)) for x,y,s_,c in ((-4.7,1.9,1.15,'#a5633a'),(-5.2,1.3,1.0,'#8a6a4a'),(4.8,1.8,1.1,'#b8784a'))]; [lathe([(.001,-.2),(.03,-.2),(.03,.2),(.001,.2)],(-4.7+dx,1.9,1.12),pp,14) for dx in (-.04,.05)]; lampobj((.5,4.05,2.2),2.2,True,60); box((.5,4.08,2.15),(.5,.3,.07),wd,.01)
    if night: light('AREA',(2.6,3.0,3.0),(.6,.6,.6),60,(.72,.84,1),1.0); light('AREA',(-.3,-6.5,3.4),(0,.4,.9),220,(1,.74,.46),3)
    else: light('AREA',(2.6,3.2,2.9),(.2,.4,.6),300,(1,.92,.76),1.4); light('AREA',(-.3,-6.5,3.4),(0,.4,.9),270,(1,.86,.66),3)
    cam((0,-7.3,1.65),(0,0,1.36),41,8.0,6.3)
