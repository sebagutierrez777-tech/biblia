# «El» → «Él» cuando es la persona (no el artículo): decide por la palabra que sigue, según cómo aparece en minúscula en las 12 versiones
import json,re,collections,sys
S='/home/claude/site/data/'; VS='bj bl95 bls dhh lbla nblh ntv pdt rvc rvg rvr1960 tla'.split(); D={v:json.load(open(S+v+'.json')) for v in VS}
P=collections.Counter(); A=collections.Counter()
for v in VS:
    for L in D[v]:
        for M in L:
            for x in M:
                for w in re.findall(r'\bél,? (\w+)',x or ''): P[w.lower()]+=1
                for w in re.findall(r'\bel (\w+)',x or ''): A[w.lower()]+=1
                for w in re.findall(r'\bÉl,? (\w+)',x or ''): P[w.lower()]+=2
PER=set('''replicó inclinó restableció somete proveerá devolverá riega rompe colocará entonó traslada encubre mantiene invocará secó tronará traspasa quebranta restaura convoca reprocha domina atendió sirve defenderá asombrará reedificará alborota creyó enjugará desgarró montaba regirá constituirá caminó batió logrará consumió aumentó desplegó asienta realza aniquila concertará exulta suprimirá rogará desabrocha eleva apaga colma refuerza doblegó asegura rejuvenecerá exalta saltará cargó nombró aliviará ascendía'''.split())
PER|=set('beberá ejecutará proferirá prosperará degollará arranca agita someterá muda amenaza'.split())
LOC={tuple(x.split()) for x in '''bj 1 39 6;bj 49 4 11;bj 1 34 19;bl95 1 32 19;bl95 1 33 3;bl95 4 16 5;bl95 5 7 22;bl95 17 1 3;bl95 23 35 4;bl95 33 5 4;bl95 42 1 17;bl95 58 2 18;lbla 49 5 23;lbla 58 2 18;lbla 60 5 10;lbla 62 2 2;nblh 19 105 18;nblh 41 15 31;nblh 42 23 35;nblh 49 5 23;nblh 49 5 25;nblh 50 2 8;nblh 55 2 13;nblh 58 2 18;nblh 58 9 14;nblh 60 2 24;nblh 60 5 10;nblh 62 2 2;nblh 66 19 15;rvg 13 11 23;rvr1960 13 11 23;rvr1960 40 8 17;lbla 9 2 9;lbla 19 34 20;lbla 19 97 10;nblh 9 2 9;nblh 19 34 20;nblh 19 97 10;rvr1960 9 2 9;rvr1960 19 34 20;rvr1960 19 97 10;lbla 18 33 10;lbla 23 8 13;nblh 66 5 7'''.split(';')}
FX=collections.Counter()
AP='--pon' in sys.argv; dud=collections.Counter(); ej={}; tot={}
for v in VS:
    n=0; raw=open(S+v+'.json',encoding='utf8').read(); 
    for b,L in enumerate(D[v]):
        for c,M in enumerate(L):
            for i,x in enumerate(M):
                if not x or 'El' not in x: continue
                def f(m):
                    global n
                    w=m[1].lower(); p,a=P[w],A[w]
                    if w in PER or (p>=2 and p>=6*a) or (w in('mismo','guarda','busca','vuestro','vino') and (v,str(b+1),str(c+1),str(i+1)) in LOC): n+=1; FX[w]+=1; return 'Él'+m[0][2:]
                    if (p and p*12>=a) or (not p and not a): dud[w]+=1; ej.setdefault(w,[]).append((v,b,c,i,x[max(0,m.start()-10):m.end()+28]))
                    return m[0]
                y=re.sub(r'\bEl (\w+)',f,x); y=re.sub(r"\bAngel(es)?\b",r"Ángel\1",y); y=re.sub(r'\bOye(me|lo)\b',r'Óye\1',y); y=re.sub(r'\bUltimo\b','Último',y); y=re.sub(r'\bUnico\b','Único',y); y=re.sub(r'\bAnimo\b','Ánimo',y) if v in('bj','bl95') else y
                M[i]=y
    tot[v]=n
    if AP:
        sep=(',',':') if '", "' not in raw[:3000] else (', ',': '); open(S+v+'.json','w',encoding='utf8').write(json.dumps(D[v],ensure_ascii=False,separators=sep))
print(tot); print(len(dud),sum(dud.values()))
for w,k in dud.items():
    if k<=1 and ej[w][0][0]!='rvr1960': print(w,end=' ')
print()
for w in dud:
    for e in ej[w]:
        if w in('mismo','vino','guarda','vuestro','busca') or e[0]=='rvr1960': print(e[0],e[1]+1,e[2]+1,e[3]+1,e[4].replace('\n',' '))
json.dump(ej,open('/tmp/ej.json','w'),ensure_ascii=False)

print('POCO',[ (w,k,P[w],A[w]) for w,k in FX.items() if P[w]<8 or A[w]])