cd /home/claude/b3; python3 look.py $1 2>&1 | grep -i "error\|^R \|Warn" ; cp look.png l1.png; python3 look.py $1 face 2>&1 | grep "^R "; python3 -c "
from PIL import Image
a=Image.open('l1.png');b=Image.open('look.png');o=Image.new('RGB',(a.width+b.width,520));o.paste(a,(0,0));o.paste(b,(a.width,0));o.save('look2.png')"
