import glob,os
from playwright.sync_api import sync_playwright
F=[f for f in glob.glob('/home/claude/site/letra/*') if 'figtree' in f.lower() and 'latin' in f and 'ext' not in f]
ff=''.join(f"@font-face{{font-family:U;src:url(file://{f});font-weight:{'300 900' if len(F)==1 else (f.split('-')[-2] if f.split('-')[-2].isdigit() else '400')}}}" for f in F)
css=ff+'''*{box-sizing:border-box;margin:0}body{font-family:U,Arial,sans-serif;width:1080px;background:#eceef2;color:#1b2130;padding:44px 40px}
h1{font-size:46px;line-height:1.12;margin-bottom:10px}.s{font-size:27px;color:#4d566b;margin-bottom:30px;line-height:1.35}
.g{display:grid;grid-template-columns:1fr 1fr;gap:38px 36px}.c h2{font-size:33px;margin:18px 0 6px}.c p{font-size:25px;line-height:1.35;color:#3d465a}.c em{font-style:normal;color:#7b5310;font-weight:700;font-size:23px;display:block;margin-top:8px}
.ph{height:860px;border-radius:44px;border:9px solid #161a24;overflow:hidden;position:relative;background:#000}
.h{position:absolute;left:0;right:0;height:50%;overflow:hidden;background-size:cover}.h.a{top:0;transform:rotate(180deg)}.h.b{bottom:0}
.t{position:absolute;left:18px;bottom:18px;background:rgba(255,255,255,.94);border-radius:16px;padding:9px 18px;font-size:23px;font-weight:700}.t b{color:#2c4c8c;margin-left:8px;font-size:27px}
.btn{position:absolute;right:18px;bottom:18px;background:#2c4c8c;color:#fff;border-radius:18px;padding:15px 24px;font-weight:700;font-size:24px;box-shadow:0 5px 0 #1a3062}.a .btn{background:#a4452c;box-shadow:0 5px 0 #6d2a19}.a .t b{color:#a4452c}
.m{position:absolute;top:50%;left:0;right:0;transform:translateY(-50%);z-index:3;background:#161a24;color:#fff;text-align:center;font-weight:700;font-size:23px;padding:9px}
.row{border-radius:28px;overflow:hidden;position:relative;height:216px;margin-bottom:20px;background-size:cover;background-position:center}.row:before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(14,19,34,.9) 0%,rgba(14,19,34,.72) 48%,rgba(14,19,34,.05) 100%)}
.row div{position:absolute;left:30px;top:0;bottom:0;width:60%;display:flex;flex-direction:column;justify-content:center;color:#fff}.row b{font-size:36px}.row small{font-size:25px;line-height:1.3;margin-top:6px}.row i{font-style:normal;position:absolute;right:22px;top:20px;background:#ffd873;color:#4a3203;font-weight:700;font-size:21px;border-radius:99px;padding:6px 16px}
.tb{display:flex;background:#d5dae4;border-radius:22px;padding:8px;margin-bottom:26px}.tb span{flex:1;text-align:center;font-size:27px;font-weight:700;padding:18px 4px;border-radius:16px;color:#3d465a}.tb .on{background:#2c4c8c;color:#fff}
.sub{font-size:29px;font-weight:700;margin:26px 0 14px}
'''
def row(im,t,d,tag='',pos='center'): return f'<div class="row" style="background-image:url({im}-d.webp);background-position:{pos}"><div><b>{t}</b><small>{d}</small></div>'+(f'<i>{tag}</i>' if tag else '')+'</div>'
menu='<h1>Duelo en vivo, rehecho</h1><p class="s">Cada uno desde su teléfono, con un código.</p>'
A=menu+''+row('jerico3','Trompetas de Jericó','Repite el toque de las bocinas. Al que acierta se le cae el muro.','Nuevo')+row('exodo16v13c','Recoge el maná','Llena tu canasto antes que el otro.','Nuevo')+row('estadio','Carrera al templo','De 2 a 4 personas','')+row('sala','Sala de la iglesia','Hasta 30 contestando','')+'<p class="sub">Se quedan, con mejor presentación</p><div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px">'+''.join(f'<div style="background:#fff;border-radius:22px;padding:24px 20px;font-size:26px;font-weight:700;line-height:1.25">{x}</div>' for x in ('¿Qué soy?','Ordena los libros','Memoria por turnos'))+'</div>'
import random
random.seed(4)
def mana(): return '<svg style="position:absolute;inset:0" width="100%" height="100%" viewBox="0 0 464 421">'+''.join(f'<g transform="translate({x},{y}) rotate({random.randint(-30,30)})"><ellipse rx="17" ry="11" fill="#fff8e4" stroke="#c9a868" stroke-width="2.5"/><ellipse cx="-4" cy="-3" rx="7" ry="3.4" fill="#fff"/></g>' for x,y in [(60,60),(150,120),(235,40),(330,100),(410,55),(105,200),(290,190),(390,215),(200,235)])+'<g transform="translate(250,300)"><path d="M-62 0 Q-52 62 0 62 Q52 62 62 0Z" fill="#a8743a" stroke="#6d4519" stroke-width="4"/><path d="M-56 20H56M-46 40H46M-30 0V60M0 0V62M30 0V60" stroke="#6d4519" stroke-width="3"/><ellipse rx="62" ry="15" fill="#fff3d3" stroke="#6d4519" stroke-width="4"/></g></svg>'
def half(im,pos,size,inn): return f'style="background-image:url({im}-d.webp);background-position:{pos};background-size:{size}">{inn}'
def ph(im,p1,p2,size,a,b,mid,ov=''): return f'<div class="ph"><div class="h a" {half(im,p1,size,a)}</div><div class="h b" {half(im,p2,size,b)}</div><div class="m">{mid}</div>{ov}</div>'
T=lambda n,p:f'<span class="t">{n}<b>{p}</b></span>'
B=lambda x:f'<span class="btn">{x}</span>'
net='<svg style="position:absolute;left:0;top:308px;z-index:4" width="464" height="210" viewBox="0 0 464 210"><defs><pattern id="n" width="26" height="26" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0H26M0 0V26" stroke="#e7cf97" stroke-width="4"/></pattern></defs><path d="M232 0V210" stroke="#d9b978" stroke-width="7"/><ellipse cx="232" cy="122" rx="150" ry="62" fill="#22506e" opacity=".9"/>'+''.join(f'<g transform="translate({x},{y}) rotate({r})"><ellipse rx="25" ry="10" fill="#c9d6df" stroke="#6b8494" stroke-width="2"/><path d="M22 0L40 -10V10Z" fill="#a9bbc7"/><circle cx="-15" cy="-2" r="2" fill="#223"/></g>' for x,y,r in [(170,105,10),(240,95,-14),(300,120,8),(200,145,-8),(260,150,20)])+'<ellipse cx="232" cy="122" rx="150" ry="62" fill="url(#n)" stroke="#e7cf97" stroke-width="6"/></svg>'
V=[('Pedro','#fff','#1b2130'),('El otro discípulo','#fff','#1b2130'),('Tomás','#fff','#1b2130')]
Q='<div style="position:absolute;inset:0;background:#f7f4ec;padding:40px 22px 0"><p style="color:#1b2130;font-size:27px;font-weight:700;line-height:1.25;margin-bottom:16px;padding-top:12px">¿Quién llegó primero al sepulcro?</p>'+''.join(f'<div style="background:{c};color:{k};border:2px solid #cfc7b4;border-radius:16px;padding:12px 16px;font-size:24px;font-weight:700;margin-bottom:10px">{x}</div>' for x,c,k in V)+'</div>'
C='<h1>Dos en un solo teléfono, rehecho</h1><p class="s">Uno a cada lado de la mesa. Cada mitad mira a su jugador.</p><div class="g">'
def card(p,t,d,r): return f'<div class="c">{p}<h2>{t}</h2><p>{d}</p><em>{r}</em></div>'
C+=card(ph('pesca3','62% 50%','62% 50%','auto 118%',T('Verena','4 m')+B('¡Tira!'),T('Sebastián','6 m')+B('¡Tira!'),'&nbsp;',net),'Tira de la red','Reemplaza el Pulso de dedos. Tocas al ritmo de los remos: ir a lo loco hace que la cuerda resbale.','Lucas 5:6')
C+=card(ph('exodo16v13c','12% 50%','42% 50%','auto 118%',mana()+T('Verena','12'),mana()+T('Sebastián','15'),'Quedan 18 segundos'),'Recoge el maná','Reemplaza la Lluvia de estrellas. Mueves el canasto con el dedo y juntas el pan que cae.','Éxodo 16:4')
C+=card(ph('carrera3','8% 100%','36% 100%','auto 150%',T('Verena','60 m')+B('Salta'),T('Sebastián','70 m')+B('Salta'),'Faltan 30 metros'),'Corre en el estadio','Reemplaza la Culebra. Corres solo y saltas a tiempo los obstáculos. Gana quien llega a la meta.','1 Corintios 9:24')
C+=card(ph('carrera3','0 0','0 0','cover',Q,Q,'Sebastián 2 · Verena 2'),'El primero que toca','Reemplaza la Trivia por turnos. La misma pregunta para los dos a la vez: responde bien antes que el otro.','La respuesta se muestra con su cita')
C+='</div>'
os.system('cp carrera3-d.webp estadio-d.webp; cp /home/claude/biblia-escenas/public/img/esc/hechos2v37c-d.webp sala-d.webp 2>/dev/null || cp pescadores3-d.webp sala-d.webp')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=b.new_page(viewport={'width':1080,'height':800})
    for n,h in (('duelo-propuesta-menu',A),('duelo-propuesta-juegos',C)):
        open(n+'.html','w').write(f'<meta charset=utf-8><style>{css}</style>{h}'); g.goto(f'file:///tmp/pr/{n}.html'); g.wait_for_timeout(600); g.screenshot(path=n+'.png',full_page=True)
