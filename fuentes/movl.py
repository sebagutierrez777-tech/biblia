from mov import *
from scipy.spatial import cKDTree
def lig(n):
    c=dict(C[n]); 
    for q in ('tunic','aba','veil','belt','chair'): c.pop(q,None)
    build(n,mov=M[n],tunic=False,belt=False,F2=42,**c)
    f=f'/home/claude/b3/mov/{n}.npz'; D=dict(np.load(f)); bpy.ops.wm.read_factory_settings(use_empty=True)
    with bpy.data.libraries.load(f'/home/claude/b3/lib/{n}.blend') as (a,b): b.collections=[n]
    col=b.collections[0]; bb=np.array([v.co for v in next(o for o in col.objects if '_body' in o.name).data.vertices],np.float32); D['body_b']=bb; X=D['body'].astype(np.float32); K=X.shape[0]; T=cKDTree(bb)
    for o in col.objects:
        k=o.name.split('.')[0][len(n)+1:]
        if k not in ('tunic','aba','veil'): continue
        P=np.array([v.co for v in o.data.vertices],np.float32); d,j=T.query(P,k=40); s=.05 if k!='veil' else .04; w=np.exp(-(d/(d[:,:1]+s))**2*1.6); w/=w.sum(1,keepdims=True); R=np.einsum('tnkc,nk->tnc',X[:,j],w)
        # suavizar por vecindad y retrasar la tela suelta respecto al cuerpo
        d2,j2=cKDTree(P).query(P,k=24); 
        for _ in range(3): R=R[:,j2].mean(2)
        far=np.clip((d[:,0]-.02)/.12,0,1); lag=far*2.2; F=np.fft.rfft(R,axis=0); fr=np.arange(F.shape[0]); F*=np.exp(-2j*np.pi*fr[:,None]*lag[None]/K)[...,None]; R=np.fft.irfft(F,K,axis=0)
        t=np.arange(K)[:,None]/K*2*np.pi; R[...,0]+=far*.007*np.sin(t+P[:,0]*9+P[:,2]*5); R[...,1]+=far*.006*np.sin(t+P[:,0]*7+1)
        D[k]=R.astype(np.float16); D[k+'_b']=P
    np.savez(f,**D)
for n in sys.argv[1:]:
    t=time.time()
    try: lig(n); print('OK',n,round(time.time()-t),flush=True)
    except Exception:
        import traceback; traceback.print_exc()
