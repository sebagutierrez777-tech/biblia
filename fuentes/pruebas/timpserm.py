# Importa sermones Word reales, los presenta y comprueba que ninguna pantalla se corta y que no se pierde texto. args: docx...
import sys,zipfile,io,re
from playwright.sync_api import sync_playwright
F=sys.argv[1:]; import os; TM=os.environ.get('TM','o')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for n,f in enumerate(F):
      for (w,h,fs,ft) in [(393,800,38,'n'),(393,800,26,'d'),(1280,720,34,'s')]:
        c=b.new_context(viewport={'width':w,'height':h},has_touch=w<500,service_workers='block',accept_downloads=True)
        c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.presFs','%d');localStorage.setItem('biblia.presFuente','\"%s\"');localStorage.setItem('biblia.presTema','\"%s\"')"%(fs,ft,TM))
        g=c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:200])); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(4500)
        g.evaluate("document.querySelector('nav [data-tab=vMore]').click()"); g.wait_for_timeout(500)
        g.evaluate("var x=document.createElement('button');x.dataset.mas='impserm';document.querySelector('#vMore').appendChild(x);x.click()"); g.wait_for_timeout(500)
        g.set_input_files('#impF',f); g.wait_for_timeout(900); g.evaluate("document.querySelector('[data-imp=an]').click()"); g.wait_for_timeout(300)
        if w==393 and fs==26: g.screenshot(path='/tmp/q/imp%d.png'%n)
        g.evaluate("document.querySelector('[data-imp=gd]').click()"); g.wait_for_timeout(800)
        g.evaluate("document.querySelector('[data-msk]').click()"); g.wait_for_timeout(2500); g.evaluate("document.querySelector('[data-ppres]').click()"); g.wait_for_timeout(500)
        st=lambda:g.evaluate("(()=>{const c=document.querySelector('.pres-c'),a=c.firstElementChild.getBoundingClientRect(),z=c.lastElementChild.getBoundingClientRect(),r=c.getBoundingClientRect();return [document.querySelector('.pres-n').textContent,c.querySelector('small').innerText,(c.querySelector('p')||{}).textContent||'',c.scrollHeight-c.clientHeight,a.top>=r.top-1&&z.bottom<=r.bottom+1]})()")
        T={};K=[];pan=0;mal=0;prev=None
        while 1:
            s=st()
            if (s[0],s[1])==prev: break
            prev=(s[0],s[1]);pan+=1
            if not s[4] or s[3]>1: mal+=1; print('  cortada',s[0],s[1],s[3])
            T[s[0]]=T.get(s[0],'')+s[2]
            if pan==5: g.screenshot(path='/tmp/q/p%d_%d_%d.png'%(n,w,fs))
            k=s[1].split(' · PARTE')[0].split(' · parte')[0]
            if k not in K:K.append(k)
            g.evaluate("document.querySelector('[data-pnv=\"1\"]').click()"); g.wait_for_timeout(15)
        O=g.evaluate("(()=>{const M=JSON.parse(localStorage.getItem('biblia.predMis')),o=Object.values(M)[0];return [o.intro,...o.pts.map(x=>x[2]),o.apl,o.res||'',o.llamado]})()")
        N=lambda x:re.sub(r'[\s•\-*_]+','',x); J=N(''.join(T.values())); falta=[x[:40] for q in O for x in q.split('\n') if N(x) not in J]
        # volver atrás una pantalla desde el final
        g.evaluate("document.querySelector('[data-pnv=\"-1\"]').click()"); at=st()
        print(f[-32:],w,fs,ft,'diapositivas',len(T),'pantallas',pan,'cortadas',mal,'texto perdido',falta,K if w>1000 else '', 'atrás:',at[0],at[1])
        if w>1000:
            g.evaluate("document.querySelector('[data-pxx]').click()")
            for q in('pdf','pptx'):
                g.evaluate("document.querySelector('[data-pexp]').click()")
                g.evaluate("q=>document.querySelector('#predPdfM [data-q='+q+']').click()",q); g.wait_for_selector('#predPdfM [data-a=dl]',timeout=60000)
                with g.expect_download(timeout=60000) as d: g.click('#predPdfM [data-a=dl]')
                d.value.save_as('/tmp/q/s%d.%s'%(n,q))
        c.close()
