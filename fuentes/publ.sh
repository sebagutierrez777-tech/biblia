# publ.sh tNN "[(...)]": webp, integrar y probar
cd /home/claude/b3; python3 pv.py $1 2>&1 | tail -3; for q in ${1//,/ }; do python3 integ3.py $q 2>&1 | tail -1; done; rm -f /tmp/dl_*.png; bash app.sh "$2" 2>&1 | grep -v "^Call\|waiting for\|^$" | cut -c1-420
