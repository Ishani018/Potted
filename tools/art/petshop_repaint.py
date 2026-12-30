"""Trace the artist's picture exactly and repaint it like the other rooms: each colour area is laid flat with matte shading, the ink is drawn again in the same warm brown, then the same paper grain and last light as the drawn rooms.
repaint.py CLEAN_COPY OUT  (runs from the drawing kit folder)"""
import sys,cv2,numpy as np; import paint,space; from paint import *; from trace_background import flow,along
src,out=sys.argv[1:3]; I=cv2.imread(src).astype(np.float32); h,w=I.shape[:2]; q=w/1677
lab=lambda a:cv2.cvtColor((a/255).clip(0,1).astype(np.float32),cv2.COLOR_BGR2LAB); rgb=lambda a:cv2.cvtColor(a.astype(np.float32),cv2.COLOR_LAB2BGR).clip(0,1)*255
L0=lab(I); l=L0[...,0]
# 1 the ink: thin dark lines, found at two widths
e=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(r*q)*2+1,)*2)
bh=cv2.morphologyEx(l,cv2.MORPH_BLACKHAT,e(3)); raw=np.clip((bh-5)/13,0,1)*np.clip((60-l)/16,0,1); tx,ty,_=flow(cv2.GaussianBlur(l,(0,0),.8*q),0,1.5*q)
ink=along(np.dstack([raw]*3).astype(np.float32),tx,ty,9,.8*q,4.2*q)[...,0]; ink=cv2.GaussianBlur(np.maximum(ink,raw*.9),(0,0),.55*q); ink=np.clip((ink-.20)/.22,0,1)      # each line is followed along its length, so it never breaks
fine=np.clip((cv2.GaussianBlur(ink,(0,0),6*q)-.17)/.05,0,1); hm=np.zeros((h,w),np.float32)
for p in(((355,0),(545,0),(548,265),(350,265)),((1128,14),(1258,14),(1258,212),(1128,212)),((0,0),(92,0),(92,170),(76,172),(64,206),(56,226),(20,214),(0,170)),((1064,318),(1290,318),(1290,482),(1240,482),(1234,584),(1112,584),(1106,482),(1064,482)),((0,674),(136,674),(170,808),(126,858),(82,892),(74,938),(0,938)),((1677,716),(1572,738),(1526,884),(1570,916),(1602,938),(1677,938)),((224,436),(460,430),(460,500),(352,566),(224,562)),((458,430),(826,430),(826,500),(458,500)),((1300,640),(1592,640),(1592,672),(1372,686),(1366,704),(1300,704)),((366,580),(674,580),(674,708),(366,708)),((128,684),(500,684),(500,824),(128,824))): cv2.fillPoly(hm,[np.round(np.array(p)*q).astype(np.int32)],1)
cv2.ellipse(hm,(int(898*q),int(745*q)),(int(392*q),int(116*q)),0,0,360,1,-1); [cv2.ellipse(hm,(int(cx*q),int(cy*q)),(int(rx*q),int(ry*q)),0,0,360,1,int(t*q)) for cx,cy,rx,ry,t in((902,720,152,39,20),(899,736,322,92,26))]
fine=np.maximum(cv2.GaussianBlur(fine.astype(np.float32),(0,0),1.5*q),hm); fine=np.where(hm>0,1,np.clip((fine-.35)/.3,0,1)).astype(np.float32); own=np.clip((bh-6)/14,0,1)*fine; ink=ink*(1-fine)      # plants, braid and printed cloth keep the artist's own fine lines, whole
keep=np.zeros((h,w),np.float32); [cv2.rectangle(keep,(int(a*q),int(b*q)),(int(c*q),int(d*q)),1,-1) for a,b,c,d in((526,86,792,352),(1396,342,1424,382),(1630,382,1664,424),(130,420,170,498))]; wall=cv2.GaussianBlur(L0,(0,0),14*q); wc=np.array([np.median(L0[int(250*q):int(270*q),int(740*q):int(790*q),z]) for z in range(3)]); far=np.sqrt(((L0-wc)*[.8,1,1]).__pow__(2).sum(-1)); obj=np.clip((far-20)/10,0,1); obj[int(400*q):]=1; keep=cv2.GaussianBlur((keep*obj).astype(np.float32),(0,0),.8*q); ink=ink*(1-keep)   # straps, clips and brass are painted, not lined
wrap=np.clip((bh-7)/14,0,1)*np.clip((40-l)/18,0,1)*keep*(np.hypot(L0[...,1],L0[...,2])<14)
# 2 the paint: the same areas without the ink, laid flat
hole=(cv2.dilate(ink,e(1))>.25).astype(np.uint8); small=.5; s_=lambda a,i=cv2.INTER_AREA:cv2.resize(a,(int(w*small),int(h*small)),interpolation=i)
fill=cv2.inpaint(s_(I).round().clip(0,255).astype(np.uint8),s_(hole,cv2.INTER_NEAREST),3,cv2.INPAINT_TELEA); fill=cv2.resize(fill,(w,h),interpolation=cv2.INTER_CUBIC).astype(np.float32); m=cv2.GaussianBlur(hole.astype(np.float32),(0,0),.6*q)[...,None]; P=I*(1-m)+fill*m
A=lab(P).astype(np.float32)
for _ in range(3): A=cv2.bilateralFilter(A,int(7*q)|1,9,2.6*q)
big=A.copy(); A0=L0.copy(); g=cv2.GaussianBlur(A[...,0],(0,0),9*q); d=A[...,0]-g; d=np.where(d>0,np.tanh(d/11)*8,d*.92); A[...,0]=(g+d)*(1-keep)+A0[...,0]*keep; A[...,1]=A[...,1]*(1-keep)+A0[...,1]*keep; A[...,2]=A[...,2]*(1-keep)+A0[...,2]*keep                            # matte: the plastic glints come down
sh_=cv2.GaussianBlur(np.clip(fine,0,1),(0,0),5*q); A[...,0]=A[...,0]*(1-sh_*.8)+np.minimum(L0[...,0],g+14)*sh_*.8; A[...,1:]=A[...,1:]*(1-sh_[...,None]*.7)+L0[...,1:]*sh_[...,None]*.7
# 3 colours of the same family as the other rooms: a little less burnt orange, still warm and bright
L_,a_,b_=[A[...,i] for i in range(3)]; C_=np.hypot(a_,b_); H_=np.degrees(np.arctan2(b_,a_)); pk=lambda c,wd:np.exp(-((H_-c)/wd)**2); k=1-(.12*pk(58,22)+.05*pk(78,16)+.08*pk(18,22)+.09*pk(138,24)+.08*pk(-80,34))*np.clip((C_-14)/24,0,1); k=k*(1-keep)+keep; A[...,1]*=k; A[...,2]*=k; AB=A[...,1:].copy(); A[...,0]=np.where(L_<50,L_+ (50-L_)*.10,L_)
P=rgb(A)
# 4 ink again, solid and warm
IK=np.array([16,26,46],np.float32); a=(ink*.93)[...,None]; P=P*(1-a)+IK*a
# 5 paper grain and the last light, shared with the other rooms
paint.S=space.S=q; W,H=1677,938; o=type('o',(),{})(); space.W,space.H=W,H; Y,X=np.mgrid[0:h,0:w].astype(np.float32)
n=noise(h,w,46*q,38*q,3)*.014+noise(h,w,30*q,3*q,5)*.005+noise(h,w,12*q,10*q,7)*.010; P=P*(1+n[...,None])
o.a=np.dstack([P[...,::-1],np.ones((h,w),np.float32)]).astype(np.float32); space.finish(o,(230,120),warm=.08,bloom=.06,vig=.12); F=lab(o.a[...,2::-1].astype(np.float32)); PB=lab(P); F[...,1:]=PB[...,1:]; cv2.imwrite(out,rgb(F).round().astype(np.uint8))   # the light changes how bright, never the hue
