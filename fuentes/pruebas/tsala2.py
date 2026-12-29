import sys,json,re; sys.path.insert(0,'/home/claude/b3/pruebas')
from fsfalso import FS; from playwright.sync_api import sync_playwright
from PIL import Image
f=FS(); QUE=sys.argv[1] if len(sys.argv)>1 else 'cs'; O='/tmp/v1/'
S=lambda k,v:f"localStorage.setItem('biblia.{k}',{json.dumps(json.dumps(v))});"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def abre(uid,n,w=390,h=844,t=True,q='',sub=''):
        c=b.new_context(viewport={'width':w,'height':h},has_touch=t,is_mobile=t,device_scale_factor=1.5 if t else 1,service_workers='block'); f.en(c)
        c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');"+S('rkAuth',dict(uid=uid,id='t',rt='r',exp=9e15))+S('duNombre',n))
        g=c.new_page(); g.on('pageerror',lambda e:print('ERR',n,str(e)[:400])); g.on('dialog',lambda d:d.accept()); g.goto('http://localhost:8861/index.html'+q); g.wait_for_timeout(2500); g.add_style_tag(content='.reg,.pr-cel,.ini{display:none!important}')
        if sub: g.evaluate("(s)=>{document.querySelector('nav [data-tab=vMore]').click();var x=document.createElement('button');x.dataset.mas=s;document.querySelector('#vMore').appendChild(x);x.click()}",sub); g.wait_for_timeout(1500)
        return g
    def bien(g,acierta=True):
        return g.evaluate("""a=>{var V=window.__vv&&0;var B=[...document.querySelectorAll('#crQ [data-cro]')];if(!B.length||B.some(x=>x.classList.contains('good')))return 0;return 1}""",acierta)
    H=abre('hosthost','Sebastián',sub='sala'); H.click('[data-sln="5"]'); H.click('[data-vvcrea]'); H.wait_for_timeout(900); cod=re.sub(r'\s','',H.inner_text('.vv-c'))
    T=abre('telefono1','Génesis',q='?vivo='+cod); T.wait_for_timeout(3500); H.wait_for_timeout(2600); H.evaluate("document.querySelector('.sl-yt').scrollIntoView({block:'center'})"); H.wait_for_timeout(300); H.screenshot(path=O+'d1.png')
    H.click('[data-slsig]'); H.wait_for_timeout(2500); T.wait_for_timeout(1500); H.evaluate("document.getElementById('main').scrollTop=0"); H.screenshot(path=O+'d2.png'); T.screenshot(path=O+'d3.png')
    H.locator('[data-slyo]').nth(1).click(); H.wait_for_timeout(700); H.screenshot(path=O+'d4.png'); T.locator('[data-slo]').nth(0).click(); T.wait_for_timeout(500); T.screenshot(path=O+'d5.png'); H.wait_for_timeout(3000); H.screenshot(path=O+'d6.png'); print(H.inner_text('.sl-t3'))
    S=Image.new('RGB',(6*395,844),'gray')
    for i in range(6): S.paste(Image.open(O+f'd{i+1}.png').convert('RGB').resize((390,844)),(i*395,0))
    S.save('/tmp/dd.jpg',quality=88)
