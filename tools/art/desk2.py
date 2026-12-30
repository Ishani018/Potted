"""The florist's counter: a glazed pencil jar and a pair of flower scissors, drawn flat first and then laid down on the wood."""
from house_out import *
import json
IK=(46,26,16); os.makedirs('cp',exist_ok=True); M=json.load(open('cp/meta.json')) if os.path.exists('cp/meta.json') else {}
def out(rgba,n,ox=0,oy=0):
    ys,xs=np.where(rgba[...,3]>5); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; cv2.imwrite(f'cp/{n}.png',rgba[y0:y1,x0:x1]); M[n]=[round(float(v)/S,1) for v in(x0,y0,x1-x0,y1-y0)]
def flat(L): a=L.a[...,3].clip(0,1); return np.dstack([(L.a[...,:3]/np.maximum(L.a[...,3:],1e-3)).clip(0,255)[...,::-1],a*255]).round().astype(np.uint8)
# ── jar ──
L=Layer(W,H); X,Y=450,590; R=38; T_=Y-74; ry=11
L.shadow(ell(X-9,Y+3,R*1.15,13),0,0,7,.45,(40,20,10))
L.shape(ell(X,T_,R,ry),'#3f6480',line=1.9,ink=IK,bev=0,ga=0)
def pencil(dx,ang,h_,c,wd=5.4):
    a=np.array((X+dx,T_+4.)); u=np.array([math.sin(ang),-math.cos(ang)]); n=np.array([-u[1],u[0]]); b=a+u*h_
    L.shape([a+n*wd,b+n*wd,b-n*wd,a-n*wd],c,line=0,bev=0,ga=0); L.shape([a+n*wd,b+n*wd,b+n*wd*.35,a+n*wd*.35],C(c)*.80,line=0,bev=0,ga=0); L.shape([a-n*wd*.25,b-n*wd*.25,b-n*wd*.6,a-n*wd*.6],np.minimum(C(c)*1.2+14,255),line=0,bev=0,ga=0)
    t=b+u*17; sc=[b+n*wd,b+n*wd*.5-u*2.6,b,b-n*wd*.5-u*2.6,b-n*wd]; L.shape(sc+[t],'#f0d3a0',line=0,bev=0,ga=0); L.shape([t-u*6+n*1.9,t,t-u*6-n*1.9],c,line=0,bev=0,ga=0); L.stroke([a+n*wd,b+n*wd,t,b-n*wd,a-n*wd],1.7,IK); L.stroke(sc,1.1,C(c)*.5)
def brush(dx,ang,h_):
    a=np.array((X+dx,T_+4.)); u=np.array([math.sin(ang),-math.cos(ang)]); n=np.array([-u[1],u[0]]); b=a+u*h_
    L.shape([a+n*2.8,b+n*3.6,b-n*3.6,a-n*2.8],'#b9713f',line=1.6,ink=IK,bev=1.5,ga=0); f=b+u*15; L.shape([b+n*4.2,f+n*5,f-n*5,b-n*4.2],'#d9c08a',line=1.6,ink=IK,bev=2,ga=0); L.stroke([b+u*6+n*4,b+u*6-n*4],1.,(120,90,50))
    e=f+u*27; q=smooth([f+n*5,f+u*10+n*7.6,f+u*19+n*5,e+n*1.5,f+u*19-n*4.4,f+u*10-n*7.6,f-n*5],True,6); L.shape(q,'#7a4b30',line=1.6,ink=IK,bev=2,ga=0); m=L.clipmask(q); L.shape(np.vstack([[f+u*15+n*12],[e+n*9],[e-n*9],[f+u*15-n*12]]),'#ef9aa4',line=0,bev=0,ga=0,clip=m)
    for d in(-2.5,1.5): L.stroke([f+n*d,f+u*13+n*d*1.5],1.,(70,40,26),clip=m)
