# tapag.py i n : como tapa.py pero para las escenas por capítulo (guion.py), solo las ya bajadas
import sys,json,os,glob,time
sys.path.insert(0,'/home/claude/b3')
import guion as Z
from guion import *
import zlib as _z
L=[k for k in sorted(G) if _z.crc32(k.encode())%int(sys.argv[2])==int(sys.argv[1])]; t0=time.time()
for k in L:
    for m in 'dn':
        if not os.path.exists(f'fin/{k}.{m}.a') or time.time()-t0>float(sys.argv[3]): continue
        f=f'out/{k}_{m}.json'
        if not os.path.exists(f) or os.path.exists(f'fin/{k}.{m}.t'): continue
        j=json.load(open(f))
        if not j.get('fuego'): open(f'fin/{k}.{m}.t','w'); continue
        try:
            getattr(Z,k)(m=='n'); s=S(); vl=bpy.context.view_layer; vl.update(); dg=bpy.context.evaluated_depsgraph_get(); c=s.camera.matrix_world.translation.copy(); A=MK['fuego']; B=MK['fh']
            if len(A)!=len(j['fuego']): print('DISTINTO',k,m,len(A),len(j['fuego']),flush=True); continue
            keep=[]
            for a,b in zip(A,B):
                a=Vector(a);b=Vector(b); n=0;T=0
                for t in (.45,.75):
                    for dx in (-.05,.05):
                        p=a.lerp(b,t)+Vector((dx,0,0)); d=p-c; T+=1; h=s.ray_cast(dg,c,d.normalized(),distance=d.length-.22); n+=bool(h[0])
                keep.append(n<T/2)
            if not all(keep):
                if not os.path.exists(f+'.o'): json.dump(j,open(f+'.o','w'))
                for q in ('fuego','fh'): j[q]=[x for x,y in zip(j[q],keep) if y]
                json.dump(j,open(f,'w')); print('QUITA',k,m,keep.count(False),'de',len(keep),flush=True)
            open(f'fin/{k}.{m}.t','w')
        except Exception as e: print('MAL',k,m,repr(e)[:120],flush=True)
print('LISTO')
