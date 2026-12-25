# previa por escena en procesos separados
cd /home/claude/b3; for a in "$@"; do k=${a%%:*}; ms=${a##*:}; for m in $(echo $ms | grep -o .); do PCT=${P:-60} flock /tmp/r3.lock python3 run.py ${N:-10} $k:$m 2>&1 | grep "DONE\|Error\|line " | grep -v CUEW; done; done
python3 - "$@" <<'Q'
import sys; from PIL import Image; import os
L=[a.split(':')[0]+'_'+m for a in sys.argv[1:] for m in a.split(':')[1]]; n=(len(L)+1)//2; o=Image.new('RGB',(1600,320*n))
for i,k in enumerate(L):
    f='out/'+k+'.png'
    if os.path.exists(f): o.paste(Image.open(f).convert('RGB').resize((800,320)),(800*(i%2),320*(i//2)))
o.save('v.png')
Q
