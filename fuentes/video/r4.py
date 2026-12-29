import sys,subprocess
from playwright.sync_api import sync_playwright
a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; paso=len(sys.argv)>5
with sync_playwright() as p:
    B=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']); g=B.new_page(viewport={'width':1920,'height':1080},device_scale_factor=2); g.on('pageerror',lambda e:print('ERR',e)); g.on('console',lambda m:print(m.text)); g.goto('file:///home/claude/video/v4.html#'+sys.argv[4]); g.evaluate("Promise.all(Q).then(()=>document.fonts.ready).then(()=>0)")
    if paso:
        for t in sys.argv[5:]: g.evaluate("t=>R(t)",float(t)); g.wait_for_timeout(60); g.screenshot(path=f'/tmp/v4_{t}.jpg',type='jpeg',quality=90)
        sys.exit()
    f=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -framerate 30 -c:v mjpeg -i - -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p -profile:v high -level 5.1 -g 60 -r 30 {o}.tmp.mp4',shell=True,stdin=subprocess.PIPE)
    for i in range(a,b): g.evaluate("t=>R(t)",i/30); f.stdin.write(g.screenshot(type='jpeg',quality=93))
    f.stdin.close(); 
    if f.wait()==0: import os; os.rename(o+'.tmp.mp4',o+'.mp4'); print('ok',o)
