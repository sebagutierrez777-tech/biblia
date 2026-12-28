import json,re,os
S='/home/claude/site/data/'
E={'rvc':[(9,6,10,',.','.'),(11,15,32,',.','.')],'dhh':[(3,9,12,'toda las','todas las')],
'tla':[(22,63,3,'a la uvas','a las uvas'),(37,11,16,'a la ovejas','a las ovejas')],
'bj':[(1,7,19,'y la piedras','y las piedras'),(1,8,20,'y la casas','y las casas'),(2,20,18,'de la reglas','de las reglas'),(57,10,31,'en la manos','en las manos'),(57,13,20,'de la ovejas','de las ovejas')],
'bl95':[(5,11,2,'en la montañas','en las montañas'),(8,4,12,'con la ropas','con las ropas'),(21,5,16,'KCoro','Coro'),(21,6,12,'KCoro','Coro'),(22,30,12,'a la mentiras','a las mentiras'),(22,48,2,',.',','),(25,12,15,',.','.')]}
for ver in ['rvg','rvc','pdt','dhh','bj','bl95','tla']:
    T=json.load(open(S+ver+'.json')); toc=set()
    for b,c,v,a,z in E.get(ver,[]):
        x=T[b][c-1][v-1]; y=x.replace(a,z); toc.add(b); T[b][c-1][v-1]=y; print(ver,b,c,v,x!=y,y[max(0,y.find(z)-15):y.find(z)+25].replace('\n',' '))
    for b,B in enumerate(T):
        for c,C in enumerate(B):
            for v,x in enumerate(C):
                y=re.sub(r'\b([Tt]odas) la (?=[a-zñáéíóú]+s\b)',r'\1 las ',x or '')
                if x and y!=x: C[v]=y; toc.add(b); print(ver,b,c+1,v+1,'todas las')
    json.dump(T,open(S+ver+'.json','w'),ensure_ascii=False,separators=(',',':'))
    for b in toc: json.dump(T[b],open(f'{S}{ver}/{b}.json','w'),ensure_ascii=False,separators=(',',':'))
