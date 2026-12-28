# prevt.sh lista: vistas rápidas de todas, de a 24 por proceso, dos a la vez
cd /home/claude/b3; mkdir -p /tmp/ptn; for k in $(cat $1); do [ -f /tmp/ptn/$k.png ] || echo $k; done | xargs -P2 -n12 bash -c 'python3 prevu.py "$@"' _
