D='/home/claude/b3/js/'; f='/home/claude/site/index.html'; s=open(f,encoding='utf-8').read()
import re
c=open(D+'pc.css',encoding='utf-8').read().strip()+'\n/*PCFIN*/\n'; j=open(D+'pc.js',encoding='utf-8').read()+'  /*PCJSFIN*/\n'
if '/*PCFIN*/' in s:
    s=re.sub(r'/\* PC: panel al costado.*?/\*PCFIN\*/\n',lambda m:c,s,flags=re.S); s=re.sub(r'  /\* PC: íconos en el menú.*?/\*PCJSFIN\*/\n',lambda m:j,s,flags=re.S)
else:
    i=s.index('#flP,#flV{display:none}'); e=s.index('</style>',i); s=s[:e].rstrip('\n')+'\n'+c+s[e:]
    a='  /* ---------- Buscador flotante (PC y tablet): Ctrl K ---------- */\n'; assert s.count(a)==1; s=s.replace(a,j+a)
open(f,'w',encoding='utf-8').write(s)
