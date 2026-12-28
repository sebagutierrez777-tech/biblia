# busca expresiones demasiado chilenas o coloquiales en los textos propios
import json,re,glob,collections
P=r'''al tiro|altiro|bot(?:ar|ó|a|aron|an|aba|aban|ando|ado|ada|ados|e|en)|ret(?:ar|ó|a|aba|aron|an)|hart[oa]s?|guaguas?|polol\w*|pega|cabr[oa]s?|fome|chant\w*|pucha|weá\w*|cach(?:ar|ai|as|é)|piezas?|plata|papá|papás|mamá|mamás|chic[oa]s?|buen mozo|flojera|floj[oa]s?|se largó|largó|apuro|apurad[oa]s?|taller|micro|bacán|choro|pituco|cuático|platas?|coima\w*|amurr\w*|enchuf\w*|arreglín|mañoso|empelot\w*|porfiad[oa]s?|copuch\w*|sapear|pillar\w*|pilló|pillaron|tomar? once|colación|completo|arrend\w*|living|closet|poleras?|chaleco|bencina|vereda|paradero|cancha|tincar|tincó|enredó|patud\w*|picad[oa]|achacad[oa]|embarrad\w*|embarró|fregad[oa]|macanud\w*|nomás|no más que|cosa que|full|bakan|onda|tarro|envase|huaso|gallo'''
R=re.compile(r'(?<!\w)('+P+r')(?!\w)',re.I); C=collections.Counter(); E=collections.defaultdict(list)
def v(o,x):
    if isinstance(x,str):
        if ' ' not in x: return
        y=re.sub('«[^»]*»','«»',x)
        for m in R.finditer(y): C[m[1].lower()]+=1; E[m[1].lower()].append(o+': '+y[max(0,m.start()-45):m.end()+35])
    elif isinstance(x,list): [v(o,a) for a in x]
    elif isinstance(x,dict): [v(o,a) for a in x.values()]
S='/home/claude/site/'
for f in sorted(glob.glob(S+'*.json')+glob.glob(S+'estudio/*.json')+glob.glob(S+'estudio/predica/*.json')):
    n=f[len(S):]
    if n in('manifest.json','es-dic.json','mapabase.json','meta.json','pasajes.json','titulos.json'): continue
    v(n,json.load(open(f)))
s=open(S+'index.html',encoding='utf8').read()
for m in re.finditer(r'"((?:[^"\\\n]|\\.)*)"|\'((?:[^\'\\\n]|\\.)*)\'',s): v('index',(m[1] or m[2] or '')[:3000])
if __name__=='__main__':
    print(C.most_common())
    for w in C:
        if w not in('papá','mamá','papás','chico','chicos','plata','mamás'): print('--',w); [print('  ',e.replace('\n',' ')) for e in E[w][:9]]
