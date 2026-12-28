#!/bin/bash
# publica.sh NNN "mensaje" : controles + publicar + rama nube + respaldo de fuentes
cd /home/claude/b3; (curl -s localhost:8861 >/dev/null || (cd /home/claude/site; nohup python3 -m http.server 8861 >/tmp/srv.log 2>&1 &)); sleep 2
python3 igual.py | tail -1 | grep -q ": 0$" || { echo "HAY DIFERENCIAS fuente/publicado"; exit 1; }
R=$(python3 todos.py 2>&1 | grep secciones); echo "$R"; echo "$R" | grep -q "problema 0" || exit 1
bash pub.sh $1 "$2" 2>&1 | tail -2; bash nube.sh 2>&1 | tail -1
cp *.py *.sh se_*.txt ne_*.txt PLAN.md respaldo/ 2>/dev/null; cp -r es respaldo/
cp *.py *.sh se_*.txt ne_*.txt PLAN.md /tmp/taller/fuentes/ 2>/dev/null; cp -r es /tmp/taller/fuentes/; cp pruebas/*.py /tmp/taller/fuentes/pruebas/ 2>/dev/null
cd /tmp/taller; git add -A; git commit -qm "$2 (fuentes v$1)"; git push -q origin HEAD:taller; git log -1 --format='taller %h'
