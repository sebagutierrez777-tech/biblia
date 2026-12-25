cd /home/claude/b3; PCT=${P:-70} flock /tmp/r3.lock python3 run.py ${N:-12} "$@" 2>&1 | grep "DONE\|Error\|line " | grep -v CUEW
python3 - "$@" <<'Q'
import sys; from PIL import Image; import os
L=[a.split(':')[0]+'_'+m for a in sys.argv[1:] for m in a.split(':')[1]]
o=Image.new('RGB',(1000,400*len(L)))
for i,k in enumerate(L):
    f='out/'+k+'.png'
    if os.path.exists(f): o.paste(Image.open(f).convert('RGB').resize((1000,400)),(0,400*i))
o.save('v.png')
Q
