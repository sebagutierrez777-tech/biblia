# segm.py: tramos seguidos de versículos con la escena que se ve en cada uno → /tmp/segm.txt
import json,re
u=json.load(open('/tmp/aud.json'))['uso']; S='/home/claude/site/'; MB=[b[0] for b in json.load(open(S+'meta.json'))['books']]
E=json.loads(open('escenas.js').read()[len('window.ESCENAS='):].rstrip().rstrip(';')); alt=lambda k:(re.search('aria-label="([^"]*)"',E[k]) or [0,''])[1]
V=sorted((*map(tuple,[v]),k) for k,L in u.items() for v in L); o=[];
for v,k in V:
    if o and o[-1][3]==k and o[-1][0]==v[0] and (v[1],v[2]) in((o[-1][2][0],o[-1][2][1]+1),(o[-1][2][0]+1,1)): o[-1][2]=(v[1],v[2])
    else: o.append([v[0],(v[1],v[2]),(v[1],v[2]),k])
AB=['Gn','Ex','Lv','Nm','Dt','Jos','Jue','Rt','1S','2S','1R','2R','1Cr','2Cr','Esd','Neh','Est','Job','Sal','Pr','Ec','Cnt','Is','Jer','Lm','Ez','Dn','Os','Jl','Am','Abd','Jon','Mi','Nah','Hab','Sof','Hag','Zac','Mal','Mt','Mr','Lc','Jn','Hch','Ro','1Co','2Co','Ga','Ef','Fil','Col','1Ts','2Ts','1Ti','2Ti','Tit','Flm','He','Stg','1P','2P','1Jn','2Jn','3Jn','Jud','Ap']
with open('/tmp/segm.txt','w') as f:
    for b,a,z,k in o: f.write(f"{AB[b]} {a[0]}:{a[1]}-{'' if z[0]==a[0] else str(z[0])+':'}{z[1]} {alt(k)[:62]}\n")
print(len(o))
