import sys; sys.path.insert(0,'/home/claude/b3')
from sc84 import *
O='/tmp/pv/s/'
def luz():
    light('AREA',(-3.2,-4,5.2),(0,0,1.1),520,(1,.93,.80),2.2); light('AREA',(4,-2.5,3),(0,0,1.1),150,(.75,.86,1),2.5); light('AREA',(1.5,4,4.5),(0,0,1.4),420,(1,.86,.62),1.6)
def sprite(n,f,w=400,h=560,cy=.98,D=7.2,ch=1.7,fo=58,sp=40):
    reset(); HAZE[0]=None; s=S(); r=s.world; light_w=bpy.data.worlds.new('w'); light_w.use_nodes=True; light_w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.6,.7,1); light_w.node_tree.nodes['Background'].inputs[1].default_value=.35; s.world=light_w
    f(); luz(); cam((0,-D,ch),(0,0,cy),fo,D,8); s=S(); s.render.film_transparent=True; s.render.image_settings.color_mode='RGBA'; s.render.resolution_x=w; s.render.resolution_y=h; s.cycles.samples=sp; render(O+n+'.png'); print('OK',n,flush=True)
def david(p,k=0): return lambda:P(f'd={p} 0 0 172 {k} t=#c8a878 a=#8a4a2a h=cast s=.92')
SP={
 'gol0':lambda:guerrero(0,0,0,6,1.28,1,'#b0843a',tun='#7a1f1a',lanza=True,escudo=True,grebas=True),
 'gol1':lambda:guerrero(0,0,0,-22,1.28,3,'#b0843a',tun='#7a1f1a',lanza=True,escudo=True,grebas=True),
 'dav0':david('pull'),'dav1':david('run'),'dav2':david('siembra'),
}
AN={'leon':lambda:fiera('leon',0,0,0,-30,1.0,.3),'oso':lambda:fiera('oso',0,0,0,-30,1.0,.2),'oveja':lambda:rebano([(0,0,-40,1.15,0)],lambda X,Y:X*0),'barca':lambda:barca(0,0,-62,.55,False,0,vela=True)}
def fondo():
    z=ext(False,421.0,24,.45,'#e8d4ac',.42,34,flo=500,arb=((-6.5,9,1.5),(7.5,11,1.4),(-10,15,1.4),(10.5,17,1.3)),arido=False); [tent(x,y,r_,fabric(c),z(x,y),1.1) for x,y,r_,c in ((-4.6,24,10,'#8a3a2a'),(.5,27,0,'#a88a60'),(5.4,25,-8,'#8a6a48'))]; frente(False,200,120); cam((0,-7,4.6),(0,9,.9),30,14,8); s=S(); s.render.resolution_x=720; s.render.resolution_y=1040; s.cycles.samples=40; render(O+'fondo.png'); print('OK fondo',flush=True)
for a in (sys.argv[1:] if __name__=="__main__" else []):
    try:
        if a=='fondo': fondo()
        elif a in SP: sprite(a,SP[a],560 if a[0]=='g' else 400,760 if a[0]=='g' else 560,1.22 if a[0]=='g' else .86,8.2 if a[0]=='g' else 5.2)
        else: sprite(a,AN[a],620,480,.62 if a!='barca' else 1.9,5.2 if a!='barca' else 17,2.2,60)
    except Exception:
        import traceback; traceback.print_exc()
