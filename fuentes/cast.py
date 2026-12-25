import sys;sys.path.insert(0,'/home/claude/b3')
from actor import *
def arm(s,up,lo,w=None):
    k=1 if s=='L' else -1; f=lambda v:(v[0]*k,v[1],v[2]); d={f'upperarm01.{s}':f(up),f'upperarm02.{s}':f(up),f'lowerarm01.{s}':f(lo),f'lowerarm02.{s}':f(lo)}
    d[f'wrist.{s}']=f(w or lo); return d
def leg(s,up,lo,ft=None):
    k=1 if s=='L' else -1; f=lambda v:(v[0]*k,v[1],v[2]); d={f'upperleg01.{s}':f(up),f'upperleg02.{s}':f(up),f'lowerleg01.{s}':f(lo),f'lowerleg02.{s}':f(lo)}
    if ft: d[f'foot.{s}']=f(ft)
    return d
def pose(*aims,bend=0,head=0,turn=0,hturn=0,lean=0,**k):
    A={}; [A.update(a) for a in aims]; R={}
    for b in ('spine05','spine04','spine03','spine02','spine01'):
        R[b]=[((1,0,0),bend/5),((0,0,1),turn/5),((0,1,0),lean/5)]
    for b in ('neck01','neck02','head'): R[b]=[((1,0,0),head/3),((0,0,1),hturn/3)]
    return dict(aim=A,rot=R,**k)
