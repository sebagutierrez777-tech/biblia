# tapasjg.py: imagen de cada juego para el menú en cuadrícula (img/jg/m_<id>.webp, 400x230)
from PIL import Image,ImageFilter,ImageDraw
P='/home/claude/site/img/esc/'; J='/home/claude/site/img/jg/'; W,H=400,230
E={'pares':('escalera3',.62),'arca':('noe3',.35),'misiones':('marrojo3',.5),'torre':('babel3',.58),'jonas':('jonas3',.62),'muros':('jerico3',.55),'pesca':('pesca3',.62),'rebano':('pastoraguas3',.40),'cedro':('goliat3',.16),
 'escena':('emaus3',.45),'trio':('isaac3',.55),'hecho':('samaritana3',.5),'sopa':('nehem8c',.45),'parejas':('cana3',.4),'quien':('nicodemo3',.45),'puzzle':('esdras',.5),'trivia':('lucas2v41c',.42),'memo':('pablocarta3',.42),'ruta':('subida3',.7),'crono':('creacion',.5),'donde':('jordansec3',.5),'genea':('mateo1v1c',.4),'libros':('escribasrey3',.5)}
def g(m,k): m.save(J+f'm_{k}.webp',quality=82,method=6)
for k,(e,x) in E.items():
    m=Image.open(P+e+'-d.webp').convert('RGB'); w=round(m.height*W/H); a=round((m.width-w)*x); g(m.crop((a,0,a+w,m.height)).resize((W,H),3),k)
m=Image.open(J+'f_arpa.webp').convert('RGB'); w=m.width; h=round(w*H/W); y=round((m.height-h)*.93); g(m.crop((0,y,w,y+h)).resize((W,H),3),'arpa')
def som(c,m,x,y,d=(0,9),b=10,a=120):
    s=Image.new('RGBA',c.size); s.paste((20,10,0,a),(x+d[0],y+d[1]),m.getchannel('A')); c.alpha_composite(s.filter(ImageFilter.GaussianBlur(b))); c.alpha_composite(m,(x,y))
def mesa(c1,c2):
    c=Image.new('RGBA',(W,H),c1); d=ImageDraw.Draw(c); import random; random.seed(3)
    for i in range(0,H,46): d.rectangle((0,i,W,i+44),fill=c2 if (i//46)%2 else c1); d.line((0,i+45,W,i+45),fill=(60,34,14),width=2); [d.line((random.randint(0,W),i+random.randint(6,38),random.randint(0,W),i+random.randint(6,38)),fill=tuple(max(0,v-9) for v in c1),width=1) for _ in range(5)]
    return c
Z=Image.open(J+'pizza.webp').convert('RGBA')
c=mesa((150,94,50),(142,87,45)); som(c,Z.resize((330,330),3),35,-34); g(c.convert('RGB'),'ruleta')
c=mesa((120,72,38),(112,66,34)); som(c,Z.rotate(20,3).resize((300,300),3),170,-10); g(c.convert('RGB'),'pizza')
z=Z.resize((300,300),3); a=Image.new('L',(300,300),255); ImageDraw.Draw(a).pieslice((-20,-20,320,320),-90,0,fill=0); r=Image.new('RGBA',(300,300)); r.paste(z,(0,0),a); from PIL import ImageChops; r.putalpha(ImageChops.multiply(z.getchannel('A'),a)); q=Image.new('RGBA',(300,300)); q.paste(z,(0,0)); q.putalpha(ImageChops.multiply(z.getchannel('A'),ImageChops.invert(a)))
c=mesa((96,104,84),(90,98,78)); som(c,r,28,-20); som(c,q,66,-56) ; g(c.convert('RGB'),'armapizza')
R=Image.open(J+'camino.webp').convert('RGB').rotate(90,expand=True); R=R.resize((W,round(R.height*W/R.width)),3); y=(R.height-H)//2; R=R.crop((0,y,W,y+H)).convert('RGBA')
def auto(n,w): m=Image.open(J+n+'.webp').convert('RGBA'); return m.resize((w,round(m.height*w/m.width)),3)
c=R.copy(); som(c,auto('au_leon',290),60,62); g(c.convert('RGB'),'carretera')
c=R.copy(); som(c,auto('patrullal',190),8,100); som(c,auto('fugal',180),212,58); g(c.convert('RGB'),'persecucion')
import glob; L=sorted(glob.glob(J+'m_*.webp')); print(len(L)); S=Image.new('RGB',(7*204,((len(L)+6)//7)*134)); d=ImageDraw.Draw(S)
for i,f in enumerate(L): S.paste(Image.open(f).resize((200,115)),(204*(i%7),134*(i//7))); d.text((204*(i%7)+4,134*(i//7)+117),f[len(J)+2:-5],fill='yellow')
S.save('/tmp/pr/tapas.png')
