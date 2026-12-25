# animq.sh: anima lo ya renderizado, en paralelo con rend.sh
cd /home/claude/b3
while true; do hecho=0
 while read -r k; do [ -z "$k" ] && continue; for m in d n; do [ -f fin/$k.$m.p ] && [ ! -f fin/$k.$m.a ] && [ ! -f fin/$k.$m.am ] && { python3 anim.py $k:$m && touch fin/$k.$m.a || touch fin/$k.$m.am; hecho=1; }; done; [ $hecho = 1 ] && break; done < cola.txt
 [ $hecho = 0 ] && sleep 4
done
