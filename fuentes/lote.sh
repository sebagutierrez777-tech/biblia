# lote.sh 74,75 76,77 : integra+prueba dos pares y deja /tmp/w1.png /tmp/w2.png
cd /home/claude/b3; i=0; for p in "$@"; do i=$((i+1)); timeout 290 bash pubt.sh $p 2>&1 | grep "^ok\|REVISAR\|ERR\|rror\|FALTA" | cut -c1-200; python3 -c "
from PIL import Image; i=Image.open('v.png'); i.resize((i.width*3//5,i.height*3//5)).save('/tmp/w$i.png')"; done
