# temas sin sermón propio: python3 falta.py [libro] ; muestra rango y título
import json,sys,glob
S='/home/claude/site/estudio/'; tot=0
for f in ([S+sys.argv[1]+'.json'] if len(sys.argv)>1 else sorted(glob.glob(S+'*.json'))):
    d=json.load(open(f)); b=f.split('/')[-1]
    if not isinstance(d,dict) or 'per' not in d: continue
    P=json.load(open(S+'predica/'+b))['s']; L=[e for p in d['per'] for e in p['e'] if f'{e[0]}:{e[1]}' not in P]; tot+=len(L)
    if len(sys.argv)>1: print(' | '.join(f'{e[0]}:{e[1]}-{e[2]}:{e[3]} {e[4]}' for e in L))
    else: print(b[:-5],len(L),end=' · ')
print('\n',tot)
