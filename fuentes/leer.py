import json,sys
b,a,z=map(int,sys.argv[1:4]); T=json.load(open('/home/claude/site/data/rvr1960.json'))[b]
for c in range(a-1,z): print('[%d]'%(c+1),' '.join(f'{i+1} {v}'.replace('\n',' ') for i,v in enumerate(T[c])))
