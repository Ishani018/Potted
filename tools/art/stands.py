"""Plant stands and empty vases, flat and clean: turned shapes from a half-profile, one light from the left."""
from house_out import *
import json,os
OUT='/Users/ishani/Desktop/Projects/potted/assets/stands2/'; os.makedirs(OUT,exist_ok=True); IK=(54,30,20); T=.24; META={}
W0,H0=420,520
def turned(L,cx,yb,prof,col,ink=IK,tex=None):
    """prof: [(radius,height)] from the foot up; the body, its shade side and the rings where it changes"""
    R=[(cx+r,yb-h) for r,h in prof]; Lf=[(cx-r,yb-h) for r,h in prof][::-1]; r0,h0=prof[0]; rt,ht=prof[-1]
    foot=[(cx+r0*math.cos(a),yb-h0+r0*T*math.sin(a)) for a in np.linspace(math.pi,0,20)]; o=Lf+foot[1:-1]+R; o=Lf+foot+R
    L.shape(o,col,line=3,ink=ink,bev=0,ga=.05,tex=tex); m=L.clipmask(o); L.shape([(cx+r*.42,yb-h) for r,h in prof]+[(cx+r+40,yb-h) for r,h in prof][::-1]+[(cx+r0+40,yb+r0),(cx+r0*.42,yb+r0)],C(col)*np.array([.74,.68,.70]),line=0,bev=0,ga=0,clip=m,al=.75,soft=1.2); L.shape([(cx-r*.80,yb-h) for r,h in prof]+[(cx-r*.62,yb-h) for r,h in prof][::-1],mix(col,'#fff6dc',.55),line=0,bev=0,ga=0,clip=m,al=.55,soft=1.6); L.stroke(o,3,ink,True); return m
def top(L,cx,y,r,col,fill=None,k=1.): L.shape(ell(cx,y,r,r*T),C(col)*k,line=3,ink=IK,bev=0,ga=.06); fill is not None and L.shape(ell(cx,y+1,r*.84,r*T*.76),fill,line=2,ink=IK,bev=0,ga=.3,g=(0,-1))
def ring(L,m,cx,y,r,col,w=4): L.stroke([(cx+r*math.cos(a),y+r*T*math.sin(a)) for a in np.linspace(math.pi,0,24)],w,col,clip=m)
def sprig(L,m,x,y,k,fl='#e79a86',lf='#7f9a58',sg=1): 
    L.stroke(smooth([(x-22*k*sg,y+24*k),(x-4*k*sg,y+6*k),(x+20*k*sg,y-16*k)],False,6),2.6*k,lf,clip=m)
    for dx,dy,a in((-14,16,-2.4),(-4,6,-.4),(8,-4,-2.0),(16,-10,.1)): L.shape(ell(x+dx*k*sg+math.cos(a)*8*k*sg,y+dy*k+math.sin(a)*8*k,9*k,4.2*k,a*sg),lf,line=0,bev=0,ga=0,clip=m)
    if fl: [L.shape(ell(x+(4+9*math.cos(t))*k,y+(-6+9*math.sin(t))*k,6.4*k,6.4*k),fl,line=0,bev=0,ga=0,clip=m) for t in np.linspace(0,6.28,6)[:-1]]; L.shape(ell(x+4*k,y-6*k,4.4*k,4.4*k),'#f3c869',line=0,bev=0,ga=0,clip=m)
def save(L,n):
    a=L.image(); ys,xs=np.where(a[...,3]>6); q=a[ys.min():ys.max()+1,xs.min():xs.max()+1]; cv2.imwrite(OUT+n+'.webp',q,[cv2.IMWRITE_WEBP_QUALITY,95]); cv2.imwrite('rooms/st_'+n+'.png',q); META[n]=(q.shape[1],q.shape[0])
