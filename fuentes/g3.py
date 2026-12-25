import json,random,math,os
O='/home/claude/b3/out/'
CSS3D='''.es-gl.u:after{bottom:auto;top:-6px;border-top:0;border-bottom:6px solid rgba(255,255,255,.95)}:root[data-modo="noche"] .es-gl.u:after{border-bottom-color:rgba(20,27,46,.95)}.es-3d{position:relative;overflow:hidden;border-radius:12px;aspect-ratio:5/2;background:#1a2338}.e3-m{position:absolute;inset:0;transform-origin:var(--o,50% 60%);animation:e3z 24s ease-in-out infinite alternate;will-change:transform}.e3-b{position:absolute;inset:0;background:var(--ed) center/cover no-repeat}:root[data-modo="noche"] .e3-b{background-image:var(--en)}.e3-v{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .6s;pointer-events:none}.e3-v.on{opacity:1}.es-3d .es-rl{position:absolute;inset:0;width:100%;height:100%;border-radius:0}.e3-n{display:none}:root[data-modo="noche"] .e3-n{display:inline}:root[data-modo="noche"] .e3-d{display:none}@keyframes e3z{from{transform:scale(1.005)}to{transform:scale(1.075)}}.e3f{transform-box:fill-box;transform-origin:50% 100%;animation:e3f .9s ease-in-out infinite}.e3f2{animation-duration:.63s;animation-direction:reverse}@keyframes e3f{0%,100%{transform:scale(1,1) skewX(0)}22%{transform:scale(.9,1.1) skewX(4deg)}48%{transform:scale(1.07,.92) skewX(-3deg)}74%{transform:scale(.94,1.06) skewX(-5deg)}}.e3g{animation:e3g 2.1s ease-in-out infinite;mix-blend-mode:screen}@keyframes e3g{0%,100%{opacity:.72}35%{opacity:1}60%{opacity:.8}80%{opacity:.95}}.e3s{animation:e3s 6s ease-in-out infinite;mix-blend-mode:screen}@keyframes e3s{0%,100%{opacity:.35}50%{opacity:.95}}.e3p{animation:e3p 7s linear infinite;opacity:0}@keyframes e3p{0%{transform:translate(0,0);opacity:0}15%{opacity:.9}80%{opacity:.6}100%{transform:translate(var(--x,12px),var(--y,-46px));opacity:0}}.e3t{animation:e3t 3.4s ease-in-out infinite}@keyframes e3t{0%,100%{opacity:.1}50%{opacity:1}}.e3w{animation:e3w 4.2s ease-in-out infinite;mix-blend-mode:screen}@keyframes e3w{0%,100%{opacity:0;transform:translateX(-5px)}50%{opacity:.75;transform:translateX(5px)}}.e3l{opacity:0;animation:e3l 9s linear infinite;mix-blend-mode:screen}@keyframes e3l{0%,61%,63.5%,66%,100%{opacity:0}61.6%{opacity:1}62.4%{opacity:.25}64.2%{opacity:.95}65%{opacity:.5}}.e3r{animation:e3r 3.2s linear infinite}@keyframes e3o{to{transform:rotate(360deg)}}.e3o{animation:e3o .8s linear infinite}@keyframes e3r{from{stroke-dashoffset:120}to{stroke-dashoffset:0}}.e3h{transform-box:fill-box;transform-origin:50% 100%;animation:e3h 8s ease-out infinite;opacity:0}@keyframes e3h{0%{transform:translate(0,0) scale(.5);opacity:0}18%{opacity:.5}100%{transform:translate(16px,-74px) scale(2.3);opacity:0}}.e3b{animation:e3b 34s linear infinite}@keyframes e3b{from{transform:translateX(-90px)}to{transform:translateX(690px)}}.e3b path{transform-box:fill-box;transform-origin:50% 50%;animation:e3bw .7s ease-in-out infinite alternate}@keyframes e3bw{from{transform:scaleY(1)}to{transform:scaleY(.25)}}'''
R=lambda x:('%.1f'%x).rstrip('0').rstrip('.')
def flame(p,x,y,h,i,s=1):
    w=h*.36; d=f'animation-delay:-{i*.37:.2f}s'
    P=lambda k,q:f'M{R(x)},{R(y)} c{R(-w*k)},{R(-h*.06*q)} {R(-w*1.15*k)},{R(-h*.36*q)} {R(-w*.55*k)},{R(-h*.60*q)} c{R(w*.12*k)},{R(h*.12*q)} {R(w*.22*k)},{R(h*.12*q)} {R(w*.30*k)},{R(h*.02*q)} c{R(w*.02*k)},{R(-h*.16*q)} {R(w*.10*k)},{R(-h*.32*q)} {R(w*.36*k)},{R(-h*.44*q)} c{R(w*.05*k)},{R(h*.20*q)} {R(w*.60*k)},{R(h*.30*q)} {R(w*.72*k)},{R(h*.58*q)} c{R(w*.10*k)},{R(h*.26*q)} {R(-w*.35*k)},{R(h*.42*q)} {R(-w*.83*k)},{R(h*.44*q)}Z'
    hl=f'<circle cx="{R(x)}" cy="{R(y-h*.4)}" r="{R(h*3.1*s)}" fill="url(#{p}g)" class="e3g" style="{d}"/>' if s else ''
    return hl+f'<path d="{P(1,1)}" fill="url(#{p}f)" class="e3f" style="{d}" opacity=".92"/><path d="{P(.58,.66)}" fill="#fff1bd" class="e3f e3f2" style="{d}"/>'
