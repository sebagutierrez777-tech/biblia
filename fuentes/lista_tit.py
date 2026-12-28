import json,sys
T=json.load(open('/home/claude/site/pasajes.json'))['p']; a,z=int(sys.argv[1]),int(sys.argv[2])
for b in range(a,z+1):
    print(f'@{b}',' ; '.join(f"{p[1]}:{p[2]} {p[5]}" for p in T if p[0]==b))
