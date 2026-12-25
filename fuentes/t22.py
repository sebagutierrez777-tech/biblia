from t20 import *
import g3
TG={}
TIT=dict(debora3='Jueces 4 · Débora y Barac',goliat3='1 Samuel 17 · David y Goliat',marrojo3='Éxodo 14 · El paso del mar Rojo',pesebre3='Lucas 2 · Os ha nacido un Salvador',calvario3='Lucas 23 · La cruz')
S3={}
mo=lambda s,c='#fff2cf',n=10,y=(60,200):motes(n,80,540,y[0],y[1],s,c,(.4,.85),(-16,20),(-26,6))
lu=lambda s:motes(9,40,570,150,225,s,'#d7ff9a',(.5,.9),(-20,20),(-18,8))
polvo=lambda P,c,o:'<g style="filter:blur(3px)">'+''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.36:.1f}" fill="{c}" opacity="{o}" class="e3s" style="mix-blend-mode:normal;animation-duration:{3+i*.4:.1f}s;animation-delay:-{i*.9:.1f}s"/>' for i,(x,y,r) in enumerate(P))+'</g>'
PC=[(262,120,15),(335,139,13),(412,147,17),(300,133,12),(478,139,12),(505,122,12),(390,151,14)]
S3['debora3']=scene('debora3','fa',polvo(PC,'#cdbd95',.5)+birds(20,.45,6)+mo(31,n=8),polvo(PC,'#5a6a86',.4)+stars(26,150,600,3,70,9)+lu(12),'46% 62%',alt='Débora señala el valle a Barac; los carros de Sísara junto al arroyo de Cisón',fh=1.1)
def honda(m):
    x,y,_=pt('goliat3',m,'honda'); c='#4a3320' if m=='d' else '#c9ab80'
    return f'<g transform="translate({R(x)},{R(y)}) rotate(-8) scale(1,.34)"><circle r="25" fill="none" stroke="{c}" stroke-width="2.6" opacity=".20"/><g class="e3o"><path d="M0,0 Q14,-3 25,0" fill="none" stroke="{c}" stroke-width="1.5"/><path d="M0,0 Q12,4 25,0" fill="none" stroke="{c}" stroke-width="1.1"/><ellipse cx="26" cy="0" rx="2.4" ry="5" fill="{c}"/><path d="M25,0 A25,25 0 0 0 9,-23.3" fill="none" stroke="{c}" stroke-width="4" opacity=".28"/></g></g>'
S3['goliat3']=scene('goliat3','fb',honda('d')+birds(22,.45,3)+mo(32,n=10),honda('n')+stars(30,150,430,3,75,4)+lu(13),'52% 62%',alt='David hace girar la honda frente a Goliat en el valle de Ela',fh=1.1)
roc=lambda s:motes(26,60,250,10,140,s,'#ffffff',(.5,1.2),(4,34),(14,60),(2.6,5))+motes(26,350,540,10,140,s+1,'#ffffff',(.5,1.2),(-34,-4),(14,60),(2.6,5))
br=lambda c,o:'<g style="filter:blur(5px)">'+''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}" opacity="{o}" class="e3s" style="mix-blend-mode:normal;animation-duration:{5+i}s;animation-delay:-{i*1.7:.1f}s"/>' for i,(x,y,a,b) in enumerate([(262,150,26,10),(340,150,26,10),(300,160,34,6),(120,232,60,8),(490,232,60,8)]))+'</g>'
S3['marrojo3']=scene('marrojo3','fc',rays('fc',300,-20,300,8,62,118,6,.05)+br('#eefafa',.42)+roc(3),br('#9fc0dc',.30)+roc(5)+stars(16,262,340,3,120,6),'50% 60%',rgrad('fcr',300,-20,290,'#fff3d2',.34),alt='Israel cruza el mar en seco entre dos muros de agua; Moisés alza la vara')
ex,ey,_=pt('pesebre3','n','estrella'); nx,ny,_=pt('pesebre3','n','nino')
def estre(o):
    p=lambda L,w,a:f'<path d="M0,{-L} L{w},0 L0,{L*1.55} L{-w},0Z" transform="rotate({a})" fill="#fff" opacity="{o}"/>'
    return f'<circle cx="{R(ex)}" cy="{R(ey)}" r="34" fill="url(#fdm)" class="e3g"/><g transform="translate({R(ex)},{R(ey)})"><g class="e3t" style="animation-duration:3.6s">{p(15,1.5,0)}</g><path d="M-11,0 L0,-1.3 L11,0 L0,1.3Z M-5,-5 L.8,-.8 L5,5 L-.8,.8Z M5,-5 L.8,.8 L-5,5 L-.8,-.8Z" fill="#fff" opacity="{o}"/><circle r="2.3" fill="#fff"/></g>'
S3['pesebre3']=scene('pesebre3','fd',estre(.85)+halo('fd',nx,ny,74)+mo(34,'#ffdca0',14,(110,200)),stars(34,130,520,3,55,8)+estre(1)+halo('fd',nx,ny,95)+halo('fd',nx,ny,44,'e3g')+mo(35,'#ffcf86',16,(110,200)),'50% 58%',ML('fd'),alt='Jesús recién nacido en el pesebre, con María, José y los pastores',fh=1.1)
cx,cy,_=pt('calvario3','d','cruz')
S3['calvario3']=scene('calvario3','fe',rays('fe',cx,cy-6,330,15,-172,-8,9,.05)+mo(36,'#ffdcae',8),rays('fe',cx,cy-6,250,13,-172,-8,9,.05)+mo(37,'#c9d6ff',6),'50% 45%',rgrad('fer',cx,cy-6,320,'#ffd9a4',.17),alt='Jesús en la cruz, con María y Juan al pie y el centurión',fh=1.1)
M_='left:27%;top:4%;max-width:40%'
MAP={('jueces',2):('debora3',[['Débora','4:6','l',L],['Barac','4:8','l',C_],['Débora','4:14','l',L]]),
('1samuel',5):('goliat3',[['Goliat','17:43','r',M_],['David','17:45','l',M_],['David','17:47','l',M_,None,1]]),
('exodo',6):('marrojo3',[['Moisés','14:13','l',L],['Moisés','14:14','l',L,None,1]]),
('lucas',3):('pesebre3',[['El ángel','2:10','l',L],['El ángel','2:11','l',L,None,1],['Los pastores','2:15','l',L]]),
('miqueas',1):('pesebre3',[['Miqueas','5:2','l',L,None,1]]),
('lucas',29):('calvario3',None),('juan',36):('calvario3',None),('marcos',22):('calvario3',None),('mateo',30):('calvario3',None)}