brush(9,.22,66); pencil(-17,-.24,60,'#e2a53c'); pencil(-3,-.03,78,'#7ea96c'); pencil(19,.38,44,'#d8695a')
bd=[(X+R*math.cos(t),T_+ry*math.sin(t)) for t in np.linspace(math.pi,0,24)]+list(smooth([(X+R,T_),(X+R*.97,T_+16),(X+R*1.13,T_+42),(X+R*.80,Y+1)],False,8))+[(X+R*.80*math.cos(t),Y+1+9*math.sin(t)) for t in np.linspace(0,math.pi,20)]+list(smooth([(X-R*.80,Y+1),(X-R*1.13,T_+42),(X-R*.97,T_+16),(X-R,T_)],False,8))
c0='#86b4d2'; L.shape(bd,c0,line=0,bev=0,ga=0); m=L.clipmask(bd)
L.shape(smooth([(X+R*.45,T_),(X+R*.62,T_+40),(X+R*.30,Y+14),(X+R*1.5,Y+14),(X+R*1.5,T_)],True,6),C(c0)*.80,line=0,bev=0,ga=0,clip=m)                       # one clean shadow side
L.shape(rect(X-60,Y-16,X+60,Y+16),'#f6ead0',line=0,bev=0,ga=0,clip=m) if 0 else None
L.stroke([(X+R*1.02*math.cos(t),T_+13+ry*math.sin(t)) for t in np.linspace(math.pi,0,24)],3.4,'#f8efd9',clip=m)
for i,(dx,dy,r_) in enumerate(((-17,41,6.6),(9,47,7.6),(-3,66,5))):
    for t in np.arange(0,6.2,2*math.pi/5): L.shape(ell(X+dx+math.cos(t-1.57)*r_,T_+dy+math.sin(t-1.57)*r_,r_*.72,r_*.72),'#fdf6e6',line=1.1,ink=(74,104,130),bev=0,ga=0,clip=m)
    L.shape(ell(X+dx,T_+dy,r_*.5,r_*.5),'#f3c14f',line=1.,ink=(130,90,30),bev=0,ga=0,clip=m)
L.stroke(smooth([(X-R*.86,T_+24),(X-R*.93,T_+40),(X-R*.80,T_+56)],False,8),3.6,'#e9f5fb',clip=m,al=.85); L.stroke(bd,2.1,IK,True); L.stroke([(X+R*math.cos(t),T_+ry*math.sin(t)) for t in np.linspace(math.pi*.96,math.pi*.04,24)],1.5,IK)
rim=[(X+R*math.cos(t),T_+ry*math.sin(t)) for t in np.linspace(math.pi*1.0,0,30)]; L.stroke(rim,5.6,IK); L.stroke(rim,3.1,'#b7d8ea'); out(flat(L),'cup')
# ── flower scissors: drawn from straight above, slightly open, then laid down ──
L=Layer(W,H); X,Y=600,300; ink=(44,40,42)
def half(sg):
    r=lambda q,a:[(X+x*math.cos(a)-y*math.sin(a),Y+x*math.sin(a)+y*math.cos(a)) for x,y in q]; a=sg*.10
    bl=r(list(smooth([(14,-13*sg),(-30,-17*sg),(-90,-12*sg),(-138,3*sg)],False,8))+[(-138,4*sg),(-60,6*sg),(14,7*sg)],a); L.shape(bl,'#d5dcdc',line=0,bev=0,ga=0); m=L.clipmask(bl); L.shape(r([(20,2*sg),(-140,4*sg),(-140,20*sg),(20,20*sg)],a),'#f4f8f6',line=0,bev=0,ga=0,clip=m); L.shape(r([(20,-20*sg),(-110,-18*sg),(-110,-9*sg),(20,-9*sg)],a),'#aab6b8',line=0,bev=0,ga=0,clip=m); L.stroke(bl,2.3,ink,True)
    arm=smooth(r([(4,-2*sg),(26,8*sg),(46,16*sg)],a),False,8); o=r([(90+46*math.cos(t),(31+25*math.sin(t))*sg) for t in np.linspace(0,2*math.pi,60,endpoint=False)],a); o2=np.vstack([o,o[:1]])
    GRN=C('#5f9a5c'); L.stroke(arm,20,IK); L.stroke(o2,18.5,IK); L.stroke(arm,15.4,GRN); L.stroke(o2,13.9,GRN); L.stroke([(x+1.5,y+3.2) for x,y in o2],4.6,GRN*.78); L.stroke([(x-1.5,y-3.) for x,y in o2[30:56]],3.4,'#b5d9a0')
half(1); half(-1); L.shape(ell(X+2,Y,9.5,9.5),'#e6b85c',line=2.,ink=IK,bev=2,ga=0); L.stroke([(X-3,Y-3),(X+7,Y+3)],1.8,(120,80,30))
im=flat(L).astype(np.float32); im[...,:3]*=im[...,3:]/255; F_=.80; ca,sa=math.cos(-.16),math.sin(-.16); A=np.array([[F_*ca,-F_*sa,0],[F_*.58*sa,F_*.58*ca,0]]); c_=np.array([X*S,Y*S]); A[:,2]=c_-A[:,:2]@c_; im=cv2.warpAffine(im,A,(W*S,H*S),flags=cv2.INTER_AREA)
sh=cv2.GaussianBlur(np.roll(im[...,3],(5*S,-3*S),(0,1)),(0,0),3*S)*.42; a=im[...,3]; o=a+sh*(1-a/255); rgb=(im[...,:3]+np.array([10,20,40],np.float32)*(sh*(1-a/255)/255)[...,None])/np.maximum(o,1)[...,None]*255; out(np.dstack([rgb,o]).clip(0,255).astype(np.uint8),'scissors')
json.dump(M,open('cp/meta.json','w')); print(M['cup'],M['scissors'])
