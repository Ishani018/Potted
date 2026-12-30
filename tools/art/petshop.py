import cv2,numpy as np,sys,os
os.chdir('/private/tmp/claude-501/s/121676348360/scratchpad/sh'); sys.path[:0]=['.','../pets']
os.environ.pop('PS',None)
from clean import clean
from paint import *
import decor as DC
K=2508/1677; I=lambda v:int(round(v*K))
def bare(c):
    """the wall, posts and floor carried on behind the old plants"""
    b=c.copy()
    col=lambda x0,x1,y0,y1,ys: b.__setitem__((slice(I(y0),I(y1)),slice(I(x0),I(x1))),np.repeat(c[I(ys):I(ys)+6,I(x0):I(x1)].mean(0,keepdims=True),I(y1)-I(y0),0))
    col(326,528,12,262,266); b[I(12):I(262),I(326):I(431)]*=np.linspace(.88,1,I(262)-I(12))[:,None,None]; b[I(12):I(76),I(526):I(560)]=c[I(12):I(76),I(600):I(600)+I(560)-I(526)]; b[I(0):I(12),I(400):I(545)]=c[I(0):I(12),I(600):I(600)+1]                       # left basket: post and wall run straight up
    x0,x1=I(517),I(560); w=x1-x0; rail=c[I(74):I(120),I(795)-w:I(795)][:,::-1]; hk=np.zeros((rail.shape[0],w,1),np.float32); hk[:,:I(26)]=1; b[I(74):I(120),x0:x1]=rail*hk+c[I(74):I(120),x0:x1]*(1-hk)
    b[I(12):I(131),I(1128):I(1249)]=c[I(225):I(225)+6,I(1200):I(1245)].mean((0,1),keepdims=True); b[I(12):I(131),I(1249):I(1262)]=c[I(225):I(231),I(1249):I(1262)].mean(0,keepdims=True); b[I(0):I(12),I(1128):I(1250)]=c[I(0):I(12),I(1000):I(1000)+1]; b[I(128):I(212),I(1198):I(1262)]=np.repeat(c[I(216):I(216)+6,I(1198):I(1262)].mean(0,keepdims=True),I(212)-I(128),0)   # right basket: wall, then the picture's own corner turned round
    fl=c[I(130):I(205),I(1010):I(1063)][:,::-1]; xa=I(1195)-fl.shape[1]; rt=c[I(207):I(212),xa:I(1195)].mean(0)/np.maximum(fl[-8:].mean(0),1); rt=cv2.GaussianBlur(rt[None].astype(np.float32),(0,0),12).clip(.85,1.15); fl=fl*rt; w=np.ones(fl.shape[:2],np.float32)[...,None]; w[-14:]*=np.linspace(1,0,14)[:,None,None]; w[:,:20]*=np.linspace(0,1,20)[None,:,None]; o_=b[I(130):I(130)+fl.shape[0],xa:I(1195)].copy(); b[I(130):I(130)+fl.shape[0],xa:I(1195)]=fl*w+o_*(1-w); u=b[I(128):I(216),I(1125):I(1262)].clip(0,255).astype(np.uint8); hh=cv2.cvtColor(u,cv2.COLOR_BGR2HSV); gg=((hh[...,0]>24)&(hh[...,0]<90)&(hh[...,1]>45)).astype(np.uint8); gg=cv2.dilate(gg,np.ones((13,13))); b[I(128):I(216),I(1125):I(1262)]=cv2.inpaint(u,gg,5,cv2.INPAINT_TELEA)
    r=c[I(322):I(590),I(1052):I(1052)+4].mean(1,keepdims=True); b[I(322):I(590),I(1056):I(1249)]=np.repeat(r,I(1249)-I(1056),1); b[I(322):I(342),I(1056):I(1249)]=c[I(300):I(306),I(1205):I(1240)].mean((0,1),keepdims=True); b[I(322):I(342),I(1056):I(1198)]=c[I(322):I(342),I(1056):I(1198)]
    b[I(322):I(520),I(1249):I(1264)]=c[I(300):I(300)+4,I(1249):I(1264)].mean(0,keepdims=True); b[I(508):I(600),I(1245):I(1265)]=np.repeat(c[I(508):I(600),I(1052):I(1052)+4].mean(1,keepdims=True),I(1265)-I(1245),1); y0,y1=I(318),I(478); t=np.linspace(0,1,y1-y0)[:,None,None]; b[y0:y1,I(1263):I(1292)]=c[y0-4:y0,I(1263):I(1292)].mean(0,keepdims=True)*(1-t)+c[y1:y1+4,I(1263):I(1292)].mean(0,keepdims=True)*t
    y0,y1=I(568),I(596); X0,X1=I(1056),I(1298); k=c[I(597):I(602),X0:X1].mean(0); lim=I(1215)-X0; k[lim:]=k[lim-40:lim].mean(0); k=cv2.GaussianBlur(k[None],(0,0),25)[0][None]*np.linspace(.88,1,y1-y0)[:,None,None]; q=b[y0:y1,X0:X1]; warm=((q[...,2]-q[...,0]>45)&(q[...,2]<190))[...,None]; warm[:,:I(1255)-X0]=True; w2=cv2.GaussianBlur(cv2.erode(warm.astype(np.uint8),np.ones((3,3))).astype(np.float32),(0,0),1)[...,None]; b[y0:y1,X0:X1]=q*(1-w2)+k*w2
    hv=cv2.cvtColor((b/255).clip(0,1).astype(np.float32),cv2.COLOR_BGR2HSV); gm=((hv[...,0]>55)&(hv[...,0]<150)&(hv[...,1]>.25)); q=np.zeros_like(gm); q[I(76):I(262),I(500):I(560)]=1; gm=cv2.dilate((gm&q).astype(np.uint8),np.ones((7,7)))>0; b[gm]=c[I(300),I(500)]
    b[I(114):I(203),I(522):I(549)]=np.repeat(c[I(206):I(207)+1,I(522):I(549)].mean(0,keepdims=True),I(203)-I(114),0)
    lab=cv2.cvtColor((b/255).clip(0,1).astype(np.float32),cv2.COLOR_BGR2LAB); ref=cv2.cvtColor((c[I(300):I(301),I(500):I(501)]/255).astype(np.float32),cv2.COLOR_BGR2LAB); z=np.zeros(b.shape[:2],np.uint8); cv2.fillPoly(z,[np.int32(np.array([(432,13),(1262,13),(1262,540),(432,540)])*K)],1); cv2.rectangle(z,(I(1006),I(128)),(I(1198),I(338)),0,-1); d=lab-ref; sel=((np.abs(d[...,0])<16)&(np.abs(d[...,1])<4)&(np.abs(d[...,2])<8)&(z>0)).astype(np.uint8); sel=cv2.erode(sel,np.ones((3,3))); w=cv2.GaussianBlur(sel.astype(np.float32),(0,0),70); sm=cv2.GaussianBlur(b*sel[...,None],(0,0),70)/np.maximum(w,.01)[...,None]; ws=cv2.GaussianBlur(sel.astype(np.float32),(0,0),1.2)[...,None]; b=sm*ws+b*(1-ws)   # one even wall
    b[I(334):I(348),I(1194):I(1206)]=c[I(300),I(1220)]
    # leaves at the two front corners and on the door: filled from around them, then covered by the new plants
    h=cv2.cvtColor((c/255).astype(np.float32),cv2.COLOR_BGR2HSV); g=((h[...,0]>62)&(h[...,0]<122)&(h[...,1]>.42)).astype(np.uint8); m=np.zeros(g.shape,np.uint8)
    for x0,y0,x1,y1 in((0,676,166,938),(1530,735,1677,938),(0,0,86,220)): m[I(y0):I(y1),I(x0):I(x1)]=g[I(y0):I(y1),I(x0):I(x1)]
    m=cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15))),np.ones((9,9))); m[I(865):,:I(80)]=1; m[I(885):,I(1590):]=1
    sm=cv2.inpaint(cv2.resize(b.clip(0,255).astype(np.uint8),None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),cv2.resize(m,None,fx=.25,fy=.25,interpolation=cv2.INTER_NEAREST),5,cv2.INPAINT_TELEA); sm=cv2.resize(sm,(b.shape[1],b.shape[0]),interpolation=cv2.INTER_CUBIC).astype(np.float32); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.5)[...,None]
    return b*(1-m)+sm*m
