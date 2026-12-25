# duelo.py modos… : dos celulares simulados con un Firestore de mentira juegan el duelo completo
import asyncio,sys,json,re,random
from playwright.async_api import async_playwright
from PIL import Image
D={}; U=[0]
async def fs(route):
    q=route.request; m=q.method; p=q.url.split('/documents')[1].split('?')[0]; H={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'*'}
    if m=='OPTIONS': return await route.fulfill(status=204,headers=H)
    if ':' in p or 'runQuery' in q.url: return await route.fulfill(status=200,headers=H,json=[])
    if m=='GET': return await route.fulfill(status=200 if p in D else 404,headers=H,json={'fields':D[p]} if p in D else {})
    if m=='DELETE': D.pop(p,None); return await route.fulfill(status=200,headers=H,json={})
    ex='exists=true' in q.url; ne='exists=false' in q.url
    if (ex and p not in D) or (ne and p in D): return await route.fulfill(status=409,headers=H,json={'error':1})
    D.setdefault(p,{}).update(json.loads(q.post_data)['fields']); await route.fulfill(status=200,headers=H,json={'fields':D[p]})
async def au(route):
    U[0]+=1; H={'access-control-allow-origin':'*','access-control-allow-headers':'*'}
    if route.request.method=='OPTIONS': return await route.fulfill(status=204,headers=H)
    await route.fulfill(status=200,headers=H,json={'localId':'u%d'%U[0],'idToken':'t','refreshToken':'r','expiresIn':'3600'})
async def pag(b,n,E):
    c=await b.new_context(viewport={'width':400,'height':860},device_scale_factor=1.25,service_workers='block',is_mobile=True,has_touch=True); await c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.duNombre','\"%s\"')"%n)
    g=await c.new_page(); g.on('pageerror',lambda e:E.append(n+': '+str(e)[:140])); await g.route('**/firestore.googleapis.com/**',fs); await g.route('**/identitytoolkit.googleapis.com/**',au); await g.route('**/securetoken.googleapis.com/**',au)
    await g.goto('http://localhost:8861/index.html'); await g.wait_for_timeout(3500); await g.add_style_tag(content='.pr-cel,#toast{display:none!important}'); await g.evaluate("document.querySelectorAll('nav button')[3].click()"); await g.wait_for_timeout(400); await g.locator('[data-mas="juegos"]').first.click(); await g.wait_for_timeout(500); await g.locator('[data-mas="duelo"]').first.click(); await g.wait_for_timeout(1500); return g
async def juega(g,m,i):
    """un toque según lo que haya en pantalla; i=0 juega bien, i=1 a veces falla"""
    await g.evaluate("""([m,i])=>{const q=s=>[...document.querySelectorAll('#vMore '+s)].filter(b=>!b.disabled);
     if(q('[data-dusig]').length){return}
     let L=q('[data-duo]'); if(L.length){L[Math.floor(Math.random()*L.length)].click();return}
     L=q('[data-dul]'); if(L.length){L.sort((a,b)=>+a.dataset.dul-+b.dataset.dul);L[(i&&Math.random()<.2&&L[1])?1:0].click();return}
     L=q('[data-dum]').filter(b=>!b.classList.contains('up')); if(L.length){window.__v=window.__v||0;const P=window.__P;let a=q('[data-dum].up:not(.ok)')[0];let t;if(a){t=L.find(b=>{const T=x=>x.querySelector('.mj-b').textContent.trim();return P[T(b)]===T(a)||P[T(a)]===T(b)})} (t&&Math.random()<.75?t:L[Math.floor(Math.random()*L.length)]).click();return}
     L=q('[data-pi]'); if(L.length){const r=L.filter(b=>b.dataset.pi!=='mas');(Math.random()<.25&&q('[data-pi=mas]')[0]||r[Math.floor(Math.random()*r.length)]).click();return}
     }""",[m,i])
    if m in('estrellas','simon') and not (i and random.random()<.3):
        for _ in range(6 if m=='estrellas' else 1):
            await g.evaluate("""(m)=>{const tap=(el)=>{if(!el)return;const r=el.getBoundingClientRect(),o={bubbles:true,cancelable:true,clientX:r.x+r.width/2,clientY:r.y+r.height/2,pointerId:1};el.dispatchEvent(new PointerEvent('pointerdown',o))};
              if(m==='simon'){const M=document.querySelector('#duaM');if(!M)return;window.__sq=window.__sq||[];if(!window.__ob){window.__ob=1;setInterval(()=>{const M=document.querySelector('#duaM');if(!M)return;const on=[...document.querySelectorAll('.dua-pad')].findIndex(p=>p.classList.contains('on'));if(/Mira/.test(M.textContent)){if(window.__m!=='mira'){window.__m='mira';window.__sq=[];window.__l=-1}if(on>=0&&window.__l!==on)window.__sq.push(on);window.__l=on}else window.__m='toca'},40)}
                if(/turno/.test(M.textContent)&&window.__sq.length)tap(document.querySelectorAll('.dua-pad')[window.__sq.shift()]);return}
              const L=[...document.querySelectorAll('.dua-o:not(.n)')].filter(e=>!e.hidden);tap(L[0]);}""",m); await g.wait_for_timeout(60)
async def main():
    J=json.load(open('/home/claude/site/juegos.json')); P={a:b for a,b in J['parejas']}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
        for m in sys.argv[1:]:
            E=[]; D.clear(); A,B=await asyncio.gather(pag(b,'Ana',E),pag(b,'Beto',E))
            for g in (A,B): await g.evaluate("P=>{window.__P=P}",P)
            await A.locator(f'[data-ducrear="{m}"]').click(); await A.wait_for_timeout(1500); cod=''.join(await A.locator('.du-code i').all_text_contents()); await A.screenshot(path=f'/tmp/pv/d_{m}_0.png')
            await B.locator('#duCod').fill(cod); await B.locator('[data-duunir]').click(); await A.wait_for_timeout(6500); f=1; res=['','']
            for t in range(260):
                await asyncio.gather(juega(A,m,0),juega(B,m,1)); await A.wait_for_timeout(500 if m not in('memoria',) else 380)
                if t in (1,4,9) : await A.screenshot(path=f'/tmp/pv/d_{m}_{f}.png'); f+=1
                res=[await g.evaluate("()=>{const r=document.querySelector('.du-res');return r?r.querySelector('b,h3').innerText+' '+document.querySelector('.du-fin').innerText.replace(/\\n/g,' '):''}") for g in (A,B)]
                if all(res): break
            await A.wait_for_timeout(500); await A.screenshot(path=f'/tmp/pv/d_{m}_4.png'); await B.screenshot(path=f'/tmp/pv/d_{m}_5.png'); print(m,cod,'pasos',t,res,'errores',E,flush=True); await A.context.close(); await B.context.close()
        await b.close()
asyncio.run(main())
