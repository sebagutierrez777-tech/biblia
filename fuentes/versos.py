import json,sys
b=json.load(open('/home/claude/site/data/rvr1960.json'))
i=int(sys.argv[1])
for a in sys.argv[2:]:
    c,r=a.split(':'); p,z=(r.split('-')+[r])[:2]; x=b[i]; x=x[1] if isinstance(x[0],str) else x
    print(c,' '.join(f'{n}.{x[int(c)-1][n-1]}' for n in range(int(p),min(int(z),len(x[int(c)-1]))+1)))
