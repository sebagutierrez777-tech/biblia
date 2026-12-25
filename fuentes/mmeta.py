# mmeta.py: guarda metac.json (datos de cada escena por capítulo) para armac.py
import json; from guion import *
import os
M=json.load(open('/home/claude/b3/metac.json')) if os.path.exists('/home/claude/b3/metac.json') else {}
for k in G:
    if os.path.exists(f'/home/claude/b3/out/{k}_d.json'): M[k]=meta(k)
json.dump(M,open('/home/claude/b3/metac.json','w'),ensure_ascii=False); print('meta',len(M))