def motes(n,x0,x1,y0,y1,seed,col='#ffe9b8',r=(.5,1.1),dx=(-10,22),dy=(-50,-18),dur=(6,11)):
    q=random.Random(seed); return ''.join(f'<circle cx="{R(q.uniform(x0,x1))}" cy="{R(q.uniform(y0,y1))}" r="{R(q.uniform(*r)+.04)}" fill="{col}" class="e3p" style="--x:{q.uniform(*dx):.0f}px;--y:{q.uniform(*dy):.0f}px;animation-duration:{q.uniform(*dur):.1f}s;animation-delay:-{q.uniform(0,11):.1f}s"/>' for _ in range(n))
def stars(n,x0,x1,y0,y1,seed):
    q=random.Random(seed); return ''.join(f'<circle cx="{R(q.uniform(x0,x1))}" cy="{R(y0+(y1-y0)*q.random()**1.3)}" r="{q.choice([.5,.6,.8,1])}" fill="#fff" class="e3t" style="animation-delay:-{q.uniform(0,3.4):.1f}s;animation-duration:{q.uniform(2.4,5):.1f}s"/>' for _ in range(n))
def shimmer(n,x0,x1,y0,y1,seed,col='#dff3f5',L=(8,34)):
    q=random.Random(seed); o=''
    for _ in range(n):
        y=q.uniform(y0,y1); l=q.uniform(*L)*(.4+.6*(y-y0)/(y1-y0+.1)); x=q.uniform(x0,x1-l); o+=f'<path d="M{R(x)},{R(y)} q{R(l/2)},{R(-1.4)} {R(l)},0" stroke="{col}" stroke-width="{R(.6+.8*(y-y0)/(y1-y0+.1))}" stroke-linecap="round" fill="none" class="e3w" style="animation-delay:-{q.uniform(0,4):.1f}s"/>'
    return o
def halo(p,x,y,r,cls='e3s',k='h',d=0): return f'<circle cx="{R(x)}" cy="{R(y)}" r="{R(r)}" fill="url(#{p}{k})" class="{cls}" style="animation-delay:-{d}s"/>'
def rays(p,x,y,L,n,a0,a1,seed,w=.05,k='r'):
    q=random.Random(seed); o=''
    for i in range(n):
        a=math.radians(a0+(a1-a0)*(i+.5)/n+q.uniform(-4,4)); ww=q.uniform(.6,1.7)*w; l=L*q.uniform(.7,1.05); o+=f'<path d="M{R(x)},{R(y)} L{R(x+l*math.cos(a-ww))},{R(y+l*math.sin(a-ww))} L{R(x+l*math.cos(a+ww))},{R(y+l*math.sin(a+ww))}Z" fill="url(#{p}{k})" class="e3s" style="animation-duration:{q.uniform(4,8):.1f}s;animation-delay:-{q.uniform(0,8):.1f}s"/>'
    return f'<g style="filter:blur(2.6px)">{o}</g>'
def birds(y,s=1,d=0,n=4): return f'<g class="e3b" style="animation-delay:-{d}s"><g transform="translate(0,{y}) scale({s})" fill="none" stroke="#2b2f3a" stroke-width="1.3" stroke-linecap="round">'+''.join(f'<path d="M{x},{yy} q4,-5 7,0 q3,-5 7,0" style="animation-delay:-{i*.23:.2f}s"/>' for i,(x,yy) in enumerate([(0,0),(17,7),(-15,9),(34,15),(-32,16)][:n]))+'</g></g>'
def smoke(p,x,y,n=4,s=1): return ''.join(f'<ellipse cx="{R(x)}" cy="{R(y)}" rx="{R(9*s)}" ry="{R(8*s)}" fill="url(#{p}s)" class="e3h" style="animation-delay:-{i*8/n:.1f}s"/>' for i in range(n))
def J(k,m): return json.load(open(f'{O}{k}_{m}.json'))
_NP={}
def tapada(k,m,a,b):
    """True si una figura más cercana a la cámara tapa la llama"""
    import numpy as np
    f=f'/home/claude/b3/pas/{k}_{m}.npz'
    if len(a)<3 or not os.path.exists(f): return False
    if (k,m) not in _NP: d=np.load(f); _NP[(k,m)]=(d['idx'],d['pos'],d['vm'],float(d['f']))
    idx,pos,vm,fo=_NP[(k,m)]; H,W=idx.shape; z0=fo/2/max(a[2],1e-3); n=t=0
    for q in (.15,.45,.8):
        x=int(a[0]*W/600); y=int((a[1]+(b[1]-a[1])*q)*H/240)
        if not (0<=x<W and 0<=y<H): continue
        n+=1; zc=-(pos[y,x]@vm[2,:3]+vm[2,3])
        if idx[y,x]>=1000 and zc<z0-.12: t+=1
    return n>0 and t/n>.4
