# tanda.sh k1 k2 ... : finales, pases y animación (uno a la vez)
cd /home/claude/b3; A=""; for k in "$@"; do A="$A $k:dn"; done
rm -f lista_$1; for k in "$@"; do rm -f pas/${k}_[dn].npz pas/${k}_[dn]_plato.png; done
flock /tmp/r3.lock python3 run.py 26 getsemani3:dn tumbavacia3:dn nicodemo3:dn samaritana3:dn lavapies3:dn 2>&1 | grep --line-buffered "DONE\|Error" | grep -v CUEW
bash pas.sh "$@"
for k in "$@"; do python3 anim.py $k:d; python3 anim.py $k:n; done
echo LISTA > lista_$1
