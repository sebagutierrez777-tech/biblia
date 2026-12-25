import json,sys
B="genesis exodo levitico numeros deuteronomio josue jueces rut 1samuel 2samuel 1reyes 2reyes 1cronicas 2cronicas esdras nehemias ester job salmos proverbios eclesiastes cantares isaias jeremias lamentaciones ezequiel daniel oseas joel amos abdias jonas miqueas nahum habacuc sofonias hageo zacarias malaquias mateo marcos lucas juan hechos romanos 1corintios 2corintios galatas efesios filipenses colosenses 1tesalonicenses 2tesalonicenses 1timoteo 2timoteo tito filemon hebreos santiago 1pedro 2pedro 1juan 2juan 3juan judas apocalipsis".split()
d=json.load(open('/home/claude/site/data/rvr1960.json'))
if len(d)<=66 and isinstance(d[0][0],list): g=lambda b,c,v:d[B.index(b)][c-1][v-1]
else:
    # lista plana de capitulos
    I={};k=0
    L=[50,40,27,36,34,24,21,4,31,24,22,25,29,36,10,13,10,42,150,31,12,8,66,52,5,48,12,14,3,9,1,4,7,3,3,3,2,14,4,28,16,24,21,28,16,16,13,6,6,4,4,5,3,6,4,3,1,13,5,5,3,5,1,1,1,22]
    for b,n in zip(B,L): I[b]=k;k+=n
    g=lambda b,c,v:d[I[b]+c-1][v-1]
for a in sys.argv[1:]:
    b,r=a.split(':',1); c,vs=r.split(':')
    for v in vs.split(','):
        try: print(b,c,v,g(b,int(c),int(v)))
        except Exception as e: print(b,c,v,'ERR',e)
