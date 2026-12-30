"""index tabs: little folded pieces of printed cotton, sewn to the page edge; a cream patch carries the chapter's picture"""
from book import *
CO=[('#f7d98c','#fff3cf','#b98530'),('#f9b9c8','#fff0f2','#bf5f7c'),('#cdbaf2','#f3ecff','#7a5fb4'),('#fbc79a','#fff0dd','#bd7038'),('#aed6f0','#eef9ff','#4c84ad'),('#c3e0a0','#f3fbdf','#648f42'),('#f6aca0','#ffe9e2','#b3574b'),('#a6dfd0','#eafbf5','#3f8f7e')]
def outline(ln=112,h=70): t=np.linspace(-math.pi/2,math.pi/2,26); return np.vstack([[(4,5)],np.stack([ln-34+31*np.cos(t),h/2+(h/2-5)*np.sin(t)],1),[(4,h-5)]])
def tiny(L,x,y,k,c,m,i):
    if k=='daisy': [L.shape(ell(x+math.cos(a)*3.6,y+math.sin(a)*3.6,2.7,2.1,a,10),c,line=0,bev=0,ga=0,clip=m) for a in np.arange(5)*1.2566+i]; L.shape(ell(x,y,1.9,1.9,0,10),'#f3b63e',line=0,bev=0,ga=0,clip=m)
    elif k=='star': t=np.arange(10)*math.pi/5-math.pi/2+(.3 if i%2 else 0); q=np.where(np.arange(10)%2,2.4,5.4); L.shape(rnd(np.stack([x+np.cos(t)*q,y+np.sin(t)*q],1),1.2),c,line=0,bev=0,ga=0,clip=m)
    elif k=='drop': L.shape(smooth([(x,y-6),(x+3.7,y+1),(x,y+4.4),(x-3.7,y+1)],True,5),c,line=0,bev=0,ga=0,clip=m)
    elif k=='dot': L.shape(ell(x,y,3.3,3.3,0,14),c,line=0,bev=0,ga=0,clip=m)
    elif k=='paw': L.shape(ell(x,y+2,3.7,3,0,12),c,line=0,bev=0,ga=0,clip=m); [L.shape(ell(x+dx,y+dy,1.5,1.9,0,8),c,line=0,bev=0,ga=0,clip=m) for dx,dy in((-4,-1.8),(-1.5,-4.4),(1.5,-4.4),(4,-1.8))]
    elif k=='heart': t=np.linspace(0,2*math.pi,22,endpoint=False); L.shape(np.stack([x+.30*16*np.sin(t)**3,y-.30*(13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t))],1),c,line=0,bev=0,ga=0,clip=m)
KIND=['check','daisy','star','stripe','drop','heart','paw','dot']
TB=[]
for i,(c,w,ink) in enumerate(CO):
    L=Layer(116,72); p=outline(); L.shape(p,c,line=0,bev=0,ga=0); m=L.clipmask(p); k=KIND[i]
    if k=='check':
        for x in range(0,116,16): L.shape(rect(x,0,x+8,72),w,line=0,bev=0,ga=0,clip=m,al=.62)
        for y in range(3,72,16): L.shape(rect(0,y,116,y+8),w,line=0,bev=0,ga=0,clip=m,al=.62)
    elif k=='stripe': [L.shape([(x,0),(x+7,0),(x-17,72),(x-24,72)],w,line=0,bev=0,ga=0,clip=m,al=.8) for x in range(0,150,16)]
    else:
        n=0
        for r_,y in enumerate(range(11,72,16)):
            for x in range(8+(9 if r_%2 else 0),116,18): n+=1; tiny(L,x,y,k,w,m,n)
    L.shape(rect(0,0,13,72),ink,line=0,bev=0,ga=0,clip=m,al=.28,soft=3)
    q=np.array(p); o=q.mean(0); inn=(q-o)*[.925,.86]+o+[1,0]; d=np.r_[0,np.cumsum(np.hypot(*np.diff(inn[1:-1],axis=0).T))]      # running stitch
    for s0 in np.arange(0,d[-1]-4,9.6): f=lambda s:(np.interp(s,d,inn[1:-1,0]),np.interp(s,d,inn[1:-1,1])); L.stroke([f(s0),f(s0+2),f(s0+4.2)],1.3,'#fffdf4')
    for y0 in(inn[0][1],inn[-1][1]): [L.stroke([(x,y0),(x+4.2,y0)],1.5,'#fffdf4') for x in np.arange(15,inn[1][0]-3,9.6)]
    L.stroke(p,2.4,mix(ink,(70,40,30),.18),True); TB.append(L)

