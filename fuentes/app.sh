# app.sh "[('Lucas','2',8,'x'),...]"  -> prueba dentro de la app (alterna dia/noche) y hoja v.png
sed "s/^T=.*/T=$(printf '%s' "$1" | sed 's/[&/]/\\&/g')/" /home/claude/b3/v4b.py > /tmp/v5.py; python3 /tmp/v5.py
python3 - "$1" <<'Q'
import sys,ast,os; from PIL import Image
T=ast.literal_eval(sys.argv[1]); I=[Image.open(f'/tmp/dl_{t[3]}.png').convert('RGB') for t in T if os.path.exists(f'/tmp/dl_{t[3]}.png')]
I=[i.resize((760,int(i.height*760/i.width))) for i in I]; h=max(i.height for i in I); n=(len(I)+1)//2; o=Image.new('RGB',(1530,h*n+6*n))
[o.paste(i,(770*(k%2),(h+6)*(k//2))) for k,i in enumerate(I)]; o.save('/home/claude/b3/v.png')
Q
