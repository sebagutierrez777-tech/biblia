# tanda.sh k1 k2 ...: final, pases y animación por escena; un proceso a la vez y retomable (marca fin_k_m)
cd /home/claude/b3; mkdir -p fin
for k in "$@"; do for m in d n; do
 for t in 1 2; do [ -f fin/$k.$m.r ] || { flock /tmp/r3.lock python3 run.py 26 $k:$m 2>&1 | grep -q "^DONE" && touch fin/$k.$m.r && echo R $k $m; }; done
 for t in 1 2; do [ -f fin/$k.$m.p ] || { rm -f pas/${k}_$m.npz pas/${k}_${m}_plato.png; flock /tmp/r3.lock python3 pases.py $k:$m 2>&1 | grep -q "PASE" && touch fin/$k.$m.p && echo P $k $m; }; done
 [ -f fin/$k.$m.a ] || { flock /tmp/r3.lock python3 anim.py $k:$m && touch fin/$k.$m.a; }
done; done; echo LISTA
