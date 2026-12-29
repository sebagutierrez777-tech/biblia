# retratos.py: rostros para el árbol de Genealogías, recortados de las escenas (coordenadas en 600x240)
from PIL import Image,ImageDraw,ImageFilter
import os
P='/home/claude/biblia-escenas/public/img/esc/'; O='/home/claude/site/img/gen/'; os.makedirs(O,exist_ok=True)
R=dict(adan=('genes5v1c',294,78,56),enoc=('enoc3',329,109,54),matusalen=('genes5v28c',373,93,50),noe=('genes9v18c',302,70,62),sem=('genes9v18c',187,38,56),heber=('genes10v21c',318,78,52),peleg=('genes11v10c',300,78,54),abram=('abramcamino3',256,97,50),abraham=('isaac3',187,102,48),isaac=('genes26c',273,74,48),jacob=('genes35c',303,76,50),esau=('esaujacob3',360,94,54),lea=('genes30c',313,95,50),raquel=('genes30c',438,97,50),bilha=('genes29v15c',193,92,48),zilpa=('genes30c',531,96,48),juda=('judatamar3',368,101,46),booz=('booz3',242,88,52),david=('davidarpa3',270,116,50),salomon=('preparatemplo3',388,83,46),ezequias=('ezequias3',326,106,56),josias=('librohallado3',323,81,46),jeconias=('2reye24v1c',272,78,48),zorobabel=('hageo2c',221,97,48),jose=('pesebre3',382,90,48),jesus=('bienav3',300,64,32))
S=Image.new('RGB',(9*184,3*200)); 
for i,(n,(k,x,y,s)) in enumerate(R.items()):
    im=Image.open(P+k+'-d.webp').convert('RGB'); f=im.width/600; y+=s*.16; y=max(y,s/2)
    c=im.crop([int(v*f) for v in(x-s/2,y-s/2,x+s/2,y+s/2)]).resize((176,176),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,70,2)); c.save(O+n+'.webp',quality=84); S.paste(c,(i%9*184,i//9*200+14)); ImageDraw.Draw(S).text((i%9*184,i//9*200),n,fill='white')
S.save('/tmp/rr.jpg',quality=90)
