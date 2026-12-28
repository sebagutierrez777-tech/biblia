# auditoría de contraste: 6 temas × pantallas; saca capturas a /tmp/aud y lista textos con contraste bajo
from playwright.sync_api import sync_playwright
from PIL import Image
import io,json,sys,re,warnings
warnings.simplefilter('ignore')
from collections import Counter
T=[('piedra','dia'),('arena','dia'),('cielo','dia'),('grafito','noche'),('noche','noche'),('bosque','noche')]
if len(sys.argv)>1 and sys.argv[1]!='-': T=[t for t in T if t[0] in sys.argv[1].split(',')]
MAS=['','nec','salv','creemos','resumen','historia','mapa','gen','dic','biblio','az','noticias','oracion','mihistoria','mis','cmp','sinred','resp','juegos','ranking','premios','reto','duelo','dos','grupos','plan','memo']
JU=['escena','pizza','trio','hecho','sopa','parejas','quien','puzzle','trivia','armapizza','carretera','persecucion','ruta','crono','donde','genea','libros','ruleta','pares','arca','misiones','torre','jonas','muros','pesca','rebano','cedro','arpa']
JS="""()=>{const o=[];const w=document.createTreeWalker(document.body,4);let n;const H=innerHeight,W=innerWidth;while(n=w.nextNode()){const t=n.textContent.trim();if(t.length<2)continue;const e=n.parentElement;if(!e||!e.offsetParent&&getComputedStyle(e).position!='fixed')continue;const r=document.createRange();r.selectNodeContents(n);const b=r.getBoundingClientRect();if(b.width<6||b.height<6||b.top<0||b.bottom>H||b.left<0||b.right>W)continue;const m=document.elementFromPoint(b.left+b.width/2,b.top+b.height/2);if(!m||!(m===e||e.contains(m)||m.contains(e)))continue;const s=getComputedStyle(e);if(s.visibility!='visible')continue;let a=1;for(let x=e;x;x=x.parentElement)a*=+getComputedStyle(x).opacity;if(a<.05||e.closest('[disabled]'))continue;o.push({t:t.slice(0,40),c:s.color,a,x:b.left,y:b.top,w:b.width,h:b.height,fs:parseFloat(s.fontSize),fw:+s.fontWeight,k:(e.closest('[class]')||e).className+'>'+e.tagName})}return o}"""
def L(c):
    v=[x/255 for x in c]; v=[x/12.92 if x<=.03928 else ((x+.055)/1.055)**2.4 for x in v]; return .2126*v[0]+.7152*v[1]+.0722*v[2]
def cr(a,b):
    a,b=L(a),L(b); return (max(a,b)+.05)/(min(a,b)+.05)
OUT=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for tn,md in T:
        c=b.new_context(viewport={'width':393,'height':850},has_touch=True,is_mobile=True,service_workers='block',reduced_motion='reduce')
        c.add_init_script(f"""localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.modoV1','true');localStorage.setItem('biblia.modo','"{md}"');localStorage.setItem('biblia.modoHora','false');localStorage.setItem('biblia.modoAuto','false');localStorage.setItem('biblia.tone{'Dia' if md=='dia' else 'Noche'}','"{tn}"');localStorage.setItem('biblia.pos',JSON.stringify({{b:42,c:2}}));""")
        g=c.new_page(); AH=['']; g.on('pageerror',lambda e:print('ERR',tn,AH[0],str(e)[:90],(e.stack or '')[:500].replace(chr(10),' '))); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(6500)
        g.add_style_tag(content='.reg,.pr-cel,.ini,#iniSplash{display:none!important}')
        def mide(n,sc=0):
            im=Image.open(io.BytesIO(g.screenshot())).convert('RGB'); im.save(f'/tmp/aud/{tn}-{n}.png')
            for o in g.evaluate(JS):
                box=(max(0,int(o['x'])-1),max(0,int(o['y'])),min(393,int(o['x']+o['w'])+2),min(850,int(o['y']+o['h'])+1))
                q=im.crop(box); q=q.quantize(12).convert('RGB') if q.size[0]*q.size[1]>40 else q
                bg=Counter(q.getdata()).most_common(1)[0][0]; m=[float(x) for x in re.findall(r'[\d.]+',o['c'])]
                if o['c'].startswith('color('): m=[x*255 for x in m[-4 if '/' in o['c'] else -3:][:3]]+([m[-1]] if '/' in o['c'] else [])
                al=(m[3] if len(m)>3 else 1)*o['a']; fg=[m[i]*al+bg[i]*(1-al) for i in range(3)]; r=cr(fg,bg)
                gr=o['fs']>=24 or o['fs']>=18.6 and o['fw']>=700
                if r<(3 if gr else 4.5): OUT.append((tn,n,o['k'],o['t'],round(r,2),o['fs']))
        def pasos(n,k=2):
            for i in range(k):
                mide(f'{n}-{i}'); 
                if not g.evaluate("()=>{const m=document.getElementById('main'),a=m.scrollTop;m.scrollTop+=620;return m.scrollTop-a>60}"): break
                g.wait_for_timeout(350)
        for t in ('vFavs','vRead','vSearch'):
            g.evaluate("t=>document.querySelector('nav [data-tab='+t+']').click()",t); g.wait_for_timeout(1500); g.evaluate("document.getElementById('main').scrollTop=0"); pasos(t,5 if t=='vFavs' else 2)
        IR="k=>{document.querySelector('nav [data-tab=vFavs]').click();const x=document.createElement('button');x.dataset.mas=k;document.getElementById('vFavs').appendChild(x);x.click();x.remove()}"
        for k in MAS:
            AH[0]=k
            g.evaluate(IR,k); g.wait_for_timeout(1300); g.evaluate("document.getElementById('main').scrollTop=0"); pasos('m_'+(k or 'mas'),4 if not k else 2)
        for k in JU:
            AH[0]=k
            g.evaluate(IR,k); g.wait_for_timeout(1500); mide('j_'+k)
        # hojas: ajustes y estudio
        g.evaluate("document.querySelector('nav [data-tab=vRead]').click()"); g.wait_for_timeout(800); g.evaluate("document.getElementById('btnSize').click()"); g.wait_for_timeout(900); mide('ajustes'); g.keyboard.press('Escape'); g.wait_for_timeout(600)
        g.evaluate("(document.querySelector('#vRead [data-i=\\'15\\']')||document.querySelectorAll('#vRead .v')[15]).click()"); g.wait_for_timeout(1000); mide('versiculo'); g.evaluate("document.getElementById('actEst').click()"); g.wait_for_timeout(3500)
        for i in range(5):
            mide(f'estudio-{i}'); g.evaluate("()=>{let e=document.getElementById('estBody');while(e&&!(e.scrollHeight>e.clientHeight+80&&/auto|scroll/.test(getComputedStyle(e).overflowY)))e=e.parentElement;if(e)e.scrollTop+=640}"); g.wait_for_timeout(500)
        c.close(); print(tn,sum(o[0]==tn for o in OUT),flush=True)
json.dump(OUT,open('/tmp/aud/r_'+T[0][0]+'.json','w'),ensure_ascii=False)
D={}
for o in OUT:
    k=(o[2][:60],); d=D.setdefault(k,{'n':0,'t':Counter(),'s':set(),'e':o[3],'m':99}); d['n']+=1; d['t'][o[0]]+=1; d['s'].add(o[1]); d['m']=min(d['m'],o[4])
for k,d in sorted(D.items(),key=lambda x:x[1]['m']): print(d['m'],k[0],'|',d['e'][:28],'|',dict(d['t']),'|',sorted(d['s'])[:4])
