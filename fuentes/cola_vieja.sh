# trabajador: procesa cola.txt (una escena por línea) hasta que no quede nada nuevo por 3 h
cd /home/claude/b3; n=0
while [ $n -lt 2000 ]; do hecho=0
 while read -r k; do [ -z "$k" ] && continue; [ -f fin/$k.n.a ] && [ -f fin/$k.d.a ] && continue; [ -f fin/$k.falla ] && continue; bash tanda.sh $k; [ -f fin/$k.n.a ] || touch fin/$k.falla; hecho=1; break; done < cola.txt
 [ $hecho = 0 ] && { sleep 5; n=$((n+1)); } || n=0
done