new=lambda:Layer(W0,H0); cx=210; WD='#9a6238'; CR='#efe0c0'
# pedestal table, turned leg on three feet
L=new()
for sx,yy in((-1,470),(1,470),(0,488)): q=smooth([(cx+sx*4,400),(cx+sx*46,424),(cx+sx*82,yy)],False,8) if sx else [(cx,400),(cx,yy)]; L.tube(q,17,WD)
turned(L,cx,430,[(14,0),(20,20),(13,40),(24,78),(26,104),(13,140),(11,230),(19,262),(11,284),(30,312)],WD,tex=grain(90,.8,2)); L.shape(ell(cx,122,98,25),C(WD)*.72,line=3,ink=IK,bev=0,ga=0); top(L,cx,108,98,WD,k=1.12); L.stroke([(cx+80*math.cos(a),108+19*math.sin(a)) for a in np.linspace(0,6.28,50)],2,C(WD)*.8); save(L,'pedestal')
# fluted column
L=new(); m=turned(L,cx,480,[(92,0),(92,26),(76,40),(66,52),(62,330),(74,346),(90,362),(90,386)],CR)
for x in(-40,-20,0,20,40): L.stroke([(cx+x,430),(cx+x,150)],3,C(CR)*.80,clip=m)
for y in(454,428,150,134): ring(L,m,cx,y,90 if y>450 else 66 if y>140 else 74,C(CR)*.62,2.6)
sprig(L,m,cx-14,300,1.25); sprig(L,m,cx+20,370,1.0,sg=-1); top(L,cx,94,90,CR,k=1.02); save(L,'column')
# iron café table
L=new(); I='#4d6147'
for sx in(-1,1): L.tube(smooth([(cx+sx*64,130),(cx+sx*30,250),(cx+sx*34,360),(cx+sx*88,470)],False,10),10,I); L.tube(smooth([(cx+sx*88,470),(cx+sx*104,458),(cx+sx*96,444),(cx+sx*84,452)],False,8),7,I); L.tube(smooth([(cx+sx*8,220),(cx+sx*30,180),(cx+sx*56,190),(cx+sx*44,214),(cx+sx*34,202)],False,8),6,I)
L.tube([(cx,130),(cx,484)],10,I); L.tube([(cx-34,340),(cx+34,340)],8,I); L.shape(ell(cx,120,104,27),C(I)*.8,line=3,ink=IK,bev=0,ga=0); top(L,cx,108,104,CR); mm=L.clipmask(ell(cx,108,88,20)); sprig(L,mm,cx-34,108,.55,None); sprig(L,mm,cx+36,108,.55,None,sg=-1); L.stroke([(cx+88*math.cos(a),108+20*math.sin(a)) for a in np.linspace(0,6.28,50)],2.4,'#8aa06a'); save(L,'iron')
# eight vases and planters
def pot(n,prof,col,deco=None,yb=440,rim=None,fill='#4a3226'):
    L=new(); m=turned(L,cx,yb,prof,col); r,h=prof[-1]; deco and deco(L,m,yb); top(L,cx,yb-h,r,rim or col,fill,1.04); return L
