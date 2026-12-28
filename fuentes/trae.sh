# trae.sh: baja de GitHub lo ya animado (ramas salida-*) y marca fin/; salta ramas sin cambios
cd /tmp/taller; git fetch -q --depth 1 origin 'refs/heads/salida-r*:refs/remotes/origin/salida-r*' --force 2>&1 | tail -1
mkdir -p /tmp/baja /tmp/vistas
for r in $(git for-each-ref --format='%(refname:short)' refs/remotes/origin | grep salida-r); do h=$(git rev-parse $r); n=$(basename $r); [ "$(cat /tmp/vistas/$n 2>/dev/null)" = $h ] && continue
 rm -rf /tmp/baja/$n; git archive $r | tar -x -C /tmp/baja --one-top-level=$n
 for f in /tmp/baja/$n/*.mp4; do [ -f "$f" ] || continue; b=$(basename $f .mp4); k=${b%-*}; m=${b##*-}; D=$(dirname $f); F=/home/claude/b3/fin/$k.$m; rn=${n#salida-r}; rn=${rn%%-*}
  [ -f /home/claude/b3/fin/$k.min ] && [ $rn -lt $(cat /home/claude/b3/fin/$k.min) ] && continue
  [ -f $F.a ] && continue; [ -s $D/${k}_$m.png ] && [ -s $D/${k}_$m.json ] || continue
  cp $f /home/claude/b3/web/img/esc/; cp $D/${k}_$m.png $D/${k}_$m.json /home/claude/b3/out/; [ -s $D/$k-$m.webp ] && sleep .01 && cp $D/$k-$m.webp /home/claude/b3/web/img/esc/ && touch /home/claude/b3/web/img/esc/$k-$m.webp; touch $F.r $F.p $F.a; done
 rm -rf /tmp/baja/$n; echo $h > /tmp/vistas/$n; done
cd /home/claude/b3; echo "faltan $(sort -u cola.txt | while read k; do [ -f fin/$k.n.a ] && [ -f fin/$k.d.a ] || echo x; done | wc -l)"
