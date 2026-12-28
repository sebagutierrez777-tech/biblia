import json
S='/home/claude/site/data/'
F=[(3,20,29,'todas la familias','todas las familias'),(5,9,14,'de la provisiones','de las provisiones'),(6,3,1,'todas la guerras','todas las guerras'),(11,17,11,'de la naciones','de las naciones'),(18,97,8,'Y la hijas','Y las hijas'),(41,22,53,'de la tinieblas','de las tinieblas'),(13,34,33,'toda las tierra','toda la tierra'),(39,5,16,'que están los cielos','que está en los cielos'),(18,119,170,'LLegue','Llegue'),(5,21,21,'su ejidos','sus ejidos'),(9,22,4,'mi enemigos','mis enemigos'),(13,35,10,'sus turno,','sus turnos,'),(25,48,19,'todas la tribus','todas las tribus'),(13,24,23,'todos el botín','todo el botín'),(47,4,27,'las desolada','la desolada'),(13,25,6,'valientes,.','valientes,')]
T=json.load(open(S+'rvr1960.json'))
for b,c,v,a,z in F:
    x=T[b][c-1][v-1]; y=x.replace(a,z); print(b,c,v,x!=y,y[:0]); T[b][c-1][v-1]=y
print(T[13][24][5])
json.dump(T,open(S+'rvr1960.json','w'),ensure_ascii=False,separators=(',',':'))
for b in {f[0] for f in F}:
    f=f'{S}rvr1960/{b}.json'; o=json.load(open(f)); assert len(o)==len(T[b]),(type(o))
    json.dump(T[b],open(f,'w'),ensure_ascii=False,separators=(',',':'))
