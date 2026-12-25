import sys
from PIL import Image
K=sys.argv[1:]; n=(len(K)+1)//2; W=Image.new('RGB',(1480,298*n))
for i,k in enumerate(K): W.paste(Image.open(f'web/img/esc/{k}-d.webp').convert('RGB').resize((738,295)),(740*(i%2),298*(i//2)))
W.save('/tmp/v1/z.jpg')
