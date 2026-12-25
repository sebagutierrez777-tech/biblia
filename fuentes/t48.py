from t47 import *
TG={}; S3={}
r,g=sol_('s1a',430,4,80,128,'#ffdca8',.30); esc(S3,'davidhuye3','s1a',r+mo(311,'#ffe2b0',14),mo(311,'#ffcf86',12)+stars(26,210,370,3,56,5),'David ora al amanecer en el desierto con los hombres que huyen con él','46% 60%',g,.9)
x,y,_=pt('penitencia3','d','david'); r,g=sol_('s1b',x+70,4,86,116,'#ffdca8',.30); esc(S3,'penitencia3','s1b',r+mo(312,'#ffe2b0',14),rays('s1b',x+70,-75,340,7,86,116,5,.045)+mo(312,'#dfe6ff',14)+stars(20,190,412,3,46,5),'David postrado en tierra, sin corona, pide un corazón limpio','44% 64%',g)
r,g=sol_('s1c',420,4,74,124,'#ffdca8',.30); esc(S3,'refugio3','s1c',r+birds(30,.6,8,5)+mo(313,'#fff1cf',12),N8(313,60,34),'David da gracias en lo alto de la roca que le sirvió de refugio','46% 58%',g)
T3=J('ofrendarey3','d')['tesoro']; gl=''.join(f'<circle cx="{R(t[0]+dx)}" cy="{R(t[1]+dy)}" r="1.2" fill="#fffbe0" class="e3t" style="animation-delay:-{i*.5:.1f}s"/>' for t in T3 for i,(dx,dy) in enumerate(((-18,-2),(-7,-6),(6,-4),(15,-1))))
esc(S3,'ofrendarey3','s1d',gl+mo(314,'#f6e4c0',14),gl+mo(314,'#ffcf86',16),'David anciano encarga el templo a Salomón ante las ofrendas del pueblo','48% 60%',skip=(0,1))
x,y,_=pt('hebron3','d','aceite'); r,g=sol_('s1e',x,4,72,108); esc(S3,'hebron3','s1e',r+halo('s1e',x,y,34)+B8(315),halo('s1e',x,y,38)+N8(315,22,10),'David es ungido por rey en Hebrón','50% 60%',g)
x,y,_=pt('ezequias3','d','ezequias'); esc(S3,'ezequias3','s1f',rays('s1f',200,-20,360,6,44,86,4,.045)+halo('s1f',x,y,54)+mo(316,'#fff1cf',14),halo('s1f',x,y,58)+mo(316,'#ffcf86',14)+stars(8,146,280,3,34,5),'Ezequías ora y el profeta Isaías le trae la respuesta de Dios','48% 60%',rgrad('s1fr',200,-20,360,'#ffedc4',.24))
r,g=sol_('s1g',220,4); esc(S3,'nabot3','s1g',r+B8(317),N8(317,26,14),'Elías enfrenta al rey Acab en la viña de Nabot','48% 60%',g)
r,g=sol_('s1h',230,4); hm_=J('mantoroto3','d')['humo'][0]; esc(S3,'mantoroto3','s1h',r+smoke('s1h',hm_[0],hm_[1],5,1.1)+B8(318),smoke('s1h',hm_[0],hm_[1],5,1.1)+N8(318,24,12),'Samuel reprende a Saúl, que tiene en la mano el pedazo del manto roto','48% 60%',g,.85)
POS={'davidhuye3':('l',L_(8,80,1)),'penitencia3':('l',L_(1,44,1)),'refugio3':('r',Rr(1,46,1)),'ofrendarey3':('l',L_(42,56,1)),'hebron3':('l',L_(1,74,1)),'ezequias3':{'*':('l',L_(46,53,1))},'nabot3':('l',L_(2,60,1)),'mantoroto3':('l',L_(2,80,1))}
MAP=MAPDE(list(S3),POS)