DOWN=lambda s,o=.2:arm(s,(o,-.05,-1),(.04,-.32,-1))
ST=[leg('L',(.07,-.10,-1),(.02,.06,-1)),leg('R',(.05,.03,-1),(.02,.06,-1))]
KN=[leg(s,(.16,-.12,-1),(.02,1,-.02),(0,.85,-.5)) for s in 'LR']
HEEL=[leg(s,(.26,-1,-.26),(-.02,1,-.10),(0,.9,-.4)) for s in 'LR']
SITG=[leg('L',(.75,-1,.05),(-.95,-.3,-.18)),leg('R',(.75,-1,.12),(-.9,-.12,-.22))]
C={
'jspeak':dict(pose=pose(DOWN('L'),arm('R',(.42,-.6,-.75),(.35,-1,.30),(.3,-1,.35)),*ST,head=4,hturn=-8),aba={'hem':.22}),
'jpray':dict(pose=pose(arm('L',(.65,-.6,-.35),(.35,-.6,.85),(.3,-.7,.8)),arm('R',(.65,-.6,-.35),(.35,-.6,.85),(.3,-.7,.8)),*ST,head=-34,bend=-6,curl=(8,8)),aba={'hem':.22}),
'jreach':dict(pose=pose(DOWN('L',.3),arm('R',(.12,-.9,-.55),(-.02,-1,-.42),(0,-1,-.5)),leg('L',(.08,-.35,-1),(.02,.15,-1)),leg('R',(.05,.2,-1),(.02,.35,-1)),bend=26,head=12),aba={'hem':.22}),
'orator':dict(pose=pose(arm('L',(.4,-.35,-.8),(.05,-1,-.05)),arm('R',(.75,-.55,.12),(.45,-.6,.85),(.4,-.7,.7)),*ST,head=-6,turn=-8,curl=(20,6)),aba={'hem':.3},hair='short',beard='full',age='mid'),
'manA':dict(pose=pose(DOWN('L'),DOWN('R',.16),*ST,head=2),aba={'hem':.2},hair='short',age='mid'),
'manB':dict(pose=pose(arm('L',(.15,-.3,-1),(-.85,-.75,.15)),arm('R',(.12,-.45,-1),(-.45,-.45,1),(-.4,-.3,1)),*ST,head=8,curl=(20,40)),veil={'len':.42},hem=.06),
'manC':dict(pose=pose(arm('L',(.35,-.3,-.9),(.15,-1,.25)),arm('R',(.3,-.4,-.9),(.1,-1,.1)),*ST,head=-4,turn=10),aba={'hem':.35},hair='short',beard='elder',age='old'),
'womA':dict(pose=pose(arm('L',(.14,-.25,-1),(-.55,-.9,.25)),arm('R',(.14,-.25,-1),(-.55,-.9,.25)),*ST,head=5),sex='female',veil={'len':.62,'w':.30},beard='none'),
'lampA':dict(pose=pose(arm('L',(.16,-.2,-1),(-.35,-.95,.1)),arm('R',(.2,-.55,-.85),(-.05,-1,.35),(-.05,-1,.1)),*ST,head=6,curl=(20,30)),sex='female',veil={'len':.62,'w':.30},beard='none'),
'lampB':dict(pose=pose(arm('L',(.3,-.6,-.75),(-.1,-1,.55),(-.1,-1,.2)),DOWN('R',.15),*ST,head=-2,hturn=14,curl=(30,14)),sex='female',veil={'len':.55,'w':.28},beard='none',hem=.04),
'womsleep':dict(pose=pose(arm('L',(.1,-.6,-.9),(-.6,-.8,-.1)),arm('R',(.1,-.6,-.9),(-.6,-.8,-.0)),*SITG,bend=30,head=34),sex='female',veil={'len':.55,'w':.28},beard='none',belt=False),
'kneelpray':dict(pose=pose(arm('L',(.05,-.5,-.9),(-.45,-.8,.7)),arm('R',(.05,-.5,-.9),(-.45,-.8,.7)),*KN,bend=8,head=22),aba={'hem':.45},hair='short',age='mid'),
'bow':dict(pose=pose(arm('L',(.3,-.8,-.6),(-.1,-1,-.25)),arm('R',(.3,-.8,-.6),(-.1,-1,-.25)),*HEEL,bend=66,head=6),veil={'len':.4},belt=True,hem=.06),
'bowup':dict(pose=pose(arm('L',(.25,-.8,-.55),(-.05,-1,.35)),arm('R',(.25,-.8,-.55),(-.05,-1,.35)),*HEEL,bend=22,head=-18),aba={'hem':.5},hair='short',beard='full'),
'sitblind':dict(pose=pose(arm('L',(.2,-.5,-.85),(-.2,-.9,-.35)),arm('R',(.2,-.5,-.85),(-.15,-.95,-.1)),*SITG,bend=8,head=-24),hair='short',beard='short',belt=True),
'recline':dict(pose=pose(arm('L',(.35,.45,-.9),(.05,.15,-1),(.1,.5,-.6)),arm('R',(.35,-.85,-.35),(.1,-1,.35)),leg('L',(.15,-1,.05),(.05,-1,-.10)),leg('R',(.2,-1,.35),(.0,-.75,-.75)),bend=-20,head=6),hair='mid',beard='full',age='mid',belt=True,hem=.25),
'pharisee':dict(pose=pose(arm('L',(.75,-.5,-.1),(.35,-.35,.95)),arm('R',(.75,-.5,-.1),(.35,-.35,.95)),*ST,head=-26,bend=-6,curl=(8,8)),aba={'hem':.10,'front':(.05,.06)},hair='short',age='mid',beard='elder'),
'publican':dict(pose=pose(DOWN('L',.12),arm('R',(.1,-.4,-1),(-.75,-.5,.55),(-.8,-.2,.5)),*ST,bend=16,head=36,curl=(14,50)),hair='short',beard='short',belt=True),
'moses':dict(pose=pose(arm('L',(.3,-.8,-.2),(-.5,-.5,.75),(-.5,-.4,.6)),arm('R',(.2,-.4,-.9),(-.3,-1,.1)),*KN,bend=14,head=10),aba={'hem':.4},hair='mid',beard='elder',age='old'),
'abram':dict(pose=pose(DOWN('L',.22),arm('R',(.55,-.65,.35),(.35,-.6,.9),(.3,-.6,.9)),*ST,head=-32,bend=-7,curl=(14,18)),aba={'hem':.24},hair='mid',beard='elder',age='old'),
'job':dict(pose=pose(arm('L',(.2,-.6,-.8),(-.1,-.9,.35)),arm('R',(.35,-.7,-.4),(.05,-.8,.7)),*HEEL,bend=4,head=-28),hair='mid',beard='elder',age='old',belt=True),
'jose':dict(pose=pose(arm('L',(.75,-.6,-.45),(.45,-1,.12),(.4,-1,.1)),arm('R',(.75,-.6,-.45),(.45,-1,.12),(.4,-1,.1)),*ST,bend=8,head=8,curl=(8,8)),hair='mid',beard='none',sleeve=(.07,.10),sl_len=.5,hem=.12),
}

