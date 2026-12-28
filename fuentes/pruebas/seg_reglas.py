# Prueba de seguridad de las reglas reales. Solo crea fichas propias de prueba y las borra. No imprime datos de nadie.
import json,time,urllib.request as R,urllib.error as E,secrets,re
KEY=re.search(r'FB = \{ key: "([^"]+)"',open('/home/claude/site/index.html',encoding='utf8').read()).group(1)
P='projects/biblia-multiversion-305f2/databases/(default)/documents'; B='https://firestore.googleapis.com/v1/'+P
def req(m,u,b=None,t=None):
    h={'Content-Type':'application/json','Referer':'https://sebagutierrez777-tech.github.io/biblia/'}
    if t: h['Authorization']='Bearer '+t
    try:
        with R.urlopen(R.Request(u,method=m,headers=h,data=json.dumps(b).encode() if b is not None else None),timeout=25) as r: return r.status,json.loads(r.read() or b'{}')
    except E.HTTPError as e:
        x=e.read()
        try: j=json.loads(x); j=j[0] if isinstance(j,list) else j; return e.code,{'st':j.get('error',{}).get('status'),'ms':j.get('error',{}).get('message','')[:90]}
        except Exception: return e.code,{'st':x[:80].decode('latin1')}
def nuevo():
    c,j=req('POST','https://identitytoolkit.googleapis.com/v1/accounts:signUp?key='+KEY,{'returnSecureToken':True})
    if c!=200: raise SystemExit(('sin sesión',c,j))
    return j['localId'],j['idToken']
def v(x): return {'integerValue':str(x)} if isinstance(x,int) else {'arrayValue':{'values':[v(i) for i in x]} if x else {}} if isinstance(x,list) else {'stringValue':x}
def pon(p,o,t,crear=True):
    q='&'.join('updateMask.fieldPaths='+k for k in o); q+='&currentDocument.exists='+('true' if not crear else 'false')
    return req('PATCH',B+p+'?'+q,{'fields':{k:v(x) for k,x in o.items()}},t)
def lista(p,col,t): return req('POST',B+p+':runQuery',{'structuredQuery':{'from':[{'collectionId':col}],'select':{'fields':[{'fieldPath':'__name__'}]},'limit':1}},t)
def grupo(col,t): return req('POST',B+':runQuery',{'structuredQuery':{'from':[{'collectionId':col,'allDescendants':True}],'select':{'fields':[{'fieldPath':'__name__'}]},'limit':1}},t)
BORRA=[]
def r(n,res,esperado):
    ok=res[0]==200; bien=ok==(esperado=='sí'); print(('BIEN ' if bien else 'OJO  ')+n+': '+('permitido' if ok else 'rechazado %s %s'%(res[0],res[1].get('st')))+(' (%s)'%res[1].get('ms') if not ok and not bien else '')); return ok
