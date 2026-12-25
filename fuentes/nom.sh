n=$1; for f in $(grep -ho "^def [a-z0-9_]*(" sc$n.py | sed 's/def //;s/(//'); do for g in sc*.py kit.py; do [ $g != sc$n.py ] && grep -q "^def $f(" $g && echo "DUP $f $g"; done; done
sed -i "s/from sc[0-9]* import/from sc$n import/" run.py pases.py
