import json,sys,re,os
_a=sys.argv; av=_a[1:] if _a[0].endswith('mapa.py') else []; sys.argv=_a[:1]; exec(open('/home/claude/b3/vv.py').read())
S='/home/claude/site/estudio/'; M=[]; sys.argv=_a
for l in open('/home/claude/b3/mapa.txt'):
    a=l.strip().split(' ',3)
    if len(a)<3: continue
    D=[]
    for x in (a[3].split(';') if len(a)>3 else []): w,r=x.rsplit(' ',1); D.append((w,r))
    M.append((a[0],int(a[1]),a[2],D))
def pos_viejas():
    import glob; from collections import Counter,defaultdict; C=defaultdict(Counter)
    for f in glob.glob(S+'*.json'):
        d_=json.load(open(f))
        if isinstance(d_,dict) and 'per' in d_:
            for p in d_['per']:
                l=p.get('l') or {}
                for x in l.get('dl') or []: C[l.get('i')][(x[2],x[3])]+=1
    return {k:v.most_common(1)[0][0] for k,v in C.items()}
def MAPDE(esc,POS={}):
    P=pos_viejas(); R={}
    for b,i,s,D in M:
        if esc=='viejas' and s in NUEVAS or esc!='viejas' and s not in esc: continue
        q=POS.get(s) or P.get(s) or ('l','left:2%;top:2%;max-width:44%'); q=q if isinstance(q,dict) else {'*':q}
        R[(b,i)]=(s,[[w,r.split('#')[0].split('@')[0],*(q.get(w) or q['*']),*([int(r.split('#')[1])] if '#' in r else [int(r.split('@')[1] or 1),1] if '@' in r else [])] for w,r in D])
    return R
NUEVAS=set('aguaviva3 amor3 amosleon3 angular3 arbolsalmo3 asa3 bendicion3 cananea3 cielos3 ciervo3 cimientos3 construye3 cosecha3 cristoeres3 desiertoflor3 diezleprosos3 espigas3 febe3 fiestas3 fruto3 hijas3 jereminino3 jobrest3 jobuno3 josafat3 jubileo3 luzmundo3 minasabio3 miqueas3 oficial3 olivo3 onesimo3 paredcae3 redentor3 rioezequiel3 roboam3 salomoncae3 sedientos3 vara3 venidami3 pablocarta3 iglesiacasa3 agora3 carrera3 armadura3 alfarero3 bautizo3 sumosac3 holocausto3 templosal3 subida3 alabanza3 davidarpa3 pastoraguas3 job3 juiciosal3 virtuosa3 puertaciudad3 jerusalenarde3 profeta3 abramcamino3 tronocordero3 reyreyes3 trompetas3 jesusensena3 envia3 sanidades3 cantares3 cenaiglesia3 babilonia3 rollo3 reino3 hijohombre3 ezequiel3 candelero3 mujerdragon3 pablocasa3 expulsion3 enoc3 melqui3 agar3 isaacnace3 rebeca3 esaujacob3 raquel3 betel3 judatamar3 josecarcel3 jacobbendice3 nebo3 hai3 gabaon3 hazor3 boquim3 aod3 jefte3 micaia3 era3 jonatan3 abigail3 siclag3 mefiboset3 jehu3 cofre3 saba3 confesion3 danielmesa3 gog3 jetro3 zacarias3 juannace3 corderodios3 babilcae3 felipe3 dorcas3 macedonio3 arresto3 davidhuye3 penitencia3 refugio3 ofrendarey3 hebron3 ezequias3 nabot3 mantoroto3 ayunosion3 oseas3 acaz3 padrehijo3 perezoso3 predicador3 puertatemplo3 partirpan3 favoritismo3 timon3 familia3 adoracion3 aguijon3 ofrenda3 timoteo3 ancianos3 concilio3'.split())
if av==['ver']:
    from collections import Counter
    fal=set()
    for l in open('/tmp/falta.txt'):
        b,_,r=l.strip().partition(':')
        for x in r.split(' | '):
            if '·' in x: fal.add((b.strip(),int(x.split('·')[0])))
    me=set((b,i) for b,i,_,_ in M); print(len(M),len(me),'no pendientes:',me-fal,'\nsin mapa:',sorted(fal-me)); print(Counter(s for _,_,s,_ in M).most_common())
    for b,i,s,D in M:
        p=json.load(open(S+b+'.json'))['per'][i]; dd=p['d']
        if p['l'].get('f'): print('FOTO',b,i)
        for w,r in D:
            c,v=map(int,r.split('#')[0].split('@')[0].split(':')); 
            try: t=g(b,c,v)
            except Exception: t='ERROR'
            if not ((dd[0],dd[1])<=(c,v)<=(dd[2],dd[3])): print('FUERA',b,i,dd,r)
            print(f'{b} {r} {s} {w}: {t}')
