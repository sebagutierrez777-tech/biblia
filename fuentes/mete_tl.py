# convierte «@b c:v título ; …» en líneas de titulos_lectura.txt y avisa si falta o sobra algún pasaje
import sys,json,re
P=json.load(open('/home/claude/site/pasajes.json'))['p']; o=open('titulos_lectura.txt',encoding='utf-8').read().rstrip('\n')
for l in open(sys.argv[1],encoding='utf-8'):
    m=re.match(r'@(\d+) (.+)',l.strip()); 
    if not m: continue
    b=int(m[1]); T=[x.strip().split(' ',1) for x in m[2].split(' ; ')]; K=[f'{p[1]}:{p[2]}' for p in P if p[0]==b]; k=[t[0] for t in T]
    if k!=K: print('OJO',b,'faltan',[x for x in K if x not in k],'sobran',[x for x in k if x not in K])
    o=re.sub(rf'\n@{b}\n(?:(?!@).*\n?)*','\n',o+'\n').rstrip('\n'); o+=f'\n@{b}\n'+'\n'.join(' '.join(t) for t in T)
open('titulos_lectura.txt','w',encoding='utf-8').write(o+'\n')
