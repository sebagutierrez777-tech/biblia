cd /home/claude/b3; (while true; do ps -eo rss,args --sort=-rss | grep look.py | head -1 | awk '{print int($1/1000)}'; sleep 4; done > mem.log) & M=$!
python3 look.py $1 2>&1 | grep "^R "; cp look.png a1.png; python3 look.py $2 2>&1 | grep "^R "; kill $M; echo mem `sort -n mem.log | tail -1`
python3 -c "
from PIL import Image
a=Image.open('a1.png');b=Image.open('look.png');o=Image.new('RGB',(a.width,1040));o.paste(a,(0,0));o.paste(b,(0,520));o.save('look2.png')"
