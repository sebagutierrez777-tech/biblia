import sys
from PIL import Image
w=sys.argv[1]; N=['ini','leer','mas','reto','juegos','oracion','mapa','dic','mis','bus','sel','est','ref']; W=None
for i,n in enumerate(N):
    q=Image.open(f'/tmp/v1/p{w}_{n}.png').convert('RGB'); h=int(646*q.height/q.width); W=W or Image.new('RGB',(1950,5*(h+5)),'white'); W.paste(q.resize((646,h)),(650*(i%3),(h+5)*(i//3)))
W.save('/tmp/v1/p.png')
