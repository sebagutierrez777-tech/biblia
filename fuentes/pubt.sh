# pubt.sh 66,67 : espera que esten renderizadas, integra y prueba en la app → v.png
cd /home/claude/b3; python3 - $1 <<'P'
import sys,importlib,json,os,time
L=[];T=[]; MB=json.load(open('../site/meta.json'))['books']
for n in sys.argv[1].split(','):
    m=importlib.import_module('d%d'%(int(n)-15)); T.append('t'+n)
    for (b,i),k in m.PAS.items():
        j=json.load(open(f'../site/estudio/{b}.json')); p=j['per'][i]; L.append((MB[j['libro']][0],str(p['d'][0]),p['d'][1],k[:9]+b[:3]+str(i)))
        for q in 'dn':
            if not os.path.exists(f'fin/{k}.{q}.a'): print('FALTA',k,q)
open('/tmp/pt','w').write(','.join(T)); open('/tmp/pl','w').write(repr(L))
P
[ "$2" = ver ] || bash publ.sh "$(cat /tmp/pt)" "$(cat /tmp/pl)"