def plants():
    L=Layer(1677,938); L.stroke([(1262,13),(1262.5,250),(1262,536)],1.7,'#8a6a48')
    DC.hang_plant(L,447,122,1.18,2,top=2,trails=((-.95,128),(-.45,58),(.35,50),(.95,104)))
    DC.hang_plant(L,1196,92,.86,5,top=2,trails=((-.95,92),(-.3,40),(.4,50),(.95,110)))
    DC.hang_plant(L,14,92,.98,8,top=-20,trails=((.1,84),(.62,116),(.95,60)))
    DC.floor_plant(L,1182,572,238,0)
    DC.floor_plant(L,34,985,318,4,flowers=False); DC.floor_plant(L,1655,985,268,6,flowers=False)
    [L.stroke([(75,177),e],3.2,'#3a2a22') for e in((49,216),(101,208))]; L.shape(ell(75,177,4,4),'#6a5a50',line=1.4,bev=1)
    return cv2.resize(L.a,(2508,1403),interpolation=cv2.INTER_AREA)
PL=plants()
def shop(src): c=bare(clean(cv2.imread(src))); return (c*(1-PL[...,3:])+PL[...,2::-1]).clip(0,255)
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor as T
    list(T(3).map(lambda n:cv2.imwrite(f'../pets/s_{n}.png',shop(f'../pets/{n}.webp').astype(np.uint8)),('petshop','petshop_food','petshop_foster'))); r=cv2.imread('../pets/s_petshop.png'); cv2.imwrite('../pets/s_shop.png',r); cv2.imwrite('../pets/s_v.png',cv2.resize(r,(1677,938),interpolation=cv2.INTER_AREA))
