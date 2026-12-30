"""one family of screen buttons: same round cream button, same ink line, same light, same three tones, same five colours. hud.py -> hud/*.png"""
from paint import *; import os
os.makedirs('hud',exist_ok=True); INKC=(74,42,24); CR,CRD,GN,GND,GNL,HN,HND,HNL,BR,BRD,BRL,RS,RSD,BU,BUD=map(C,('#fff1d6','#ecd3a4','#6fa544','#467a35','#a5cd62','#eeb141','#c07f28','#fbd77e','#a9683a','#7a4526','#cf9057','#e0705f','#b04b45','#7bb8d6','#4c86ad'))
def btn(name,draw,face=CR,edge=CRD):
    L=Layer(120,124); d=ell(60,60,53,53,0,90); L.shape(ell(60,64,53,53,0,90),INKC,line=0,bev=0,ga=0); L.shape(ell(60,63.5,51,51,0,90),edge*.86,line=0,bev=0,ga=0); L.shape(d,INKC,line=0,bev=0,ga=0); L.shape(ell(60,60,50,50,0,90),edge,line=0,bev=0,ga=0); L.shape(ell(60,59,47,46.5,0,90),face,line=0,bev=0,ga=0)
    if draw: draw(L)
    a=np.clip(L.a[...,3],0,1); rgb=(L.a[...,:3]/np.maximum(L.a[...,3:],1e-3)).clip(0,255); cv2.imwrite(f'hud/{name}.png',np.dstack([rgb[...,::-1],a*255]).round().astype(np.uint8))
def P(L,p,c,sh=None,shc=None,hi=None,hic=None,ln=3.):
    L.shape(p,c,line=0,bev=0,ga=0); m=L.clipmask(p)
    if sh is not None: L.shape(sh,shc,line=0,bev=0,ga=0,clip=m)
    if hi is not None: L.shape(hi,hic,line=0,bev=0,ga=0,clip=m)
    if ln: L.stroke(p,ln,INKC,True)
    return m
def gear(L):
    o=[]
    for i in range(8):
        a=i*math.pi/4
        for da,R in((-.25,24),(-.17,32),(.17,32),(.25,24)): o.append((60+math.cos(a+da)*R,60+math.sin(a+da)*R))
    o=rnd(o,3.2); P(L,o,HN,np.array(ell(66,70,40,34)),HND); m=L.clipmask(o); L.shape(ell(58,56,30,29),HN,line=0,bev=0,ga=0,clip=m); L.stroke(ell(60,60,21,21,0,30,190,300),3,HNL,clip=m); L.stroke(o,3,INKC,True); P(L,ell(60,60,9.5,9.5),CR,ell(60,56,9.5,9.5),CRD)
def mapp(L):
    A=[(29,40),(49,32),(49,80),(29,88)]; B=[(49,32),(71,40),(71,88),(49,80)]; D=[(71,40),(91,32),(91,80),(71,88)]
    for q,c in((A,GNL),(B,GN),(D,GNL)): L.shape(q,c,line=0,bev=0,ga=0)
    m=L.clipmask(A+B[1:3][::1]+D[1:3]) if 0 else np.clip(L.clipmask(A)+L.clipmask(B)+L.clipmask(D),0,1); L.stroke(smooth([(26,72),(42,62),(58,66),(74,56),(94,60)],False),7,CR,clip=m); L.stroke(smooth([(80,30),(76,50),(84,66),(80,90)],False),6,BU,clip=m); L.shape(B,GND,line=0,bev=0,ga=0,clip=m,al=.18)
    for x in(49,71): L.stroke([(x,32 if x<60 else 40),(x,80 if x<60 else 88)],2,INKC)
    L.stroke([(29,40),(49,32),(71,40),(91,32),(91,80),(71,88),(49,80),(29,88)],3,INKC,True)
    pin=smooth([(60,72),(50,56),(49,46),(60,37),(71,46),(70,56)],True,6); P(L,pin,RS,[(62,30),(80,30),(80,80),(60,74)] if 0 else ell(50,60,9,16),RSD); L.shape(ell(60,49,4.6,4.6),CR,line=1.6,bev=0,ga=0,ink=INKC)
def bag(L):
    h=smooth([(46,46),(47,30),(60,25),(73,30),(74,46)],False); L.stroke(h,9,INKC); L.stroke(h,4,BRL)
    b=rnd([(31,46),(89,46),(92,86),(28,86)],8); P(L,b,BR,[(24,40),(44,40),(46,92),(20,92)],BRD); m=L.clipmask(b); fl=smooth([(29,44),(91,44),(90,60),(60,70),(30,60)],True,5); fl=rnd([(30,45),(90,45),(89,58),(60,69),(31,58)],7); P(L,fl,BRL,[(20,40),(44,40),(44,75),(20,75)],BR); P(L,rnd([(54,60),(66,60),(66,75),(54,75)],3),HN,rect(50,68,70,80),HND)
