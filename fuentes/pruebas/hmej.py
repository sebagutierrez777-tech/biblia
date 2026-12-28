from PIL import Image
W=Image.new('RGB',(1600,2360),'white')
for j,(pag,v) in enumerate((('zz_antes',0),('zz_prop',0),('zz_antes',1),('zz_prop',1))):
    for i,s in enumerate(('noticias','oracion')): W.paste(Image.open(f'/tmp/v1/m_{pag}_{s}{v}.png').convert('RGB').resize((395,1165)),(400*j,1175*i))
W.save('/tmp/v1/m.png')
