import json,subprocess,collections,os
r=lambda *a:subprocess.run(a,capture_output=True,text=True).stdout
P=json.load(open('/tmp/pend.json')); M={l.split('\t')[1].split('/')[-1]:l.split()[2] for l in r('git','-C','/home/claude/biblia-escenas','ls-tree','-r','HEAD','public/img/esc').splitlines()}
NO={'genes18v22c','hecho13v44c','hecho22v1c','hecho5v12c','exodo4v27c','exodo14c','exodo14v15c','mateo27v27c','hecho10v1c','hecho19v23c','mateo16v21c','juece6v33c','2samu4c','danie10c','exodo4c','hecho21v1c'}
os.chdir('/home/claude/site'); B=collections.defaultdict(list); R=[]
for k,v in P.items():
    f=k+'-d.mp4'
    if k in NO or len(v)<4 or M.get(f)==r('git','rev-parse',f'{v[f][0]}:{v[f][1]}').strip(): continue
    R.append(k); [B[b].append(p) for b,p in v.values()]
for b,ps in B.items(): subprocess.run(['tar','x','-C','/tmp/n8','--transform','s,.*/,,'],input=subprocess.run(['git','archive',b]+ps,capture_output=True).stdout)
print('por revisar',len(R))
