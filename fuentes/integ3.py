import sys,json,importlib,shutil,os
import g3
mod=importlib.import_module(sys.argv[1]); SITE='/home/claude/site/'
ix=open(SITE+'index.html',encoding='utf-8').read(); os.makedirs(SITE+'img/esc',exist_ok=True)
import re
fE='/home/claude/b3/escenas.js'; ES=json.loads(open(fE,encoding='utf-8').read()[len('window.ESCENAS='):].rstrip().rstrip(';')); ks=list(mod.S3); al={k:('pan3d' if k=='pan' else k) for k in ks}
for k in ks: ES[al[k]]=mod.S3[k]
open(fE,'w',encoding='utf-8').write('window.ESCENAS={\n'+',\n'.join(json.dumps(k)+':'+json.dumps(v,ensure_ascii=False) for k,v in ES.items())+'\n};\n')
mk='@media (prefers-reduced-motion:reduce){.es-rl *{animation:none!important}}'
a='/*3D*/'; full=a+'.esc-esp{display:block;aspect-ratio:2.5;border-radius:12px;background:color-mix(in srgb,var(--muted) 14%,transparent);animation:escEsp 1.4s ease-in-out infinite}@keyframes escEsp{50%{opacity:.45}}'+g3.CSS3D+'@media (prefers-reduced-motion:reduce){.es-3d .e3-m,.es-3d *{animation:none!important}}'+a
if a in ix: p=ix.index(a); q=ix.index(a,p+3)+len(a); ix=ix[:p]+full+ix[q:]
else: assert mk in ix; ix=ix.replace(mk,full+mk,1)
j='/*3DJS*/'
if j in ix: p=ix.index(j); q=ix.index(j,p+3)+len(j); ix=ix[:p]+g3.JS3D+ix[q:]
else:
    p=ix.rindex('</body>'); ix=ix[:p]+'<script>'+g3.JS3D+'</script>\n'+ix[p:]
open(SITE+'index.html','w',encoding='utf-8').write(ix)
for k in ks:
    for x in 'dn':
        for e in ('webp','mp4'): shutil.copy(f'web/img/esc/{k}-{x}.{e}',SITE+'img/esc/')
for (b,k),(sc,dl) in mod.MAP.items():
    fp=f'{SITE}estudio/{b}.json'; raw=open(fp,encoding='utf-8').read(); d=json.loads(raw); l=d['per'][k]['l']; l['i']=al.get(sc,sc)
    if dl: l['dl']=dl
    elif dl==[]: l.pop('dl',None)
    open(fp,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,separators=(',',':')) if '\n' not in raw[:400] else json.dumps(d,ensure_ascii=False,indent=1))
print('ok',len(ks))