L=new(); [L.tube(smooth([(cx+s*34,122),(cx+s*78,120),(cx+s*84,176),(cx+s*66,196)],False,8),11,CR) for s in(-1,1)]; m=turned(L,cx,470,[(48,0),(50,14),(78,90),(100,190),(94,250),(60,300),(38,330),(36,370),(48,392)],CR); sprig(L,m,cx-34,300,1.6); sprig(L,m,cx+34,350,1.4,sg=-1); [ring(L,m,cx,y,60,'#8aa06a',4) for y in(168,)]; top(L,cx,78,48,CR,'#4a3226'); save(L,'vase_01')
def scal(col): return lambda L,m,yb:[L.stroke([(cx-128+i*32+16*math.cos(a)+16,yb-120+14*math.sin(a)+T*110*math.sqrt(max(0,1-((-112+i*32)/128)**2))) for a in np.linspace(math.pi,0,10)],4,col,clip=m) for i in range(8)]
save(pot('v2',[(66,0),(70,10),(110,50),(126,100),(116,146),(104,160),(112,168),(112,190)],'#c97a50',scal('#a65a38')),'vase_02')
save(pot('v3',[(64,0),(66,16),(104,54),(122,108),(112,158),(100,174),(110,182),(110,206)],'#86a06a',scal('#66804e')),'vase_03')
L=pot('v4',[(50,0),(54,12),(92,60),(104,118),(82,176),(52,214),(50,236),(78,270)],'#dfa09a',lambda L,m,yb:(sprig(L,m,cx-36,yb-104,1.5,'#fff3e2'),sprig(L,m,cx+38,yb-64,1.2,'#fff3e2',sg=-1))); save(L,'vase_04')
def weave(L,m,yb):
    for j,y in enumerate(range(12,196,17)):
        for i in range(-7,8): x=cx+i*21+(j%2)*10.5; d=T*108*math.sqrt(max(0,1-((x-cx)/125)**2)); L.shape(rnd(rect(x-10,yb-y-14+d*.9,x+10,yb-y+1+d*.9),6),C('#c99355')*(1. if x<cx+45 else .8),line=1.8,ink=(110,66,34),bev=0,ga=0,clip=m)
L=new(); [L.tube(smooth([(cx+s*108,244),(cx+s*140,222),(cx+s*138,276),(cx+s*108,284)],False,8),12,'#bf8646') for s in(-1,1)]; m=turned(L,cx,440,[(92,0),(100,40),(114,120),(118,190)],'#c48d50'); weave(L,m,440); top(L,cx,250,118,'#bf8646','#5a3a24'); save(L,'vase_05')
def staves(L,m,yb):
    for x in(-78,-48,-16,16,48,78): L.stroke([(cx+x*.94,yb+30),(cx+x*1.06,yb-100),(cx+x*.98,yb-215)],2.6,C(WD)*.6,clip=m)
    for y,r in((168,118),(52,116)): L.stroke([(cx+r*math.cos(a),yb-y+r*T*math.sin(a)) for a in np.linspace(math.pi,0,30)],20,(60,44,38),clip=m); L.stroke([(cx+r*math.cos(a),yb-y+r*T*math.sin(a)) for a in np.linspace(math.pi,0,30)],15,'#8a8078',clip=m)
save(pot('v6',[(102,0),(112,50),(118,110),(112,170),(106,206)],WD,staves),'vase_06')
def flute(L,m,yb): [L.stroke(smooth([(cx+x*.34,yb-120),(cx+x*.92,yb-170),(cx+x,yb-236)],False,6),3,C(CR)*.78,clip=m) for x in(-84,-56,-28,0,28,56,84)]
L=new(); L.shape(rnd(rect(cx-66,416,cx+66,452),4),C(CR)*.96,line=3,ink=IK,bev=0,ga=.08); m=turned(L,cx,420,[(50,0),(34,20),(22,44),(24,74),(40,96),(82,120),(100,164),(98,220),(112,236),(112,250)],CR); flute(L,m,420); top(L,cx,170,112,CR,'#4a3226'); save(L,'vase_07')
L=new(); L.tube(smooth([(cx-84,380),(cx-124,362),(cx-134,316),(cx-164,300)],False,8),24,CR); L.tube(smooth([(cx+84,330),(cx+140,316),(cx+146,372),(cx+88,396)],False,8),13,CR); m=turned(L,cx,440,[(56,0),(60,10),(92,46),(98,84),(78,124),(56,136),(58,148)],CR); sprig(L,m,cx-28,382,1.4); sprig(L,m,cx+36,402,1.1,sg=-1); top(L,cx,292,58,CR,'#4a3226'); save(L,'vase_08')
json.dump(META,open('stands.json','w')); print(META)
