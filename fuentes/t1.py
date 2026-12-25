import sys;sys.path.insert(0,'/home/claude/b3')
import time;from actor import *
t=time.time()
STAND={'aim':{'upperarm01.L':(.25,-.05,-1),'upperarm02.L':(.25,-.05,-1),'lowerarm01.L':(.05,-.35,-1),'lowerarm02.L':(.05,-.35,-1),'upperarm01.R':(-.45,-.55,-.7),'upperarm02.R':(-.45,-.55,-.7),'lowerarm01.R':(-.45,-1,.35),'lowerarm02.R':(-.45,-1,.35),'wrist.R':(-.4,-1,.3),'upperleg01.L':(.07,-.12,-1),'lowerleg01.L':(.02,.05,-1)}}
build('jtest',STAND,aba={'hem':.22},hair='long',beard='full')
print('T',time.time()-t)