def ov(L,p,c,ink,w=1.8): L.shape(p,c,line=w,bev=0,ga=0,ink=ink)
def ins(L,m,p,c,al=1.): L.shape(p,c,line=0,bev=0,ga=0,clip=m,al=al)
def bow(L):
    c,d,l,k='#e8637c','#c0405e','#ff9fb0',(120,34,54)
    for s in(-1,1):
        X=lambda P:[(30+s*x,2+y) for x,y in P]; ov(L,smooth(X([(2,26),(10,36),(18,52),(12,48),(8,53),(2,38)]),True,5),d,k); lp=smooth(X([(2,22),(12,8),(24,6),(27,19),(23,32),(11,30)]),True,6); ov(L,lp,c,k); mm=L.clipmask(lp); ins(L,mm,smooth(X([(2,24),(12,20),(20,24),(14,30)]),True,5),d); ins(L,mm,smooth(X([(12,12),(22,9),(24,14),(15,16)]),True,5),l); L.stroke(lp,1.8,k,True)
    ov(L,rnd(rect(24,18,36,35),5),c,k); L.shape(ell(29,23,3,3,0,12),l,line=0,bev=0,ga=0)
def pic(L,f,h,cx=30,cy=30):
    im=cv2.imread(f,-1).astype(np.float32); ys,xs=np.where(im[...,3]>8); im=im[ys.min():ys.max()+1,xs.min():xs.max()+1]; k=h*S/im.shape[0]; k=min(k,58*S/im.shape[1]); im[...,:3]*=im[...,3:]/255; im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); al=im[...,3]/255; L.put((im[...,:3]/np.maximum(al,1e-3)[...,None])[...,::-1].clip(0,255),al,int(cx*S)-im.shape[1]//2,int(cy*S)-im.shape[0]//2)
def posy(L):
    k=(110,64,34); ov(L,[(12,26),(48,26),(35,57),(25,57)],'#f2dcae',k); m=L.clipmask([(12,26),(48,26),(35,57),(25,57)]); ins(L,m,[(12,24),(30,24),(27,60),(20,60)],'#dcbc82')
    pic(L,'bk/hd_peony.png',26,16,21); pic(L,'bk/hd_daisy.png',27,44,21); pic(L,'bk/hd_rose.png',27,30,15); ov(L,smooth([(12,28),(21,34),(30,28),(39,34),(48,28),(44,38),(35,57),(25,57),(16,38)],True,5),'#fbeccb',k); ov(L,rnd(rect(23,44,37,50),2),'#e8637c',(120,34,54))
def hat(L):
    k=(120,76,28); br=ell(30,40,27,11,0,40); ov(L,br,'#f4ce7c',k); m=L.clipmask(br); ins(L,m,ell(30,45,24,9),'#dda94e'); cr=smooth([(13,38),(15,20),(23,12),(37,12),(45,20),(47,38),(30,43)],True,6); ov(L,cr,'#fbdc94',k); m=L.clipmask(cr); [L.stroke(smooth([(8,y),(30,y+5),(52,y)],False,5),1.1,'#dfb05c',clip=m) for y in(15,21,27)]
    ins(L,m,smooth([(8,28),(30,34),(52,28),(52,37),(30,43),(8,37)],True,4),'#e8637c'); L.stroke(cr,1.8,k,True)
    pic(L,'bk/hd_daisy.png',18,43,34)
def cat(L):
    k=(108,58,26); f=smooth([(9,8),(20,14),(40,14),(51,8),(55,26),(52,44),(40,53),(20,53),(8,44),(5,26)],True,7); ov(L,f,'#f6a95a',k); m=L.clipmask(f)
    for s in(-1,1): ins(L,m,[(30+s*18,14),(30+s*20,23),(30+s*12,17)],'#f9b9a8'); [ins(L,m,smooth([(30+s*27,y),(30+s*17,y+2.4),(30+s*27,y+5)],True,4),'#d97f34') for y in(29,37)]
    for x in(-6,0,6): ins(L,m,smooth([(30+x-2,8),(30+x+2,8),(30+x,23-abs(x)*.5)],True,4),'#d97f34')
    ins(L,m,ell(30,45,14,10),'#fff3dd'); L.stroke(f,1.8,k,True)
    for s in(-1,1): L.shape(ell(30+s*11,32,3.7,4.6,0,20),(58,32,22),line=0,bev=0,ga=0); L.shape(ell(30+s*11+1.2,30.2,1.5,1.7,0,10),'#ffffff',line=0,bev=0,ga=0); L.shape(ell(30+s*18.5,40,3.6,2.2,0,14),'#f58f86',line=0,bev=0,ga=0,al=.8)
    L.shape(smooth([(27,38),(33,38),(30,41.4)],True,4),'#e0606e',line=0,bev=0,ga=0); [L.stroke(smooth([(30,41),(30+s*2.6,45),(30+s*6,43.4)],False,5),1.5,k) for s in(-1,1)]
def palette(L):
    k=(108,64,30); p=smooth([(8,20),(24,8),(44,10),(56,25),(51,38),(40,37),(36,43),(39,51),(27,54),(11,45),(4,32)],True,8); ov(L,p,'#eebf82',k); m=L.clipmask(p); ins(L,m,smooth([(0,34),(16,44),(30,49),(44,48),(30,62),(4,54)],True,5),'#d59c58'); L.stroke(p,1.8,k,True)
    for x,y,c in((18,22,'#e8637c'),(31,17,'#fbd15a'),(44,22,'#7cc25e'),(14,35,'#6fb2e6'),(25,42,'#a77fe0')): ov(L,ell(x,y,5.2,4.6,0,18),c,mix(c,(60,30,30),.55),1.3); L.shape(ell(x+1.5,y-1.6,1.5,1.1,0,8),'#ffffff',line=0,bev=0,ga=0,al=.75)
P='/Users/ishani/Desktop/Projects/potted/'
IC=[bow,lambda L:pic(L,'bk/hd_daisy.png',52),lambda L:pic(L,'bk/hd_goldenrose.png',52),posy,lambda L:pic(L,'cn/up.png',50),hat,cat,palette]
import glob,sys
from PIL import Image
Image.open(P+'assets/cans3/'+[f for f in __import__('os').listdir(P+'assets/cans3') if 'blue' in f and 'up' in f][0]).save('bk/canup.png'); IC[4]=lambda L:pic(L,'bk/canup.png',48)
for i,L in enumerate(TB):
    I=Layer(60,60); IC[i](I); A=np.zeros((L.H*S,L.W*S),np.float32); ox,oy=int(32*S),int(6*S); a=I.a[...,3]; A[oy:oy+60*S,ox:ox+60*S]=a
    big=lambda r: np.clip((cv2.GaussianBlur(cv2.dilate((A>.5).astype(np.float32),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*int(r*S)+1,)*2)),(0,0),1.)-.5)*2.6+.5,0,1)
    clip=L.a[...,3].copy(); sh=np.roll(cv2.GaussianBlur(big(2.6),(0,0),2),(3,2),(0,1))*.28; L.put(C(CO[i][2])*.6,sh,0,0,clip); L.put(C('#fffaf0'),big(2.4),0,0); T=Layer(L.W,L.H); T.a[oy:oy+60*S,ox:ox+60*S]=I.a; L.over(T); out(L,f'bk/tab{i}.png')
W=Image.new('RGB',(700,640),(166,104,62))
for i in range(8): t=Image.open(f'bk/tab{i}.png'); W.paste(t,(20+(i//4)*330,10+(i%4)*156),t)
W.save('tv.png')
