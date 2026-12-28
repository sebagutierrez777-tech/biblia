# csp.py: pone la política de contenido. Solo corren los scripts propios (por su huella) y los de OneSignal. Va DESPUÉS de todo cambio a index.html.
import re,hashlib,base64
p='/home/claude/site/index.html'; s=open(p,encoding='utf8',newline='').read(); assert '\r' not in s
H=["'sha256-%s'"%base64.b64encode(hashlib.sha256(m.group(2).encode()).digest()).decode() for m in re.finditer(r'<script([^>]*)>(.*?)</script>',s,re.S) if 'src=' not in m.group(1)]
assert len(H)>5; mal=re.findall(r'<[a-z][^<>]*\son\w+="',s); assert not mal,('manejador dentro del HTML: la política lo bloquea',mal[:2])
E="https://biblia-escenas.sebastian-a59.workers.dev"; O="https://onesignal.com https://*.onesignal.com"
C="; ".join(["default-src 'self'","script-src 'self' "+" ".join(H)+" "+O,"style-src 'self' 'unsafe-inline' "+O,"img-src 'self' data: blob: https:","media-src 'self' data: blob: https:","font-src 'self' data:",
 "connect-src 'self' data: blob: "+E+" https://firestore.googleapis.com https://identitytoolkit.googleapis.com https://securetoken.googleapis.com https://commons.wikimedia.org https://upload.wikimedia.org https://thumb.wikimedia.org "+O,
 "frame-src https://www.youtube-nocookie.com https://player.vimeo.com https://www.facebook.com "+O,"worker-src 'self' blob: "+O,"manifest-src 'self'","object-src 'none'","base-uri 'none'","form-action 'self'"])
n,k=re.subn(r'(<meta http-equiv="Content-Security-Policy" content=")[^"]*(">)',lambda m:m.group(1)+C+m.group(2),s,count=1); assert k==1
open(p,'w',encoding='utf8',newline='').write(n); print('política:',len(H),'scripts con huella')
