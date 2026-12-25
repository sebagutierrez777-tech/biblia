import re
F='/home/claude/site/index.html'; s=open(F,encoding='utf-8').read()
def fn(n): a=s.index('  function '+n+'(){'); b=s.index('\n  }\n',a)+5; return a,b
def cam(n,L):
    global s; a,b=fn(n); t=s[a:b]
    for x,y in L:
        assert t.count(x)>=1,(n,x[:70]); t=t.replace(x,y,1)
    s=s[:a]+t+s[b:]
def corte(n,x,z,y):
    global s; a,b=fn(n); t=s[a:b]; i=t.index(x); j=t.index(z,i); s=s[:a]+t[:i]+y+t[j:]+s[b:]
