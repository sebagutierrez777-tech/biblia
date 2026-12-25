# fuentes.py: aloja las letras dentro de la app (sin Google Fonts). Una vez.
import re,glob,os,shutil
S='/home/claude/site/'; os.makedirs(S+'letra',exist_ok=True); F=lambda p:glob.glob(f'/tmp/f/x_{p}*/package')[0]
def css(pk,arch,fam,peso,filt=lambda b:True,ital=None):
    o=''
    for b in re.findall(r'@font-face\s*{(.*?)}',open(f'{F(pk)}/{arch}').read(),re.S):
        f=re.search(r'files/([\w.-]+\.woff2)',b)[1]
        if 'cyrillic' in f or 'vietnamese' in f or not filt(f): continue
        u=re.search(r'unicode-range:\s*([^;]+);',b)[1].strip(); it='italic' if '-italic' in f else 'normal'; shutil.copy(f'{F(pk)}/files/{f}',S+'letra/'+f); w=peso if isinstance(peso,str) else re.search(r'font-weight:\s*(\d+)',b)[1]
        o+=f'@font-face{{font-family:"{fam}";font-style:{it};font-weight:{w if it=="normal" or not ital else ital};font-display:swap;src:url(letra/{f}) format("woff2");unicode-range:{re.sub(r"\s+","",u)}}}'
    assert o,pk; return o
A=css('fontsource-variable-figtree','index.css','Figtree','400 700')+css('fontsource-variable-literata','standard.css','Literata','400 600')+css('fontsource-variable-literata','standard-italic.css','Literata','400')
B=''
for pk,fam,ws in (('fontsource-eb-garamond','EB Garamond',('400','600','400-italic')),('fontsource-merriweather','Merriweather',('400','700','400-italic')),('fontsource-lora','Lora',('400','600','400-italic')),('fontsource-atkinson','Atkinson Hyperlegible',('400','700','400-italic'))):
    for w in ws: B+=css(pk,w+'.css',fam,None)
p=S+'index.html'; s=open(p,encoding='utf-8').read()
s=re.sub(r'<link rel="preconnect" href="https://fonts\.g[^>]*>\n?','',s); s,n=re.subn(r'<link href="https://fonts\.googleapis[^\n]*\n','<link rel="preload" href="letra/figtree-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>\n<style>/* Letras dentro de la app: Figtree y Literata (licencia OFL) */\n'+A+'</style>\n',s,1); assert n==1
s,n=re.subn(r'<noscript><link href="https://fonts\.googleapis[^\n]*\n','',s,1); assert n==1
a=s.index('    var fam = FONTS.filter('); b=s.index('document.head.appendChild(l);',a)+len('document.head.appendChild(l);'); s=s[:a]+'var l = document.createElement("link"); l.rel = "stylesheet"; l.href = "letra/otras.css"; document.head.appendChild(l);'+s[b:]
open(S+'letra/otras.css','w').write(B.replace('url(letra/','url(')); print('fonts.g' in s, [m[:80] for m in re.findall(r'.{30}fonts\.g.{40}',s)]); open(p,'w',encoding='utf-8').write(s)
q=S+'sw.js'; t=open(q).read()
a=t.index('  if (url.hostname === "fonts.googleapis.com"'); b=t.index('  }\n',a)+4; t=t[:a]+t[b:]
t=t.replace('url.pathname.indexOf("/img/") >= 0 ||','url.pathname.indexOf("/img/") >= 0 || url.pathname.indexOf("/letra/") >= 0 ||').replace('var FONTS = "biblia-fonts-v1";\n','').replace('var keep = [SHELL, DATA, FONTS, ','var keep = [SHELL, DATA, '); assert 'FONTS' not in t; open(q,'w').write(t)
