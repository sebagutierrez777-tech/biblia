# gesto3.py nombre[:L|R] … : movimiento largo (9,6 s, 48 poses) sin repetición evidente -> mov3/<pose>[_L|_R].npz
# el que habla cambia de gesto y descansa; el que escucha mira hacia el que habla, asiente, cambia el peso y mueve una mano
import sys;sys.path.insert(0,'/home/claude/b3')
from mov import *
import actor,os
import inspect
exec(inspect.getsource(actor.ciclo).replace('mean=A.mean(0)','mean=base[k]').replace('def ciclo','def ciclo3'),actor.__dict__)   # sin restar el promedio: así se puede salir de la pose base
_c=actor.ciclo3
actor.ciclo=lambda *a,**k:_c(*a,**{**k,'out':'/home/claude/b3/mov3','T':192})
def bu(ph,a,b,s=.07):
    """0→1→0 entre a y b, suave y periódico"""
    def e(x): x=min(1,max(0,x)); return x*x*(3-2*x)
    r=0
    for d in(-1,0,1): p=ph+d; r+=e((p-a+s)/(2*s))*(1-e((p-b+s)/(2*s)))
    return min(1,r)
def largo(P,ph,am,habla,lado=0):
    w=2*pi*ph; Q=copy.deepcopy(P); A=Q['aim']; R=Q['rot']
    def brazo(s,d,q,up=.4):
        k=1 if s=='L' else -1
        for b,c in ((f'lowerarm01.{s}',1),(f'lowerarm02.{s}',1),(f'wrist.{s}',1.3),(f'upperarm01.{s}',up),(f'upperarm02.{s}',up)): A[b]=tuple(Vector(A[b]).normalized()+Vector((d[0]*k,d[1],d[2]))*q*c*am)
    if habla:
        a,b,c=bu(ph,.06,.34),bu(ph,.42,.66),bu(ph,.72,.90)
        g=.26*sin(6*w); brazo('R',(.45,-.10,.55),habla*(a*(.75+g)+c*.45)); brazo('L',(.40,-.10,.50),habla*(b*(.70+.2*sin(5*w+1))+a*.18)); brazo('R',(.40,-.1,.45),habla*b*(.45+.15*sin(5*w)))
        hz=14*(a-.9*b)+3*sin(3*w+.5); hx=4*sin(4*w)*(a+b+.3)-3*c; tz=7*(a-b); lx=2.2*(b-a)+.8*sin(w); sx=1.6*(a+b)
    else:
        m=bu(ph,.05,.60,.08); f=bu(ph,.70,.88,.06)       # mira al que habla; luego vuelve la vista
        hz=lado*(20*m-6*f)+1.6*sin(3*w+1); hx=5.5*(bu(ph,.20,.27,.03)+bu(ph,.31,.38,.03)+.7*bu(ph,.50,.57,.03))+3*f; tz=lado*5*m; lx=1.8*(bu(ph,.45,.95,.10)*2-1); sx=.7*sin(2*w)
        if P.get('_n')=='manC':     # brazos que bajan, manos juntas y un gesto corto
            ju,ab=bu(ph,.02,.50,.08),bu(ph,.62,.80,.07); ca=max(0,1-ju-ab)
            for s_,k in(('L',1),('R',-1)):
                for b,h_,j_ in((f'upperarm01.{s_}',(.12*k,-.02,-1),(.20*k,-.22,-1)),(f'upperarm02.{s_}',(.12*k,-.02,-1),(.20*k,-.22,-1)),(f'lowerarm01.{s_}',(.06*k,-.28,-.95),(-.62*k,-.70,-.12)),(f'lowerarm02.{s_}',(.06*k,-.28,-.95),(-.62*k,-.70,-.12)),(f'wrist.{s_}',(-.02*k,-.22,-.97),(-.75*k,-.55,-.20))):
                    v=Vector(A[b]).normalized(); t_=Vector(h_).normalized()*ca+Vector(j_).normalized()*ju+v*(ab*.8 if (s_=='L')==(lado>0) else 0)+(Vector(h_).normalized()*ab if (s_=='L')!=(lado>0) else Vector((0,0,0))); A[b]=tuple(v*(1-am)+t_.normalized()*am)
        else: mano_=bu(ph,.56,.84,.07); brazo('L' if lado>0 else 'R',(-.30,-.25,.75),.34*mano_,.3); brazo('R' if lado>0 else 'L',(.1,0,.2),.10*sin(w),.3)
    for i,b in enumerate(('spine05','spine04','spine03','spine02','spine01')): R[b]=R[b]+[((1,0,0),(.45*sin(4*w)+sx/3)*am),((0,1,0),lx/5*am),((0,0,1),tz/5*am)]
    for b,q in (('neck01',.3),('neck02',.3),('head',.4)): R[b]=R[b]+[((1,0,0),hx*q*am),((0,0,1),hz*q*am)]
    return Q
HA={'orator':.95,'jspeak':1.,'sitspeak':.8,'raise':.45,'jopen':.6,'jreach':.6,'jbless':.4,'womalza':.45,'womda':.5,'jpray':.3,'abrazo':.3,'pull':.5}
if __name__=='__main__':
    for z in sys.argv[1:]:
        n,_,l=z.partition(':'); t=time.time(); la={'L':1,'R':-1}.get(l,0)
        try:
            r=build(n,mov=lambda P,ph,am:largo(P,ph,am,0 if l else HA.get(n,.6),la),**{**C[n],'pose':{**C[n]['pose'],'_n':n}}); l and os.replace(f'mov3/{n}.npz',f'mov3/{n}_{l}.npz'); print('OK',z,round(time.time()-t),round(float(r),3),flush=True)
        except Exception:
            import traceback; traceback.print_exc(); print('BAD',z,flush=True)
