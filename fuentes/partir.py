# partir.py: cada escena en su archivo site/esc/<k>.html (se baja solo al abrirla)
import json,os
E=json.loads(open('/home/claude/b3/escenas.js',encoding='utf-8').read()[len('window.ESCENAS='):].rstrip().rstrip(';')); D='/home/claude/site/esc/'; os.makedirs(D,exist_ok=True); n=0
for k,v in E.items():
    f=D+k+'.html'
    if not os.path.exists(f) or open(f,encoding='utf-8').read()!=v: open(f,'w',encoding='utf-8').write(v); n+=1
print('escenas',len(E),'cambiadas',n)