SITC=[leg('L',(.20,-1,-.04),(.05,-.12,-1)),leg('R',(.22,-1,-.04),(.05,.02,-1))]
CH=[(0,.10,.21,.62,.50,.42)]
C.update({
'reader':dict(pose=pose(arm('L',(.22,-.45,-.9),(-.10,-1,.30)),arm('R',(.22,-.45,-.9),(-.10,-1,.30)),*ST,head=16,curl=(45,45)),aba={'hem':.2},hair='mid',beard='elder',age='old'),
'jread':dict(pose=pose(arm('L',(.22,-.45,-.9),(-.10,-1,.30)),arm('R',(.22,-.45,-.9),(-.10,-1,.30)),*ST,head=10,curl=(45,45)),aba={'hem':.22}),
'jbless':dict(pose=pose(arm('L',(.28,-.8,-.35),(-.12,-.75,.75)),arm('R',(.28,-.8,-.35),(-.12,-.75,.75)),*ST,head=-26,bend=-4,curl=(16,16)),aba={'hem':.22}),
'dance':dict(pose=pose(arm('L',(.55,-.35,.75),(.05,-.25,1)),arm('R',(.60,-.5,.45),(.10,-.55,1)),leg('L',(.12,-.45,-1),(.0,.45,-1)),leg('R',(.08,.12,-1),(.02,.22,-1)),head=-12,bend=-5,lean=6,curl=(25,20)),sex='female',veil={'len':.45,'w':.26},beard='none'),
'raise':dict(pose=pose(arm('L',(.5,-.45,.75),(.12,-.25,1)),arm('R',(.5,-.45,.75),(.12,-.25,1)),*ST,head=-20,bend=-5,curl=(8,8)),hair='short',beard='full',age='mid'),
'sitting':dict(pose=pose(arm('L',(.2,-.35,-.95),(-.05,-1,-.15)),arm('R',(.2,-.35,-.95),(-.05,-1,-.15)),*SITC,head=2,curl=(20,20)),aba={'hem':.3},hair='mid',beard='elder',age='old',chair=CH,belt=True),
'sitspeak':dict(pose=pose(arm('L',(.2,-.35,-.95),(-.05,-1,-.10)),arm('R',(.45,-.6,-.5),(.2,-1,.45)),*SITC,head=-3,curl=(20,10)),aba={'hem':.3},hair='long',beard='full',chair=CH,belt=True),
'coloso':dict(pose=pose(arm('L',(.24,-.02,-1),(.10,-.10,-1)),arm('R',(.24,-.02,-1),(.10,-.10,-1)),leg('L',(.10,-.02,-1),(.05,.02,-1)),leg('R',(.10,-.02,-1),(.05,.02,-1)),head=0,curl=(40,40)),age='mid',hair='none',beard='none',belt=True,hem=.56,sleeve=(.07,.09),sl_len=.36),
'guerrero':dict(pose=pose(arm('L',(.40,-.25,-.95),(.25,-.95,.18),(.1,-1,.1)),arm('R',(.42,.05,-1),(.10,-.45,-1)),leg('L',(.20,-.10,-1),(.04,.05,-1)),leg('R',(.20,.06,-1),(.04,.06,-1)),head=2,curl=(62,30)),age='mid',hair='short',beard='full',belt=True,hem=.50,sleeve=(.07,.09),sl_len=.38),
'david':dict(pose=pose(arm('L',(.35,-.85,-.25),(.10,-1,.10),(.05,-1,.1)),arm('R',(.75,.25,.55),(.10,.05,1),(.05,-.1,1)),leg('L',(.10,-.55,-1),(.02,.06,-1)),leg('R',(.10,.42,-1),(.02,.62,-1)),bend=4,turn=14,head=-2,curl=(20,62)),hair='mid',beard='none',belt=True,hem=.50,sleeve=(.07,.09),sl_len=.38),
'cruz':dict(pose=pose(arm('L',(1,.04,.16),(1,.03,.20),(1,0,.10)),arm('R',(1,.04,.16),(1,.03,.20),(1,0,.10)),leg('L',(-.03,-.22,-1),(-.03,.24,-1),(0,-.45,-1)),leg('R',(-.05,-.22,-1),(-.05,.24,-1),(0,-.45,-1)),bend=5,head=34,hturn=10,curl=(28,28)),hair='long',beard='full',belt=True,hem=.60,kilt=True),
'debora':dict(pose=pose(DOWN('L',.2),arm('R',(.75,-.6,.10),(.55,-.85,.18),(.5,-.9,.1)),*ST,head=-3,turn=-6,curl=(14,10)),sex='female',veil={'len':.55,'w':.28},beard='none'),
'womsit':dict(pose=pose(arm('L',(.2,-.35,-.95),(-.10,-1,-.12)),arm('R',(.2,-.35,-.95),(-.10,-1,-.12)),*SITC,head=2,curl=(20,20)),sex='female',hair='long',beard='none',chair=CH,belt=True),
'childA':dict(pose=pose(arm('L',(.3,-.7,-.4),(.05,-1,.35)),arm('R',(.3,-.7,-.4),(.05,-1,.35)),*ST,head=-16,curl=(10,10)),age='child',hair='short',beard='none',belt=False,hem=.16),
'childB':dict(pose=pose(DOWN('L',.18),arm('R',(.2,-.6,-.6),(-.1,-.9,.5)),*ST,head=-14,hturn=10),age='child',sex='female',veil={'len':.50,'w':.26},hair='short',beard='none',belt=False,hem=.10),
'childsit':dict(pose=pose(arm('L',(.2,-.5,-.85),(-.2,-.9,-.35)),arm('R',(.2,-.5,-.85),(-.15,-.95,-.1)),*SITG,bend=4,head=-14),age='child',hair='short',beard='none',belt=False,hem=.14),
'womkneel':dict(pose=pose(arm('L',(.05,-.5,-.9),(-.45,-.8,.7)),arm('R',(.05,-.5,-.9),(-.45,-.8,.7)),*KN,bend=8,head=12),sex='female',veil={'len':.55,'w':.28},beard='none'),
'walk':dict(pose=pose(arm('L',(.15,.15,-1),(.03,-.35,-1)),arm('R',(.18,-.5,-.85),(0,-1,.12)),leg('L',(.07,-.42,-1),(.02,.02,-1)),leg('R',(.05,.26,-1),(.02,.62,-1)),bend=5,head=2,curl=(15,55)),aba={'hem':.3},hair='mid',beard='full',age='mid'),
})
C.update({
'jopen':dict(pose=pose(arm('L',(.55,-.35,-.70),(.62,-.75,.12),(.5,-.8,.15)),arm('R',(.55,-.35,-.70),(.62,-.75,.12),(.5,-.8,.15)),*ST,head=6,curl=(10,10)),aba={'hem':.22}),
'siembra':dict(pose=pose(arm('L',(.22,-.45,-.85),(-.35,-1,-.05)),arm('R',(.85,-.40,-.15),(.75,-.55,.10),(.7,-.6,0)),leg('L',(.07,-.42,-1),(.02,.02,-1)),leg('R',(.05,.26,-1),(.02,.62,-1)),bend=4,head=8,hturn=-12,turn=-6,curl=(50,18)),hair='short',beard='full',belt=True,hem=.30,sleeve=(.07,.10),sl_len=.6),
'caido':dict(pose=pose(arm('L',(.30,.30,-.95),(.10,.22,-1),(.1,.5,-.6)),arm('R',(.40,-.75,.35),(-.35,-.35,.95),(-.3,-.3,.6)),leg('L',(.18,-1,.10),(.05,-.80,-.55)),leg('R',(.22,-1,-.02),(.05,-1,-.05)),bend=-18,head=-10,curl=(10,14)),aba={'hem':.5},hair='short',beard='full',belt=True,hem=.30),
'abrazo':dict(pose=pose(arm('L',(.42,-.85,-.10),(-.25,-1,.10),(-.4,-1,0)),arm('R',(.42,-.85,-.10),(-.25,-1,.10),(-.4,-1,0)),*ST,bend=12,head=14,curl=(16,16)),aba={'hem':.24},hair='mid',beard='elder',age='old'),
'trompa':dict(pose=pose(arm('L',(.42,-.70,-.42),(-.42,-.80,.62),(-.3,-.8,.5)),arm('R',(.36,-.72,-.40),(-.42,-.62,.72),(-.3,-.6,.6)),*ST,head=-10,bend=-4,curl=(56,56)),hair='short',beard='full',belt=True,hem=.10),
'sitking':dict(pose=pose(arm('L',(.24,-.35,-.95),(-.02,-1,-.12)),arm('R',(.24,-.35,-.95),(-.02,-1,-.12)),*SITC,head=0,curl=(24,24)),hair='short',beard='none',age='mid',chair=CH,belt=True,sleeve=(.07,.10),sl_len=.5),
'sitraise':dict(pose=pose(arm('L',(.80,-.30,.45),(.35,-.20,1)),arm('R',(.80,-.30,.45),(.35,-.20,1)),*SITC,head=-14,curl=(14,14)),aba={'hem':.3},hair='mid',beard='elder',age='old',chair=CH,belt=True),
'sleep':dict(pose=pose(arm('L',(.1,-.6,-.9),(-.6,-.8,-.1)),arm('R',(.1,-.6,-.9),(-.6,-.8,-.0)),*SITG,bend=30,head=36,lean=6),aba={'hem':.4},hair='short',beard='full',age='mid',belt=False),
'jwash':dict(pose=pose(arm('L',(.22,-.75,-.62),(-.10,-1,-.42),(-.05,-1,-.3)),arm('R',(.22,-.75,-.62),(-.10,-1,-.42),(-.05,-1,-.3)),*KN,bend=20,head=16,curl=(22,22)),hem=.04),
'jfold':dict(pose=pose(arm('L',(.14,-.35,-1),(-.72,-.62,.42),(-.8,-.4,.3)),arm('R',(.14,-.35,-1),(-.72,-.66,.30),(-.8,-.4,.2)),*ST,head=20,bend=4,curl=(14,14)),hem=.10),
'jride':dict(pose=pose(arm('L',(.2,-.5,-.85),(-.05,-1,-.12)),arm('R',(.30,-.55,-.75),(.10,-.9,.35)),leg('L',(.62,-.80,-.30),(.05,.10,-1)),leg('R',(.62,-.80,-.30),(.05,.10,-1)),head=4,curl=(40,14)),belt=True,hem=-.02,aba={'hem':.45}),
'run':dict(pose=pose(arm('L',(.20,-.70,-.60),(-.05,-.80,.62)),arm('R',(.26,.70,-.62),(.10,-.55,-.62)),leg('L',(.07,-.80,-.72),(.02,.30,-1)),leg('R',(.06,.45,-.95),(.02,1,-.42)),bend=13,head=-9,curl=(45,45)),hair='short',beard='none',age='young',belt=True,hem=.62,sleeve=(.07,.10),sl_len=.25),
'sitharp':dict(pose=pose(arm('L',(.34,-.50,-.75),(-.12,-1,.42)),arm('R',(.36,-.42,-.80),(-.42,-1,.16)),*SITC,head=9,hturn=10,curl=(28,28)),aba={'hem':.3},hair='mid',beard='full',chair=CH,belt=True),
'sitwrite':dict(pose=pose(arm('L',(.30,-.50,-.80),(-.50,-1,-.06)),arm('R',(.24,-.58,-.78),(-.22,-1,-.02)),*SITC,head=20,bend=7,curl=(18,50)),aba={'hem':.3},hair='mid',beard='elder',age='old',chair=CH,belt=True),
'pull':dict(pose=pose(arm('L',(.25,-.72,-.68),(-.02,-1,-.12)),arm('R',(.25,-.80,-.55),(-.02,-1,.06)),leg('L',(.14,-.50,-1),(.02,.10,-1)),leg('R',(.14,.30,-1),(.02,.42,-1)),bend=18,head=6,curl=(62,62)),hair='short',beard='full',belt=True,hem=.44,sleeve=(.07,.09),sl_len=.36),
})
C['womkneelb']=dict(C['womkneel'],hair='short')
_w=dict(sex='female',veil={'len':.58,'w':.28},beard='none',hair='long',age='young')
C['womda']={k:v for k,v in {**C['jreach'],**_w}.items() if k!='aba'}
C['womabraza']={k:v for k,v in {**C['abrazo'],**_w}.items() if k!='aba'}
C['womalza']={**C['raise'],**_w}
_r={k:v for k,v in C['run'].items() if k!='pose'}
_A=lambda q:(arm('L' if q else 'R',(.20,-.70,-.60),(-.05,-.80,.62)),arm('R' if q else 'L',(.26,.70,-.62),(.10,-.55,-.62)))
_N=(arm('L',(.24,.10,-.95),(-.02,-1,.10)),arm('R',(.24,.10,-.95),(-.02,-1,.10)))
def _pase(a,b): return dict(pose=pose(*_N,leg(a,(.06,.06,-1),(.02,.34,-1)),leg(b,(.07,-.62,-.78),(.02,.92,-.40)),bend=12,head=-8,curl=(45,45)),**_r)
C['corre2']=_pase('L','R'); C['corre4']=_pase('R','L')
C['corre3']=dict(pose=pose(*_A(0),leg('R',(.07,-.80,-.72),(.02,.30,-1)),leg('L',(.06,.45,-.95),(.02,1,-.42)),bend=13,head=-9,curl=(45,45)),**_r)
C['correj']=dict(pose=pose(arm('L',(.45,-.75,.25),(.10,-.8,.62)),arm('R',(.55,.55,-.25),(.2,-.45,-.7)),leg('L',(.08,-1,-.12),(.02,-.55,-.85)),leg('R',(.10,.80,-.50),(.03,1,-.05)),bend=16,head=-12,curl=(45,45)),**_r)
if __name__=='__main__':
    import time
    for n in sys.argv[1:]:
        t=time.time()
        try: build(n,**C[n]); print('OK',n,round(time.time()-t),flush=True)
        except Exception as e:
            import traceback; traceback.print_exc(); print('BAD',n,flush=True)
