# costura.py CARPETA: revisa que cada video nuevo se repita sin salto. Imprime SALTA (no integrar) y deja /tmp/buenas.json con las que pasan de día y de noche
import cv2,sys,os,json; from concurrent.futures import ProcessPoolExecutor
D=sys.argv[1]
def f(k):
    r=[]
    for m in 'dn':
        c=cv2.VideoCapture(f'{D}/{k}-{m}.mp4'); F=[]
        while True:
            o,q=c.read()
            if not o: break
            F.append(cv2.GaussianBlur(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),(0,0),1.5))
        if len(F)<90: return k,False,'corto'
        g=lambda a,b:float((cv2.absdiff(a,b)>12).mean()*100); s=g(F[-1],F[0]); M=max(g(a,b) for a,b in zip(F,F[1:])); r.append((round(s,2),round(M,2)))
    return k,all(s<=max(.25,M*1.3) or s<1.5 for s,M in r),r
if __name__=='__main__':
    cv2.setNumThreads(1); K=sorted({x.rsplit('-',1)[0] for x in os.listdir(D) if x.endswith('.mp4')}); R=list(ProcessPoolExecutor(os.cpu_count()).map(f,K)); json.dump([k for k,o,_ in R if o],open('/tmp/buenas.json','w')); print(len(K),'revisadas,',sum(o for _,o,_ in R),'pasan'); [print('SALTA',k,r) for k,o,r in R if not o]
