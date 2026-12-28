# nubek.sh k1 k2 … : vuelve a mandar a GitHub esas escenas; trae.sh solo acepta la corrida nueva
cd /home/claude/b3; N=$(($(gh run list -R sebagutierrez777-tech/biblia -w Escenas -L 1 --json number -q '.[0].number')+1)); i=0; rm -f /tmp/taller/lotes/*.txt; for q in $(seq 0 18); do : > /tmp/taller/lotes/$q.txt; done
for k in "$@"; do echo $k >> /tmp/taller/lotes/$((i%19)).txt; i=$((i+1)); rm -f fin/$k.*; echo $N > fin/$k.min; done
cp *.py gu_*.txt letra.ttf PLAN.md /tmp/taller/fuentes/; cd /tmp/taller; date > lotes/hora; git add -A; git commit -qm "Rehacer $i"; git push -q origin HEAD:refs/heads/taller; echo "corrida $N, $i escenas"
