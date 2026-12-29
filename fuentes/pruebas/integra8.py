import json,re,shutil
g=[r['k'] for r in json.load(open('/tmp/qa.json'))]
for k in g:
    for e in('-d.mp4','-n.mp4','-d.webp','-n.webp'):
        for D in('/home/claude/site/img/esc/','/home/claude/biblia-escenas/public/img/esc/'): shutil.copy(f'/tmp/n8/{k}{e}',D)
f='/home/claude/site/sw.js'; s=open(f).read(); m=re.search(r'var RENUEVA = /\\/img\\/esc\\/\(([^)]*)\)',s); L=sorted(set(m[1].split('|'))|set(g)); open(f,'w').write(s[:m.start(1)]+'|'.join(L)+s[m.end(1):]); print(len(g),len(L))
