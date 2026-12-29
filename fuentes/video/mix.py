import numpy as np, soundfile as sf, librosa, subprocess, sys
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; N=int(39.6*SR); rng=np.random.default_rng(3)
def F(x,lo=None,hi=None,o=2):
    if lo: x=sosfilt(butter(o,lo,'hp',fs=SR,output='sos'),x,axis=0)
    if hi: x=sosfilt(butter(o,hi,'lp',fs=SR,output='sos'),x,axis=0)
    return x
V0=[1.1,6.95,12.3,18.7,23.6,28.5,33.9]
m,_=sf.read('mus.wav'); m=np.vstack([m,np.zeros((max(0,N-len(m)),2))])[:N]; m/=abs(m).max()
t=np.arange(N)/SR
def voz(v):
    o=np.zeros(N)
    for i,s in enumerate(V0):
        a,sr=sf.read(f'voz/{v}_{i}.wav'); a=librosa.resample(a.astype('f4'),orig_sr=sr,target_sr=SR); a=F(a,75); a=a/np.sqrt((a[abs(a)>.02]**2).mean())*.13
        e=np.abs(a); k=np.exp(-1/(SR*.09)); env=np.zeros_like(e); y=0
        for j in range(len(e)): y=max(e[j],y*k); env[j]=y
        g=np.where(env>.22,(.22/np.maximum(env,1e-6))**.55,1); a=a*g; a=a+.22*F(a,3200)+.10*F(a,None,220)
        a[:480]*=np.linspace(0,1,480); a[-2400:]*=np.linspace(1,0,2400); j=int(s*SR); o[j:j+len(a)]+=a[:N-j]
    L=int(1.3*SR); ir=rng.normal(size=(L,2))*np.exp(-np.arange(L)/SR*5.2)[:,None]; ir=F(F(ir,250),5200); ir/=np.sqrt((ir**2).sum(0)); w=np.stack([fftconvolve(o,ir[:,c])[:N] for c in(0,1)],1)
    return o[:,None]+w*.10,o
def fx():
    z=np.zeros((N,2)); r=rng.normal(size=(N,2)); mar=F(r,90,900)*(.55+.45*np.sin(2*np.pi*t/4.2-1.2))[:,None]; mar*=np.interp(t,[0,1.2,3.2,5.4,6.8],[0,1,.9,.45,0])[:,None]; z+=mar*.16
    g,sr=sf.read('/tmp/son_q.wav'); g=g if g.ndim==2 else np.stack([g,g],1); g=librosa.resample(g.T.astype('f4'),orig_sr=sr,target_sr=SR).T; g/=abs(g).max(); a=int(11.35*SR); L=int(2.5*SR); s=g[SR:SR+L]*np.interp(np.arange(L)/SR,[0,.25,1.6,2.5],[0,1,.85,0])[:,None]; z[a:a+L]+=s*.42
    s2=F(rng.normal(size=(int(2.0*SR),2)),120,1100)*np.interp(np.arange(int(2*SR))/SR,[0,.4,1.3,2],[0,1,.8,0])[:,None]; a=int(13.1*SR); z[a:a+len(s2)]+=s2*.10
    for c in (6.6,18.15,23.1,28.05,33.0):
        L=int(.95*SR); u=np.arange(L)/L; n=rng.normal(size=(L,2)); w=F(n,400,3800)*(np.sin(np.pi*u**1.5)**2)[:,None]; pan=np.stack([1-u*.7,.3+u*.7],1); a=int((c-.55)*SR); z[a:a+L]+=w*pan*.045
    return z
E0=fx()
for v,o in (('em_alex','masc'),('ef_dora','fem')):
    w,d=voz(v); e=np.abs(d); b=int(.02*SR); e=np.convolve(e,np.ones(b)/b,'same')>.008; du=np.convolve(e.astype(float),np.hanning(int(.6*SR))/np.hanning(int(.6*SR)).sum(),'same'); g=1-.58*np.clip(du*1.3,0,1)
    x=m*.50*g[:,None]+E0*(1-.35*np.clip(du,0,1))[:,None]+w; x*=np.interp(t,[0,.4,38.4,39.55],[0,1,1,0])[:,None]
    sf.write('mz.wav',x/abs(x).max()*.9,SR)
    subprocess.run(f"ffmpeg -v error -y -i mz.wav -af loudnorm=I=-15:TP=-1.2:LRA=9 -ar 48000 au_{o}.wav",shell=True,check=True)
    vv=(w**2).mean(1)[e]; mm=((m*.5*g[:,None])**2).mean(1)[e]; print(o,'voz sobre música dB',round(10*np.log10(vv.mean()/mm.mean()),1))