def book(L):
    b=rnd([(35,29),(83,29),(83,88),(35,88)],5); P(L,b,GN,rect(30,20,44,95),GND); L.stroke([(44,30),(44,87)],2,INKC); P(L,rnd([(38,80),(83,80),(83,88),(38,88)],3),CR,rect(30,85,90,92),CRD,ln=2.4); L.shape([(72,80),(79,80),(79,96),(75.5,92),(72,96)],RS,line=2.2,bev=0,ga=0,ink=INKC)
    for i in range(6): t=i*math.pi/3+.5; L.shape(ell(64+math.cos(t)*8.6,54+math.sin(t)*8.6,6.4,4.9,t,18),CR,line=1.8,bev=0,ga=0,ink=INKC)
    L.shape(ell(64,54,4.6,4.6),HN,line=1.8,bev=0,ga=0,ink=INKC)
def arrow(L):
    P(L,rnd([(30,60),(56,34),(56,49),(88,49),(88,71),(56,71),(56,86)],4),GN,[(20,63),(100,63),(100,100),(20,100)],GND)
def gl(pts,r=4): return lambda L: P(L,rnd(pts,r),GN,[(20,63),(100,63),(100,100),(20,100)],GND)
def fwd(L): P(L,rnd([(120-x,y) for x,y in [(30,60),(56,34),(56,49),(88,49),(88,71),(56,71),(56,86)]],4),GN,[(20,63),(100,63),(100,100),(20,100)],GND)
def cross(c,d,rot):
    def f(L):
        q=[(-9,-30),(9,-30),(9,-9),(30,-9),(30,9),(9,9),(9,30),(-9,30),(-9,9),(-30,9),(-30,-9),(-9,-9)]; k=math.cos(rot),math.sin(rot); P(L,rnd([(60+x*k[0]-y*k[1],60+x*k[1]+y*k[0]) for x,y in q],3.5),c,[(20,63),(100,63),(100,100),(20,100)],d)
    return f
minus=gl([(30,51),(90,51),(90,69),(30,69)]); check=gl([(28,61),(40,49),(53,62),(80,34),(92,46),(53,86)]); play=gl([(45,32),(88,60),(45,88)],6)
def info(L): P(L,ell(60,37,8.5,8.5),GN); P(L,rnd([(49,51),(69,51),(69,79),(75,79),(75,90),(46,90),(46,79),(52,79),(52,62),(49,62)],3),GN,[(20,72),(100,72),(100,100),(20,100)],GND)
def arc(L,a0,a1):
    t=np.radians(np.linspace(a0,a1,30)); o=np.stack([60+np.cos(t)*30,60+np.sin(t)*30],1); i=np.stack([60+np.cos(t)*18,60+np.sin(t)*18],1); e=math.radians(a1); u=np.array([math.cos(e),math.sin(e)]); v=np.array([-u[1],u[0]])
    return list(o)+[tuple(60+u*39),tuple(60+u*24+v*24),tuple(60+u*9)]+list(i[::-1])
def turn(L): P(L,arc(L,-40,240),GN,[(20,66),(100,66),(100,100),(20,100)],GND)
def flip(L): P(L,rnd([(24,60),(44,40),(44,52),(76,52),(76,40),(96,60),(76,80),(76,68),(44,68),(44,80)],3),GN,[(20,61),(100,61),(100,100),(20,100)],GND)
for n,f in dict(gear=gear,map=mapp,bag=bag,book=book,back=arrow,fwd=fwd,close=cross(RS,RSD,math.pi/4),plus=cross(GN,GND,0),minus=minus,check=check,play=play,info=info,turn=turn,flip=flip,blank=None).items(): btn(n,f)
def drop_(name):
    L=Layer(60,74); p=smooth([(30,7),(40,24),(51,42),(49,58),(30,68),(11,58),(9,42),(20,24)],True,6); P(L,p,BU,ell(22,44,24,30),BUD); m=L.clipmask(p); L.shape(ell(35,42,16,20),BU,line=0,bev=0,ga=0,clip=m); L.shape(ell(37,37,4.5,9,.35),(214,240,250),line=0,bev=0,ga=0,clip=m); L.stroke(p,3.4,INKC,True); a=np.clip(L.a[...,3],0,1); rgb=(L.a[...,:3]/np.maximum(L.a[...,3:],1e-3)).clip(0,255); cv2.imwrite(f'hud/{name}.png',np.dstack([rgb[...,::-1],a*255]).round().astype(np.uint8))
drop_('drop')
