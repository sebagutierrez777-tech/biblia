# nube.sh "gu_01salmos.txt gu_02salmos.txt" : manda esas escenas a GitHub (rama taller) y las encola
cd /home/claude/b3; cat $1 | grep -v '^#' | awk 'NF{print $1,$2}' | python3 -c "
import sys,re,os
q=[re.sub(r'\W','',b)[:5]+c+'c' for b,c in (l.split() for l in sys.stdin)]; q=[k for k in q if not all(os.path.exists(f'fin/{k}.{m}.a') for m in 'dn')]
[open(f'/tmp/taller/lotes/{i}.txt','w').write('\n'.join(q[i::19])+'\n') for i in range(19)]; print(len(q)); open('cola.txt','a').write('\n'.join(q)+'\n')"
cp *.py gu_*.txt PLAN.md restantes.txt escenas.js /tmp/taller/fuentes/; cd /tmp/taller; date > lotes/hora; git add -A; git commit -qm "Lote $1"; git push -q origin HEAD:refs/heads/taller 2>&1 | tail -2; git log --oneline | head -1
