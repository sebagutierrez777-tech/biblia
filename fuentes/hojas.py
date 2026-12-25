# hojas.py: hojas de contacto de todas las escenas en orden bíblico, con pasaje y título
import json,re,os,sys
from PIL import Image,ImageDraw,ImageFont
from concurrent.futures import ProcessPoolExecutor
S='/home/claude/site/'; CF='/home/claude/biblia-escenas/public/img/esc/'; MB=[b[0] for b in json.load(open(S+'meta.json'))['books']]
E=json.loads(open('escenas.js').read()[len('window.ESCENAS='):].rstrip().rstrip(';')); u=json.load(open('/tmp/aud.json'))['uso']
L=sorted((v[0],v[-1],k) for k,v in u.items()); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',11); N=66
def hoja(j):
    o=Image.new('RGB',(6*258,11*130),'white'); d=ImageDraw.Draw(o)
    for i,(a,z,k) in enumerate(L[j*N:(j+1)*N]):
        x,y=(i%6)*258,(i//6)*130; g=CF+k+'-d.webp'
        if not os.path.exists(g): g=CF+re.search(r'data-k="(\w+)"',E[k])[1]+'-d.webp'
        o.paste(Image.open(g).convert('RGB').resize((256,102)),(x,y)); t=(re.search('aria-label="([^"]*)"',E[k]) or [0,''])[1]
        d.text((x+1,y+102),f'{MB[a[0]][:9]} {a[1]}:{a[2]}-{z[2]} · {k}',fill='#a00',font=f); d.text((x+1,y+115),t[:43],fill='black',font=f)
    o.save(f'/tmp/pv/h{j:02}.jpg',quality=82)
if __name__=='__main__':
    n=-(-len(L)//N); list(ProcessPoolExecutor(2).map(hoja,range(n))); print(n,'hojas')
