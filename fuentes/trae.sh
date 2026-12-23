# trae.sh: baja de GitHub lo ya animado (ramas salida-N) y marca fin/
cd /tmp/taller; git fetch -q --depth 1 origin 'refs/heads/salida-*:refs/remotes/origin/salida-*' --force 2>&1 | tail -1
for r in $(git for-each-ref --format='%(refname:short)' refs/remotes/origin | grep salida-); do git archive $r | tar -x -C /tmp/baja --one-top-level=$(basename $r); done
cd /tmp/baja; for f in salida-*/*.mp4; do b=$(basename $f .mp4); k=${b%-*}; m=${b##*-}; D=$(dirname $f); F=/home/claude/b3/fin/$k.$m
 [ -f $F.a ] && continue; [ -s $D/${k}_$m.png ] && [ -s $D/${k}_$m.json ] || continue
 cp $f /home/claude/b3/web/img/esc/; cp $D/${k}_$m.png $D/${k}_$m.json /home/claude/b3/out/; touch $F.r $F.p $F.a; done
cd /home/claude/b3; echo "faltan $(sort -u cola.txt | while read k; do [ -f fin/$k.n.a ] && [ -f fin/$k.d.a ] || echo x; done | wc -l)"
