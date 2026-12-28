# fsfalso.py: Firestore de mentira en memoria para probar Comunidad, grupos y juegos en vivo sin red
import json,re,time,urllib.parse as U
BASE='/databases/(default)/documents'
class FS:
    def __init__(s): s.D={}; s.n=0; s.log=[]
    def doc(s,p): return {'name':'projects/x'+BASE+p,'fields':s.D[p],'updateTime':time.strftime('%Y-%m-%dT%H:%M:%S.000Z',time.gmtime())}
    def pon(s,p,o): s.D[p]={k:s.v(x) for k,x in o.items()}
    def v(s,x): return {'integerValue':str(x)} if isinstance(x,int) else {'arrayValue':{'values':[s.v(y) for y in x]} if x else {}} if isinstance(x,list) else {'stringValue':x}
    def ruta(s,route):
        q=route.request; u=U.urlparse(q.url); H={'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'*','Access-Control-Allow-Methods':'*'}
        J=lambda o,c=200: route.fulfill(status=c,headers=H,content_type='application/json',body=json.dumps(o))
        if q.method=='OPTIONS': return route.fulfill(status=204,headers=H)
        if 'identitytoolkit' in u.netloc: s.n+=1; return J(dict(localId=f'uid{s.n}',idToken='t',refreshToken='r',expiresIn='3600'))
        if 'securetoken' in u.netloc: return J(dict(user_id='yo',id_token='t',refresh_token='r',expires_in='3600'))
        p=U.unquote(u.path).split(BASE,1)[1]; b=json.loads(q.post_data or '{}') if q.method!='GET' else {}; s.log.append((q.method,p))
        if p.endswith(':runQuery'):
            pa=p[:-9]; col=b['structuredQuery']['from'][0]['collectionId']; w=b['structuredQuery'].get('where'); R=[]
            for k in s.D:
                fw=(w or {}).get('fieldFilter',{}); ok=not(fw.get('op')=='GREATER_THAN' and 'integerValue' in fw['value']) or int(s.D[k].get(fw['field']['fieldPath'],{}).get('integerValue',0))>int(fw['value']['integerValue'])
                if ok and re.fullmatch(re.escape(pa)+'/'+col+'/[^/]+',k): R.append({'document':s.doc(k)})
            return J(R or [{}])
        if p.endswith(':commit'):
            for w in b['writes']:
                if 'transform' in w:
                    k=w['transform']['document'].split(BASE,1)[1]
                    for t in w['transform']['fieldTransforms']:
                        L=s.D[k].setdefault(t['fieldPath'],{'arrayValue':{}})
                        if 'appendMissingElements' in t: L['arrayValue'].setdefault('values',[]).extend(x for x in t['appendMissingElements']['values'] if x not in L['arrayValue'].get('values',[]))
                        elif 'removeAllFromArray' in t: L['arrayValue']['values']=[x for x in L['arrayValue'].get('values',[]) if x not in t['removeAllFromArray']['values']]
                elif 'update' in w: k=w['update']['name'].split(BASE,1)[1]; s.D.setdefault(k,{}).update(w['update']['fields'])
                elif 'delete' in w: s.D.pop(w['delete'].split(BASE,1)[1],None)
            return J({'writeResults':[{}]})
        if p.endswith(':runAggregationQuery'): return J([{'result':{'aggregateFields':{'n':{'integerValue':'0'}}}}])
        if q.method=='GET': return J(s.doc(p)) if p in s.D else J({'error':{'status':'NOT_FOUND'}},404)
        if q.method=='DELETE': s.D.pop(p,None); return J({})
        if q.method=='POST': k=p+'/'+(U.parse_qs(u.query).get('documentId') or ['auto%d'%len(s.D)])[0]; s.D[k]=b.get('fields',{}); return J(s.doc(k))
        if q.method=='PATCH':
            if 'currentDocument.exists=true' in u.query and p not in s.D: return J({'error':{'status':'NOT_FOUND'}},404)
            m=U.parse_qs(u.query).get('updateMask.fieldPaths'); s.D[p]={**s.D.get(p,{}),**b['fields']} if m else b['fields']; return J(s.doc(p))
        return J({},400)
    def en(s,ctx): [ctx.route(f'https://{h}/**',s.ruta) for h in ('firestore.googleapis.com','identitytoolkit.googleapis.com','securetoken.googleapis.com')]
