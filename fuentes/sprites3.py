import sys; sys.path.insert(0,'/home/claude/b3')
import sprites as Q
from sprites import *
from sprites2 import pez_
import guion as GU, sc22 as S22
def anillo(z,rx,ry,r,m): tubo3([(rx*math.cos(a),ry*math.sin(a),z) for a in np.linspace(0,6.2832,72)],lambda t:r,m,10,'an')
def corr(p,c): return lambda:who(p,0,0,90,.05,3 if c=='a' else 1,tunic='#2f5f9a' if c=='a' else '#b0382a',belt='#d8b45c',haircol='#2a1a10' if c=='a' else '#1a100a',tone='#b07c52' if c=='a' else '#9a6843',hd=.7)
MA=lambda:simple('#fff4d8',.55)
def mana1(): [boulder((x,y,z),(r,r,r*.86),MA(),i,i,5,.12) for i,(x,y,z,r) in enumerate(((-.30,0,.20,.21),(.02,-.10,.22,.23),(.34,.0,.20,.21),(-.14,.06,.50,.21),(.20,.05,.50,.20),(.03,.02,.74,.18),(-.52,-.12,.12,.13),(.56,-.10,.12,.13)))]
def gusano():
    m=simple('#a39a62',.8); [boulder((x,y,z),(r,r*.9,r*.6),m,i,i,5,.5) for i,(x,y,z,r) in enumerate(((0,0,.30,.36),(-.34,-.06,.2,.24),(.34,-.04,.2,.24)))]
    w=simple('#d98a86',.4); [tubo3([(x+.05*math.sin(t*9+k),-.34-.02*k,z+.20*t) for t in np.linspace(0,1,14)],lambda t:.034,w,10,'w') for k,(x,z) in enumerate(((-.2,.28),(.12,.40),(.32,.20)))]
def canasto(ll):
    def f():
        m=ashlar('#9a743c',.11,.045,.008,.35,var=.35); lathe([(.001,0),(.50,0),(.62,.10),(.74,.52),(.78,.56),(.74,.60),(.69,.54),(.56,.10),(.001,.06)],(0,0,0),m,72); br=simple('#6a4a22',.7); anillo(.57,.76,.76,.045,br); anillo(.05,.53,.53,.035,br); tubo3([(.76*math.cos(a),0,.57+.62*math.sin(a)) for a in np.linspace(0,3.1416,40)],lambda t:.035,br,10,'asa')
        if ll:
            r=np.random.RandomState(4); g=MA()
            for i in range(70 if ll>1 else 34): a=r.uniform(0,6.28); q=.60*r.rand()**.5; boulder((q*math.cos(a),q*math.sin(a),(.50 if ll>1 else .42)+.20*(1-(q/.62)**2)*(1 if ll>1 else .5)),(.12,.11,.08),g,i%7,i,4,.35)
    return f
def redp():
    rm=simple('#d8bd86',.8); R=(1.25,.80,.62); C=lambda u,v:(R[0]*math.cos(v)*math.cos(u),R[1]*math.cos(v)*math.sin(u),.62+R[2]*math.sin(v))
    for k in range(22):
        for s in (-1,1): tubo3([C(6.283*k/22+s*t*2.2,-1.2+2.4*t) for t in np.linspace(0,1,40)],lambda t:.017,rm,6,'n')
    anillo(.62,1.27,.82,.035,simple('#b98f4e',.7))
    r=np.random.RandomState(6); cs=('#b8dcea','#eef4f6','#8fc4b8','#f0cf7a')
    for i in range(34):
        b=set(bpy.data.objects); pez_(cs[i%4],'#6f95a4'); nv=[o for o in bpy.data.objects if o not in b]; u=r.uniform(0,6.28); q=.86*r.rand()**.5
        M=Matrix.Translation((R[0]*q*.72*math.cos(u),R[1]*q*.72*math.sin(u),.52+.36*(1-q*q)))@Matrix.Rotation(r.uniform(0,6.28),4,'Z')@Matrix.Rotation(r.uniform(-.4,.4),4,'X')@Matrix.Scale(.62,4)@Matrix.Translation((0,0,-.5))
        for o in nv:
            if o.type=='MESH': o.data.transform(M)
            else: o.matrix_world=M@o.matrix_world
