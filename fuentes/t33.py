from t32 import *
TG={}; S3={}
x,y,_=pt('jordansec3','d','arca')
ag=lambda s:motes(46,0,175,150,205,s,'#ffffff',(.5,1.4),(-10,30),(-34,-6),(1.6,3.4))+motes(30,10,215,20,150,s+1,'#e8f7fa',(.4,1.0),(-4,14),(30,80),(1.4,2.6))
S3['jordansec3']=scene('jordansec3','qa',ag(4)+halo('qa',x,y,46),ag(5)+halo('qa',x,y,50)+stars(10,240,600,3,30,5),'52% 58%',alt='Los sacerdotes con el arca firmes en medio del Jordán mientras pasa el pueblo',fh=1.1)
sp=lambda s,c:''.join(polvo(*pt('sanson3','d',k)[:2],s+i) for i,k in enumerate(())) + motes(40,140,460,0,60,s,c,(.6,1.6),(-10,12),(60,190),(1.5,3.2))+motes(24,150,450,150,220,s+2,c,(.8,2.2),(-26,26),(-34,-8),(2.4,5))
S3['sanson3']=scene('sanson3','qb',sp(4,'#e6d2ae'),sp(5,'#d8b896'),'50% 60%',alt='Sansón derriba las columnas del templo de Dagón',fh=1.1)
S3['ana3']=scene('ana3','qc',birds(18,.4,5,3)+mo(142,'#fff0c4',12),stars(8,0,90,3,40,5)+mo(142,'#ffcf86',12),'46% 60%',alt='Ana ora con lágrimas y el sacerdote Elí la observa',fh=1.1)
S3['rut3']=scene('rut3','qd',birds(16,.42,5)+mo(143,'#fff0d0',12),mo(143,'#ffcf86',12),'50% 58%',alt='Rut se aferra a Noemí mientras Orfa se marcha',fh=1.1)
S3['booz3']=scene('booz3','qe',birds(16,.42,5)+mo(144,'#ffe9a8',16),stars(10,0,600,3,24,5)+mo(144,'#ffcf86',12),'50% 58%',alt='Booz habla con Rut en el campo de la siega',fh=1.1)
S3['arcadavid3']=scene('arcadavid3','qf',mo(145,'#fff0c4',14,(20,180)),mo(145,'#ffcf86',14,(20,180)),'46% 58%',alt='David danza delante del arca y Mical mira por la ventana',fh=1.1)
S3['natan3']=scene('natan3','qg',mo(146,'#fff0d0',12,(20,190)),stars(6,175,305,5,70,5)+mo(146,'#ffcf86',12,(20,190)),'50% 60%',alt='David, de rodillas, confiesa su pecado ante el profeta Natán',fh=1.1)
MAP={('josue',2):('jordansec3',[['Jehová','3:7','l',L_(1,42)],['Josué','3:10','l',L_(1,42)],['Los hijos','4:6','r',Rr(2,40)]]),
('jueces',5):('sanson3',[['Los filisteos','16:23','r',Rr(1,38)],['Sansón','16:28','l',L_(46,42)],['Sansón','16:30','l',L_(46,36)]]),
('1samuel',0):('ana3',[['Ana','1:11','l',L_(1,42)],['Elí','1:14','l',L_(63,36)],['Ana','1:15','l',L_(1,42)],['Elí','1:17','l',L_(61,38)],['Ana','1:27','l',L_(1,40),None,1]]),
('rut',0):('rut3',[['Noemí','1:8','r',Rr(3,38)],['Rut','1:16','l',L_(12,40)],['Rut','1:16','l',L_(12,40),2,1],['Noemí','1:20','r',Rr(3,38)]]),
('rut',1):('booz3',[['Booz','2:8','l',L_(12,40)],['Rut','2:10','l',L_(52,42)],['Booz','2:12','l',L_(12,40),None,1]]),
('2samuel',1):('arcadavid3',[['Mical','6:20','l',L_(48,38)],['David','6:21','l',L_(38,42)]]),
('2samuel',4):('natan3',[['David','12:5','r',Rr(2,40)],['Natán','12:7','l',L_(33,32)],['David','12:13','r',Rr(10,34)],['Natán','12:13','l',L_(33,32),2]])}
