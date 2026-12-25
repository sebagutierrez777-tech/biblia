# rend.sh: hace final+pases de cola.txt en orden (un proceso por escena, reintenta 1 vez)
cd /home/claude/b3; mkdir -p fin
while true; do hecho=0
 while read -r k; do [ -z "$k" ] && continue; [ -f fin/$k.n.p ] && [ -f fin/$k.d.p ] && continue; [ -f fin/$k.falla ] && continue
  for t in 1 2; do md=; for m in d n; do [ -f fin/$k.$m.p ] || md=$md$m; done; [ -z "$md" ] && break
   flock /tmp/r3.lock python3 rp.py 18 $k:$md > /tmp/rp.log 2>&1; for m in d n; do grep -q "^PASE $k $m" /tmp/rp.log && touch fin/$k.$m.r fin/$k.$m.p && echo "$(date +%H:%M) RP $k $m"; done; done
  [ -f fin/$k.n.p ] && [ -f fin/$k.d.p ] || { touch fin/$k.falla; cp /tmp/rp.log fin/$k.log; }; hecho=1; break; done < cola.txt
 [ $hecho = 0 ] && sleep 5
done