def scene(k,p,day='',night='',o='50% 60%',defs='',skip=(),fh=1,alt=''):
    G={}
    for m in 'dn':
        j=J(k,m); g=''
        for i,(a,b) in enumerate(zip(j.get('fuego',[]),j.get('fh',[]))):
            if (m,i) in skip or i in skip or tapada(k,m,a,b): continue
            h=max(3.0,(a[1]-b[1])*1.12*fh); g+=flame(p,a[0],a[1],h,i,(1 if m=='n' else .55)*(1 if len(j['fuego'])<9 else .55 if i%4==0 else 0))
            if h>12: g+=motes(5,a[0]-4,a[0]+4,a[1]-h,a[1]-h*.5,i+5,'#ffb45a',(.4,.8),(-8,10),(-44,-20),(2.2,4.5))
        G[m]=g+(day if m=='d' else night)
    D=f'<defs><radialGradient id="{p}g"><stop offset="0" stop-color="#ffb14f" stop-opacity=".62"/><stop offset=".35" stop-color="#ff8a2a" stop-opacity=".22"/><stop offset="1" stop-color="#ff7a1a" stop-opacity="0"/></radialGradient><linearGradient id="{p}f" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ffdf8a"/><stop offset=".4" stop-color="#ffab3d"/><stop offset="1" stop-color="#ff6a1c" stop-opacity=".55"/></linearGradient><radialGradient id="{p}h"><stop offset="0" stop-color="#fff3cf" stop-opacity=".8"/><stop offset=".4" stop-color="#ffd487" stop-opacity=".3"/><stop offset="1" stop-color="#ffc060" stop-opacity="0"/></radialGradient><radialGradient id="{p}s"><stop offset="0" stop-color="#d8d4cc" stop-opacity=".55"/><stop offset="1" stop-color="#d8d4cc" stop-opacity="0"/></radialGradient>{defs}</defs>'
    return f'<div class="es-3d" data-k="{k}" style="--ed:url(img/esc/{k}-d.webp);--en:url(img/esc/{k}-n.webp)"><div class="e3-m" style="--o:{o}"><div class="e3-b"></div><svg class="es-rl" viewBox="0 0 600 240" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{alt}">{D}<g class="e3-d">{G["d"]}</g><g class="e3-n">{G["n"]}</g></svg></div></div>'
def rgrad(i,x,y,r,c,o): return f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="{R(x)}" cy="{R(y)}" r="{r}"><stop offset="0" stop-color="{c}" stop-opacity="{o}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'

JS3D="""/*3DJS*/(function(){
  if (window.matchMedia && matchMedia("(prefers-reduced-motion:reduce)").matches) return;
  var R = document.documentElement, io = "IntersectionObserver" in window ? new IntersectionObserver(function(es){ es.forEach(function(e){ var v = e.target.querySelector(".e3-v"); e.target.dataset.vis = e.isIntersecting ? 1 : ""; if (!v){ if (e.isIntersecting) pon(e.target); return; } if (e.isIntersecting){ var p = v.play(); if (p && p.catch) p.catch(function(){}); } else v.pause(); }); }, { rootMargin: "120px" }) : null;
  function noche(el){ return el.closest(".noche") || R.getAttribute("data-modo") === "noche"; }
  function pon(el){
    var old = el.querySelector(".e3-v"), v = document.createElement("video"), src = "img/esc/" + el.dataset.k + (noche(el) ? "-n" : "-d") + ".mp4";
    if (old){ if (old.getAttribute("src") === src) return; old.remove(); }
    v.className = "e3-v"; v.muted = true; v.defaultMuted = true; v.loop = true; v.autoplay = true; v.playsInline = true; v.setAttribute("playsinline", ""); v.setAttribute("muted", ""); v.setAttribute("aria-hidden", "true"); v.tabIndex = -1; v.disablePictureInPicture = true;
    v.addEventListener("playing", function(){ v.classList.add("on"); }); v.addEventListener("error", function(){ v.remove(); });
    v.src = src; el.querySelector(".e3-b").after(v); var p = v.play(); if (p && p.catch) p.catch(function(){});
  }
  function busca(){ document.querySelectorAll(".es-3d:not([data-ok])").forEach(function(el){ el.setAttribute("data-ok", "1"); if (io) io.observe(el); else pon(el); }); }
  var t = 0; new MutationObserver(function(){ if (t) return; t = setTimeout(function(){ t = 0; busca(); }, 60); }).observe(document.body, { childList: true, subtree: true });
  new MutationObserver(function(){ document.querySelectorAll(".es-3d[data-ok]").forEach(function(el){ if (el.dataset.vis || !io) pon(el); else { var v = el.querySelector(".e3-v"); if (v) v.remove(); } }); }).observe(R, { attributes: true, attributeFilter: ["data-modo"] });
  busca();
})();/*3DJS*/"""