def bocina(c):
    def f():
        m=rock(c,'#f0dcb0',5,.12) if False else simple(c,.32); pts=[(-1.05+2.1*t,0,.30+.95*t**2.6) for t in np.linspace(0,1,40)]; tubo3(pts,lambda t:.05+.20*t**1.5,m,28,'h'); d=simple('#3a2210',.9); aro((-1.0,0,.30),.055,.02,simple('#8a6a30',.5),'x')
        for t in (.25,.42,.60): x=-1.05+2.1*t; aro((x,0,.30+.95*t**2.6),.06+.20*t**1.5,.018,simple('#e6c878',.3,.8),'x')
        o=lathe([(.001,0),(.235,0),(.25,.03),(.20,.05),(.001,-.02)],(0,0,0),d,28); a=Vector(pts[-1])-Vector(pts[-2]); o.data.transform(Matrix.Translation(Vector(pts[-1])-a.normalized()*.02)@a.to_track_quat('Z','Y').to_matrix().to_4x4())
    return f
def codorniz(): GU.paloma((0,0,.55),1.0,-90,.6)
def barcaf(q):
    def f():
        barca(0,0,178 if q else 4,.62,False,0,vela=False); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.type in('MESH','CURVE') and max((o.matrix_world@Vector(c)).z for c in o.bound_box)>2.6]; zc=.62*1.09
        for x,y,k,a in ((-.95,.25,3,-6),(.15,.15,6,4),(1.1,.3,1,8)): who('pull',x,y,180+a,zc*.98,k,.98,tunic=('#d8c8a0','#a8794a','#c9b48c')[k%3] if not q else ('#e2d6b8','#8c7355','#b8a27c')[k%3],belt='#2f5f9a' if not q else '#b0382a')
    return f
def estadio(night=False):
    src=S22.carrera3; import inspect; t=inspect.getsource(src); t=t.replace("who('run'","(lambda *a,**k:None)('run'").replace("mark('corredor'","(lambda *a:None)('c'")
    i=t.index('    # juez con la corona'); j=t.index("    mark('polvo'"); t=t[:i]+t[j:]; g=dict(S22.__dict__); t=t.replace("(ax,.4,.04)","(60,.4,.04)").replace("(ax,y,0),mb,20","(60,y,0),mb,20").replace('range(30)','range(46)').replace('-7+14*r.random()','-9+18*r.random()'); exec(t,g); g['carrera3'](night)
    s=S(); s.render.resolution_x=1500; s.render.resolution_y=640; cam((0,-9.2,1.7),(0,0,2.05),33,9.6,9); s.cycles.samples=44; render(O+'estadio.png'); print('OK estadio',flush=True)
A3={**{f'co_{c}{i}':(corr(p,c),460,440,.86,6.6,1.0,104) for c in 'ab' for i,p in enumerate(('run','corre2','corre3','corre4','correj'))},
 'mana':(mana1,300,260,.42,3.4,1.0,70),'manam':(gusano,300,260,.30,3.4,1.0,70),'canasto0':(canasto(0),420,340,.32,4.4,1.7,68),'canasto1':(canasto(1),420,340,.36,4.4,1.7,68),'canasto2':(canasto(2),420,340,.38,4.4,1.7,68),
 'barcaf0':(barcaf(0),760,560,1.25,13.5,6.8,63),'barcaf1':(barcaf(1),760,560,1.25,13.5,6.8,63),'redp':(redp,600,440,.6,6.0,5.0,72),'codorniz':(codorniz,360,300,.55,4.2,.9,56),**{f'boc{i}':(bocina(c),400,280,.72,5.0,.95,62) for i,c in enumerate(('#d8b888','#b8733a','#7a4a2a','#e8dcc0'))}}
if __name__=='__main__':
    for a in sys.argv[1:]:
        try:
            if a=='estadio': estadio()
            else: f,w,h,cy,D,ch,fo=A3[a]; sprite(a,f,w,h,cy,D,ch,fo)
        except Exception:
            import traceback; traceback.print_exc()
