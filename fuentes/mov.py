import sys;sys.path.insert(0,'/home/claude/b3')
from cast import *
import copy,time
from math import sin,cos,pi
def mk(armL=0,armR=0,head=1,spine=1,lean=0,turn=0,nod=1,two=.5,dirL=(0,.3,1),dirR=(0,.3,1),upL=.35,upR=.35):
    def f(P,ph,am):
        w=2*pi*ph; Q=copy.deepcopy(P); A=Q['aim']; R=Q['rot']
        for s,a,d,u in (('L',armL,dirL,upL),('R',armR,dirR,upR)):
            if not a: continue
            o=.9 if s=='L' else 0; g=(sin(w+o)+two*sin(2*w+1.1+o))*a*am; g2=(cos(w+o)*.6+two*sin(3*w+.4)*.35)*a*am; k=1 if s=='L' else -1
            for b,c in ((f'lowerarm01.{s}',1),(f'lowerarm02.{s}',1),(f'wrist.{s}',1.35),(f'upperarm01.{s}',u),(f'upperarm02.{s}',u)):
                v=Vector(A[b]).normalized(); A[b]=tuple(v+Vector((d[0]*k*g*c+g2*c*k*.8,d[1]*g*c,d[2]*g*c)))
        for i,b in enumerate(('spine05','spine04','spine03','spine02','spine01')):
            R[b]=R[b]+[((1,0,0),spine*.45*sin(w)*am),((0,1,0),lean/5*sin(w+.5)*am),((0,0,1),turn/5*sin(w-.4)*am)]
        for b in ('neck01','neck02','head'): R[b]=R[b]+[((1,0,0),nod*(1.5*sin(2*w+.6)+.9*sin(w))*am),((0,0,1),head*(2.6*sin(w+.9)+.7*sin(3*w))*am)]
        return Q
    return f
M={'guerrero':mk(0,.05,head=1.4),'david':mk(.06,.05,head=.8,lean=2),'cruz':mk(0,0,head=.45,nod=1.0,spine=.9),'debora':mk(0,.09,head=1.1,turn=2),'jspeak':mk(0,.20,turn=3),'jpray':mk(.09,.09,head=.5,upL=.5,upR=.5),'jreach':mk(0,.10,head=.6),'orator':mk(.13,.20,turn=5,lean=2),'manA':mk(0,0,head=1.5),'manB':mk(.05,.05,head=1.2),'manC':mk(.12,.10,turn=3),
'womA':mk(.03,.03,head=1.3),'lampA':mk(0,0,head=1.3),'lampB':mk(0,0,head=1.3),'womsleep':mk(0,0,head=.4,nod=1.2,spine=1.6),'kneelpray':mk(.04,.04,head=.7),'bow':mk(0,0,head=.4,spine=2.6),'bowup':mk(.10,.10,head=1),'sitblind':mk(.05,.09,head=1.2),
'recline':mk(0,.16,head=1.2),'pharisee':mk(.08,.08,head=.7,upL=.5,upR=.5),'publican':mk(0,.07,head=.5,dirR=(.2,-.5,.3)),'moses':mk(.05,0,head=.7),'abram':mk(0,.10,head=.7,turn=2),'job':mk(.09,.12,head=.8,lean=2),'jose':mk(.12,.14,head=1,turn=3),
'reader':mk(0,0,head=1.2,nod=1.3),'jread':mk(0,0,head=1.3,nod=1.3),'jbless':mk(.03,.03,head=.5),'dance':mk(.24,.20,head=1.5,lean=9,turn=7),'raise':mk(.13,.13,head=.7,lean=3,upL=.6,upR=.6),'sitting':mk(.03,.03,head=1.6),'sitspeak':mk(0,.20,head=1.2,turn=2),
'womsit':mk(.02,.02,head=1.6),'childA':mk(.13,.13,head=1.3,lean=3),'childB':mk(0,.12,head=1.5,lean=3),'childsit':mk(.06,.06,head=1.6,lean=2),'womkneel':mk(.04,.04,head=.8),'walk':mk(0,0,head=1.4,turn=1),'jopen':mk(.08,.08,head=.7,turn=1.5),'siembra':mk(.03,.30,head=1,turn=3,lean=2,dirR=(.3,-.6,.6)),'caido':mk(.03,.16,head=1.3),'abrazo':mk(.05,.05,head=.8,lean=2),'trompa':mk(.03,.03,head=.7,spine=1.6,lean=2),'sitking':mk(.03,.05,head=1.4),'sitraise':mk(.05,.05,head=.8,upL=.6,upR=.6),'sleep':mk(0,0,head=.3,nod=1.2,spine=1.8),'jwash':mk(.09,.10,head=.6,two=.3,dirL=(.3,.8,.2),dirR=(-.3,.8,.2)),'jfold':mk(.02,.02,head=.5),'jride':mk(.02,.10,head=1.2,lean=2),'pull':mk(.10,.10,head=.7,spine=2.4,lean=2)}
M['womkneelb']=M['womkneel']
M['run']=mk(.12,.12,head=.6,lean=2,turn=5); M['sitharp']=mk(.07,.16,head=1.3,turn=2,lean=2); M['sitwrite']=mk(.02,.13,head=.7,two=.9,dirR=(1,.1,.2))
M['womda']=M['jreach'];M['womabraza']=M['abrazo'];M['womalza']=M['raise']
if __name__=='__main__':
    for n in sys.argv[1:]:
        t=time.time()
        try: r=build(n,mov=M[n],**C[n]); print('OK',n,round(time.time()-t),round(float(r),3),flush=True)
        except Exception: 
            import traceback; traceback.print_exc(); print('BAD',n,flush=True)
