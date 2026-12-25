# local.sh k1 k2 … : renderiza y anima aquí y marca fin/
cd /home/claude/b3; for k in "$@"; do rm -f fin/$k.*; python3 rp.py 26 $k:dn > /tmp/rp.log 2>&1; python3 anim.py $k:dn > /tmp/an.log 2>&1 && touch fin/$k.{d,n}.{r,p,a}; grep "MAL\|Error" /tmp/rp.log /tmp/an.log; ls -la web/img/esc/$k-*.mp4 | awk '{print $5,$8,$9}'; done
