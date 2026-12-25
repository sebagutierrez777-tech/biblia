import sys;sys.path.insert(0,'.')
from sc3 import *
f,m,x,z,w=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:6])
globals()[f](m=='n'); s=S(); s.render.use_border=True; s.render.use_crop_to_border=True; s.render.border_min_x=x; s.render.border_max_x=x+w; s.render.border_max_y=1-z; s.render.border_min_y=1-z-w*1.6; s.render.resolution_percentage=200; s.cycles.samples=24; render('/home/claude/b3/z.png')
