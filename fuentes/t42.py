from t41 import *
TG={}; S3={}
x,y,_=pt('pablocasa3','d','lampara')
S3['pablocasa3']=scene('pablocasa3','q6a',rays('q6a',500,-10,420,6,128,164,4,.045)+halo('q6a',x,y,54)+mo(251,'#fff1cf',14),halo('q6a',x,y,70)+mo(251,'#ffcf86',14)+stars(5,398,506,18,50,5),'50% 60%',rgrad('q6ar',500,-10,420,'#ffedc4',.22),alt='Pablo dicta la carta y su compañero la escribe en el rollo',fh=1.0)
POS={'pablocasa3':('l',L_(2,62,1))}
MAP=MAPDE(['pablocasa3'],POS)
