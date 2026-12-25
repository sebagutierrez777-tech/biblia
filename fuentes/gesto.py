# gesto.py: gestos amplios en 3D para el que habla (mov2/<pose>.npz)
import sys;sys.path.insert(0,'/home/claude/b3')
from mov import *
import actor
_c=actor.ciclo
actor.ciclo=lambda *a,**k:_c(*a,**{**k,'out':'/home/claude/b3/mov2'})
def suma(f,g): return lambda P,ph,am:g(f(P,ph,am),ph,am)
G2={'orator':mk(.26,.44,turn=9,lean=3,two=.75,head=1.6),'jspeak':mk(.14,.44,turn=6,lean=2,two=.7,head=1.4),'raise':mk(.26,.26,head=1,lean=5,upL=.6,upR=.6,turn=3),'manC':mk(.30,.26,turn=6,two=.7,head=1.4),
'jreach':mk(.08,.24,head=1.1,turn=3),'jopen':mk(.24,.24,head=1.1,turn=3,two=.6),'sitspeak':mk(.10,.42,head=1.6,turn=5,two=.7),'pull':mk(.26,.26,head=1,spine=4.5,lean=3),'jbless':mk(.13,.13,head=.9,turn=2),'siembra':mk(.05,.52,head=1.3,turn=7,lean=3,dirR=(.3,-.6,.6)),
'dance':mk(.42,.36,head=1.8,lean=12,turn=12),'womalza':mk(.26,.26,head=1,lean=5,upL=.6,upR=.6,turn=3),'womda':mk(.08,.22,head=1.2,turn=3),'jpray':mk(.16,.16,head=.9,upL=.5,upR=.5,two=.4),'abrazo':mk(.08,.08,head=1.3,lean=5),'manB':mk(.10,.12,head=1.5,turn=3)}
if __name__=='__main__':
    for n in sys.argv[1:]:
        t=time.time()
        try: r=build(n,mov=G2[n],**C[n]); print('OK',n,round(time.time()-t),round(float(r),3),flush=True)
        except Exception:
            import traceback; traceback.print_exc(); print('BAD',n,flush=True)