if __name__=='__main__':
    (a,ta),(b,tb)=nuevo(),nuevo(); T=int(time.time()*1000); z=secrets.token_hex(3).upper()
    try:
        for c in ('respaldos','pub','grupos','duelos','nreac','otra_cosa'): 
            x=lista('',c,ta); r('listar '+c,x,'no'); 
            if x[0]==200: print('      hay fichas:',any('document' in q for q in x[1]))
        for c in ('m','x','f','respaldos'): r('listar '+c+' de todos los grupos',grupo(c,ta),'no')
        # perfil
        p='/jugadores/'+a; base=dict(n='Prueba',l='Prueba',t=1,rep=[])
        if r('crear mi perfil',pon(p,base,ta),'sí'): BORRA.append((p,ta))
        r('B cambia el nombre del perfil de A',pon(p,{'n':'Otro'},tb,False),'no'); r('B borra el perfil de A',req('DELETE',B+p,None,tb),'no')
        r('foto con código',pon(p,{'f':'x" onerror="alert(1)'},ta,False),'no'); r('foto grande (200 KB)',pon(p,{'f':'data:image/jpeg;base64,'+'A'*200000},ta,False),'no')
        r('nombre con código',pon(p,{'n':'<img src=x>'},ta,False),'no'); r('puntos imposibles',pon(p,{'t':999999999},ta,False),'no'); r('puntos como texto',pon(p,{'t':'<b>'},ta,False),'no'); r('campo extra',pon(p,{'zz':'x'},ta,False),'no')
        r('B crea perfil a nombre de otro',pon('/jugadores/zz'+z,base,tb),'no')
        # oración
        o='/oracion/'+a+'_prueba'+z.lower(); od=dict(n='Prueba',l='',t='Prueba interna de seguridad',c=T-30*86400000,x=0,u=a,pr=[],am=[],gl=[],rep=[],ok=0)
        ok=pon(o,od,ta); 
        if ok[0]==200: BORRA.append((o,ta))
        print('     petición con fecha antigua:',ok[0])
        if ok[0]!=200: print('     (no se crea una actual para no ensuciar la comunidad)')
        else:
            r('B cambia el texto de A',pon(o,{'t':'cambiado aquí'},tb,False),'no'); r('B borra la petición de A',req('DELETE',B+o,None,tb),'no'); r('B mete reportes falsos (tres)',pon(o,{'rep':['1','2','3']},tb,False),'no')
        r('petición a nombre de otro',pon('/oracion/'+a+'_x'+z.lower(),{**od,'u':a},tb),'no')
        # grupos
        g='/grupos/'+'ZZ'+z[:4]
        if r('crear grupo de prueba',pon(g,dict(nm='Prueba interna',bk=1,o=a,c=T),ta),'sí'):
            BORRA.append((g,ta)); m=g+'/m/'+a
            if r('ficha propia',pon(m,dict(n='Prueba',l='',d=0,u=T),ta),'sí'): BORRA.insert(0,(m,ta))
            r('B escribe la ficha de A',pon(m,{'n':'Otro'},tb,False),'no'); r('B borra la ficha de A',req('DELETE',B+m,None,tb),'no'); r('B cambia de dueño el grupo',pon(g,{'o':b},tb,False),'no'); r('B borra el grupo',req('DELETE',B+g,None,tb),'no')
            r('B crea una actividad sin ser encargado',pon(g+'/x/p1',dict(ty='tarea',t='Prueba',d='',c=T,u=b),tb),'no'); r('avance como texto',pon(m,{'d':'<b>'},ta,False),'no'); r('ficha gigante',pon(m,{'a':'A'*50000},ta,False),'no')
        r('grupo a nombre de otro',pon('/grupos/ZY'+z[:4],dict(nm='Prueba',bk=1,o=a,c=T),tb),'no')
        # duelos
        d='/duelos/ZZ'+z[:2]; dd=dict(j='trivia',h=a,hn='Prueba',est='espera',c=T)
        x=pon(d,dd,ta); print('     duelo de prueba:',x[0],x[1].get('st',''))
        if x[0]==200:
            BORRA.append((d,ta)); r('un tercero borra el duelo de A',req('DELETE',B+d,None,tb),'no')
        # respaldos
        s='/respaldos/ZZ'+z; x=pon(s,dict(d='{}',c=T,v=1),ta); print('     respaldo de prueba:',x[0],x[1].get('st',''))
        if x[0]==200:
            BORRA.append((s,ta)); r('B borra un respaldo sabiendo el código',req('DELETE',B+s,None,tb),'no')
        # noticias y publicadores
        h=secrets.token_hex(32); n='/noticias/zzprueba'+z.lower(); nd=dict(t='Prueba interna',x='Prueba interna',c=T-90*86400000,ex=T-86400000,n='Prueba',k='Prueba',h=h,s='p4')
        if r('publicar noticia con código inventado (ya vencida)',pon(n,nd,ta),'no'): BORRA.append((n,ta))
        q='/pub/'+h
        if r('nombrarme publicador',pon(q,dict(n='Prueba',k='Prueba',on=1),ta),'no'):
            BORRA.append((q,ta)); 
            if pon(n,nd,ta)[0]==200: print('OJO  publicador inventado publica noticias'); BORRA.insert(0,(n,ta))
        x=req('POST',B+':runQuery',{'structuredQuery':{'from':[{'collectionId':'noticias'}],'select':{'fields':[{'fieldPath':'h'}]},'limit':5}},ta)
        print('     las noticias muestran la huella del publicador:',x[0]==200 and any('h' in i.get('document',{}).get('fields',{}) for i in x[1]))
    finally:
        for p,t in BORRA: c,_=req('DELETE',B+p,None,t); c2,_=req('GET',B+p,None,t); print('limpieza',p.split('/')[1],c,'queda' if c2==200 else 'borrado')
        for t in (ta,tb): print('cuenta de prueba borrada',req('POST','https://identitytoolkit.googleapis.com/v1/accounts:delete?key='+KEY,{'idToken':t})[0])
