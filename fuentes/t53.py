from t52 import *
TG={}; S3={}

ag=lambda x0,x1,y0,y1,c,n=26:shimmer(n,x0,x1,y0,y1,4,c,(8,26)); pj=lambda s:motes(26,500,600,120,206,s,'#f6dc92',(.8,1.7),(30,90),(-40,-6),(3,6)); r,g=sol_('s6a',260,4)
esc(S3,'arbolsalmo3','s6a',r+ag(138,232,150,236,'#f4ffff')+pj(4)+B8(371),ag(138,232,150,236,'#e6d8ff')+pj(5)+N8(371,40)+br(23),'El que medita en la ley es como árbol plantado junto a corrientes de aguas','46% 62%',g)
gl=lambda s,c:rays('s6b',420,118,460,20,180,360,s,.03)+halo('s6b',420,116,110)+mo(372,c,14)
esc(S3,'cielos3','s6b',gl(4,'#ffe6b8')+birds(18,.5,8),stars(70,0,600,2,120,5)+mo(372,'#dfe8ff',12)+f'<path d="M80,20 l70,22" stroke="#fff" stroke-width="1.2" stroke-linecap="round" stroke-dasharray="26 400" class="e3r" style="animation-duration:9s"/>','David contempla los cielos que cuentan la gloria de Dios','48% 54%',rgrad('s6br',420,118,460,'#ffe0a8',.34))
r,g=sol_('s6c',330,4); esc(S3,'ciervo3','s6c',r+ag(290,420,150,236,'#f4ffff',34)+ag(330,372,122,146,'#f4ffff',10)+B8(373),ag(290,420,150,236,'#cfe0ff',34)+N8(373,34)+br(24),'Los ciervos junto a las corrientes de las aguas','50% 60%',g)
r,g=sol_('s6d',350,4); esc(S3,'cosecha3','s6d',r+mo(374,'#fff0b8',22)+birds(20,.5,8),mo(374,'#ffcf86',18)+stars(20,0,600,3,40,5)+br(25),'El pueblo da gracias por la cosecha: Dios coronó el año con sus bienes','50% 60%',g)
x,y,_=pt('sedientos3','d','chorro'); ch=lambda c:motes(30,x-42,x+42,y-6,y+20,4,c,(.6,1.3),(-20,20),(16,44),(1.6,3))+shimmer(16,226,374,150,164,6,c,(8,22)); r,g=sol_('s6e',250,4); esc(S3,'sedientos3','s6e',r+ch('#ffffff')+B8(375),ch('#dfeaff')+N8(375,40),'Isaías llama a los sedientos: venid a las aguas, sin dinero y sin precio','50% 60%',g)
r,g=sol_('s6f',300,4); esc(S3,'fruto3','s6f',r+B8(376),N8(376,26)+br(26),'Los hermanos recogen y comparten el fruto del huerto','48% 60%',g)
x,y,_=pt('olivo3','d','olivo'); a=J('olivo3','d')['injerto']; ij=lambda:''.join(halo('s6g',c[0],c[1],24,d=i) for i,c in enumerate(a)); r,g=sol_('s6g',230,4); esc(S3,'olivo3','s6g',r+ij()+B8(377),ij()+N8(377,40),'El labrador injerta ramas de olivo silvestre en el buen olivo','50% 60%',g)
x,y,_=pt('paredcae3','d','abrazo'); pr=lambda s:rays('s6h',300,-50,330,9,66,114,s,.05)+halo('s6h',x,y,70)+mo(378,'#fff1cf',14); esc(S3,'paredcae3','s6h',pr(4),pr(5)+N8(378,30),'Judíos y gentiles se abrazan donde estaba la pared que los separaba','50% 60%',rgrad('s6hr',300,-50,330,'#fff0cc',.36))
POS={'arbolsalmo3':('l',L_(1,70,1)),'cielos3':('r',Rr(1,50,1)),'ciervo3':('r',Rr(1,54,1)),'cosecha3':('l',L_(1,78,1)),'sedientos3':('l',L_(14,72,1)),'fruto3':('l',L_(10,78,1)),'olivo3':('l',L_(10,78,1)),'paredcae3':('l',L_(12,76,1))}
MAP=MAPDE(list(S3),POS)
