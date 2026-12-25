cd /home/claude/b3; python3 run.py "$@" 2>&1 | grep -i "DONE\|error\|line" | grep -v CUEW
shift; python3 - "$@" <<'P'
from PIL import Image
import sys
a=[Image.open(f'out/{x.split(":")[0]}_{c}.png').convert('RGB') for x in sys.argv[1:] for c in x.split(':')[1]]; W,H=a[0].size
cols=2 if W<1000 else 1; o=Image.new('RGB',(W*cols,H*(-(-len(a)//cols))));[o.paste(x.resize((W,H)),(W*(i%cols),H*(i//cols))) for i,x in enumerate(a)];o.save('v.png')
P
