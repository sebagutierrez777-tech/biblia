import struct,subprocess
B=3.3; TPB=480; us=int(B/4*1e6)
ev=[]
def n(ch,t,d,p,v): ev.append((t,1,ch,p,v)); ev.append((t+d,0,ch,p,0))
def cc(ch,t,c,v): ev.append((t,2,ch,c,int(v)))
prog=[(0,1),(3,2),(4,3),(4,4),(5,5),(6,6),(7,7),(5,8),(6,9),(8,10),(0,11),(0,12)]
CH=[('D',38,[62,66,69]),('A/C#',37,[61,64,69]),('Bm',35,[62,66,71]),('G',43,[62,67,71]),('D/F#',42,[62,66,69]),('Em',40,[59,64,67]),('G',43,[62,67,71]),('D/F#',42,[62,66,69]),('G',43,[62,67,71]),('A',45,[61,64,69]),('D',38,[62,66,69,74]),('D',38,[62,66,69,74])]
VOL=[.35,.42,.55,.62,.78,.85,.7,.72,.78,.95,1,.8]
for c,pr in ((0,0),(1,48),(2,52),(3,42),(4,46),(5,47),(6,14),(7,49)): ev.append((0,3,c,pr,0)); cc(c,0,91,75 if c else 60); 
for i,((nm,b,t),v) in enumerate(zip(CH,VOL)):
    T=i*B; e=B/8
    # piano arpegio
    ar=[b,b+12,t[0],t[1],t[2],t[1],t[0]+12,t[2]]
    if i<11:
        for k,p in enumerate(ar): n(0,T+k*e,e*2.4,p+ (0 if k else 0),int(38+44*v+(8 if k==0 else 0)))
    else: n(0,T,3.2,50,60); n(0,T+.12,3,62,56); n(0,T+.24,3,69,56); n(0,T+.36,2.9,74,60)
    # melodía piano agudo
    # cuerdas
    if i>=1:
        for p in t: n(1,T-.05 if i else 0,B+.15,p,int(40+48*v)); 
        n(1,T,B+.1,b+12,int(38+45*v)); n(3,T,B+.05,b if b>=36 else b+12,int(45+50*v))
    if i>=4:
        for p in t: n(7,T,B+.2,p+(12 if i>=9 else 0),int(30+42*v))
    if i>=4 and i!=6:
        for p in t[:3]: n(2,T,B+.1,p,int(28+48*v))
M=[(3.3*1+.0,78,1.6),(3.3*1.5,76,1.6),(6.6,74,2.4),(9.08,73,.8),(9.9,74,1.6),(11.55,78,1.6),(13.2,81,2.4),(15.68,79,.8),(16.5,79,1.6),(18.15,76,1.6),(19.8,74,2.4),(22.3,76,.8),(23.1,78,1.6),(24.75,81,1.6),(26.4,83,2.4),(28.9,81,.8),(29.7,81,1.6),(31.35,85,1.6),(33.0,86,4.8)]
for t,p,d in M: n(1,t,d,p,int(58+34*min(1,t/30))); 
for t,p,d in M[4:]: n(0,t,d,p,int(46+30*min(1,t/30)))
# timbal y arpa hacia el final
for k in range(26): n(5,31.35+k*.0635,.1,45,int(22+k*3.1))
n(5,33.0,2,38,112); n(5,13.2,1.6,38,70); n(5,11.55,1.4,45,55)
for k,p in enumerate([50,54,57,62,66,69,74,78,81,86,90,93]): n(4,32.45+k*.05,2.5,p,52+k*2)
for k,p in enumerate([62,66,69,74,78,81,86]): n(4,6.1+k*.07,2,p,40)
for t,p in ((33.0,86),(33.8,90),(34.65,93),(36.3,98)): n(6,t,3,p,46)
ev.sort(key=lambda e:(e[0],e[1]!=0))
def vl(x):
    o=[x&127]; x>>=7
    while x: o.append(x&127|128); x>>=7
    return bytes(o[::-1])
d=b'\0\xff\x51\x03'+us.to_bytes(3,'big'); last=0
for t,k,c,a,v in ev:
    if c>=9: c+=1
    tk=max(0,round(t/(us/1e6)*TPB)); d+=vl(max(0,tk-last)); last=max(last,tk)
    d+=bytes([0x90|c,a,max(1,min(127,v))]) if k==1 else bytes([0x80|c,a,0]) if k==0 else bytes([0xb0|c,a,v]) if k==2 else bytes([0xc0|c,a])
d+=b'\0\xff\x2f\0'
open('mus.mid','wb').write(b'MThd'+struct.pack('>IHHH',6,0,1,TPB)+b'MTrk'+struct.pack('>I',len(d))+d)
subprocess.run('fluidsynth -ni -g .55 -r 48000 -o synth.reverb.active=1 -o synth.reverb.room-size=.8 -o synth.reverb.level=.7 -o synth.reverb.width=1 -o synth.reverb.damp=.3 -F mus.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 mus.mid',shell=True,check=True,stdout=subprocess.DEVNULL)
