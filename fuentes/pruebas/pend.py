import subprocess,re,json,os
os.chdir('/home/claude/site')
r=lambda *a:subprocess.run(a,capture_output=True,text=True).stdout
main={l.split('\t')[1].split('/')[-1]:l.split()[2] for l in r('git','ls-tree','-r','HEAD','img/esc').splitlines()}
sw=open('sw.js').read(); st=lambda f:re.sub(r'[-_][dn]\.\w+$|\.\w+$','',f)
allv={};last={}
for b in r('git','for-each-ref','--sort=committerdate','--format=%(refname:short)','refs/remotes/origin/salida-n*').split():
    for l in r('git','ls-tree','-r',b).splitlines():
        f=l.split('\t')[1].split('/')[-1]; h=l.split()[2]
        if f.endswith(('.mp4','.webp')): allv.setdefault(f,[]).append((h,b)); last[f]=(h,b,l.split('\t')[1])
P={}
for f,(h,b,p) in last.items():
    if not any(main.get(f)==x for x,_ in allv[f]): P.setdefault(st(f),{})[f]=(b,p)
from collections import Counter
print('nunca integradas',len(P),Counter(list(v.values())[0][0].split('-')[1] for v in P.values()),Counter(len(v) for v in P.values()))
print('en RENUEVA', sum(1 for k in P if re.search(r'\b'+k+r'\b',sw)))
print('repetidas por otra corrida',sum(1 for f,(h,b,p) in last.items() if f.endswith('-d.mp4') and main.get(f)!=h and st(f) not in P))
json.dump(P,open('/tmp/pend.json','w'))
