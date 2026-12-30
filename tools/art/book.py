"""the open journal on the potting bench: cloth cover, stacked pages, ribbon, index tabs, page corner"""
from paint import *
import paint
W,H=1376,768
def out(L,f,q=None):
    a=np.clip(L.a[...,3],0,1); rgb=(L.a[...,:3]/np.maximum(L.a[...,3:],1e-3)).clip(0,255); cv2.imwrite(f,np.dstack([rgb[...,::-1],a*255]).round().astype(np.uint8))
def pagep(x0,x1,y0,y1,side,lift=9):   # one page: flat outside, rising in a soft hump before it dives into the spine
    t=np.linspace(0,1,26); hump=lift*np.sin(math.pi*np.clip((t-.45)/.55,0,1))**1.0-np.clip((t-.86)/.14,0,1)**2*(-8); xs=x0+(x1-x0)*t if side<0 else x1-(x1-x0)*t
    return np.vstack([np.stack([xs,y0-hump+8*np.clip((t-.9)/.1,0,1)**2],1),np.stack([xs,y1-hump*.8+8*np.clip((t-.9)/.1,0,1)**2],1)[::-1]])
def book():
    L=Layer(W,H); r=np.random.default_rng(4)
    ys=[-4,150,322,486,640,772]                                    # the bench: five broad boards
    for i in range(5):
        c=C(('#a9683c','#a16036','#ad6c40','#9e5e35','#a7663b')[i]); wood(L,rect(-10,ys[i],W+10,ys[i+1]),c,0,.45,i*7+3,line=0,bev=0,ga=.05,lines=16); L.stroke([(-10,ys[i+1]),(W+10,ys[i+1])],3.4,'#5e3018'); L.stroke([(-10,ys[i+1]+3.4),(W+10,ys[i+1]+3.4)],1.8,'#cf9058',al=.7)
        x=(420,1010,200,1190,640)[i]; L.stroke([(x,ys[i]+2),(x,ys[i+1])],2.6,'#5e3018'); [L.shape(ell(x+d,y,4,4,0,14),'#6b3a20',line=0,bev=0,ga=0) for d in(-15,15) for y in(ys[i]+26,ys[i+1]-24)]
    x0,x1,y0,y1=96,1258,30,742; mid=(x0+x1)/2
    cov=rnd(rect(x0,y0,x1,y1),20); L.shadow(cov,10,16,14,.42); L.shadow(cov,3,5,3,.35)
    L.shape(cov,'#4f7d4a',line=0,bev=0,ga=.10); m=L.clipmask(cov); L.shape(rect(x0,y1-12,x1,y1+4),'#355a36',line=0,bev=0,ga=0,clip=m); L.shape(rect(x0,y0-2,x1,y0+5),'#7fae68',line=0,bev=0,ga=0,clip=m)
    for x in np.arange(x0+16,x1-14,13): [L.stroke([(x,y),(x+7,y)],1.9,'#b9d58c') for y in(y0+10,y1-19)]
    for y in np.arange(y0+16,y1-24,13): [L.stroke([(x,y),(x,y+7)],1.9,'#b9d58c') for x in(x0+9,x1-9)]
    L.stroke(cov,3.4,(34,44,24),True); L.shape(rnd(rect(mid-24,y0-5,mid+24,y1+5),7),'#3f6a40',line=3,bev=0,ga=0,ink=(34,44,24))
    P0,P1,Q0,Q1=x0+20,x1-20,y0+20,y1-30
    for k in range(5,0,-1):                                       # the pages underneath, each peeking out a little
        for sd in(-1,1): a,b=(P0-0+k*0,mid) if sd<0 else (mid,P1); p=pagep(a-(k*1.4 if sd<0 else 0),b+(k*1.4 if sd>0 else 0),Q0,Q1+k*3.2,sd); L.shape(p,('#efdcb4','#dfc898')[k%2],line=1.5,bev=0,ga=0,ink='#a37c4c')
    G=[]
    for sd in(-1,1):
        a,b=(P0,mid) if sd<0 else (mid,P1); p=pagep(a,b,Q0,Q1,sd); L.shape(p,'#fdf3da',line=0,bev=0,ga=0); m=L.clipmask(p); w=b-a
        for f,al in((.30,.05),(.20,.07),(.115,.10),(.055,.16),(.022,.22)): xx=(mid-w*f,mid+2) if sd<0 else (mid-2,mid+w*f); L.shape(rect(xx[0],0,xx[1],H),'#c08a4a',line=0,bev=0,ga=0,clip=m,al=al,soft=3)     # stepped shade into the spine
        xx=(mid-w*.46,mid-w*.31) if sd<0 else (mid+w*.31,mid+w*.46); L.shape(rect(xx[0],0,xx[1],H),'#fffaea',line=0,bev=0,ga=0,clip=m,al=.6,soft=9)
        for _ in range(60): x,y=r.uniform(a+20,b-20),r.uniform(Q0+14,Q1-14); n=r.uniform(4,11); L.stroke(smooth([(x,y),(x+n*.5,y+r.uniform(-2,2)),(x+n,y+r.uniform(-1,1))],False,4),.9,'#e4cf9f',al=.7)      # paper fibres
        L.stroke(p,2.8,'#6e4522',True)
    L.stroke([(mid,Q0+12),(mid,Q1+5)],3.4,'#7a4e28')
    base=L; cv2.imwrite('bk/book.png',np.clip(L.a[...,:3][...,::-1],0,255).round().astype(np.uint8))
    for sd,n in((-1,'pageL'),(1,'pageR')):                      # each page on its own, for turning
        a_,b_=(P0,mid) if sd<0 else (mid,P1); p=pagep(a_,b_,Q0,Q1,sd); al=np.clip(cv2.dilate(L.clipmask(p),np.ones((5,5))),0,1); q=np.dstack([L.a[...,:3][...,::-1],al*255]).clip(0,255).round().astype(np.uint8); cv2.imwrite(f'bk/{n}.png',q[34*S:726*S,int(a_*S):int(b_*S)])
    L=Layer(W,H)
    # the bookmark: flat satin lying in the fold. It comes out from under the binding, and ends in a swallowtail just past the pages.
    ty,by=Q0+7,H-15; t=np.linspace(0,1,40); cx=mid+4*np.sin(t*5.2+.4)*np.sin(t*math.pi)+2*t; yy=ty+(by-ty)*t; hw=9.5-.8*np.sin(t*5.2+1.2)
    lf_,rt=np.stack([cx-hw,yy],1),np.stack([cx+hw,yy],1); rp=np.vstack([lf_,[(cx[-1],by-13)],rt[::-1]]); flat=np.vstack([lf_[:36],rt[:36][::-1]]); L.shadow(flat,5,2,3,.20)
    L.shape(rp,'#cf5148',line=0,bev=0,ga=0); m=L.clipmask(rp)
    for y in np.arange(ty,by,3.4): L.stroke([(mid-20,y),(mid+20,y+1.2)],.8,'#b9423c',clip=m,al=.38)               # the weave
    for d in(-hw+2.6,hw-2.6): L.stroke(np.stack([cx+d,yy],1),1.1,'#e88a78',clip=m,al=.9)                              # woven edges
    L.shape(rect(mid-20,Q1-14,mid+20,Q1+3),'#8e2c2c',line=0,bev=0,ga=0,clip=m,al=.30,soft=2.5); L.shape(rect(mid-20,ty-4,mid+20,ty+16),'#7c2422',line=0,bev=0,ga=0,clip=m,al=.45,soft=4)      # it bends over the page edge; shade under the binding
    L.stroke(rp,1.8,'#7c2422',True)
    L.shape(rnd(rect(mid-24,y0-5,mid+24,Q0+9),7),'#3f6a40',line=3,bev=0,ga=0,ink=(34,44,24)); L.stroke([(mid-15,Q0+2),(mid+15,Q0+2)],1.8,'#b9d58c')
    rx=int((mid-40)*S); a=L.a[:,rx:rx+80*S]; al=np.clip(a[...,3],0,1); cv2.imwrite('bk/ribbon.png',np.dstack([(a[...,:3]/np.maximum(a[...,3:],1e-3))[...,::-1],al*255]).clip(0,255).round().astype(np.uint8))
    u=np.linspace(0,1,120); g=np.interp(u,[0,.35,.62,.80,.93,1],[0,.03,.10,.02,.20,.42]); im=np.zeros((4,120,4),np.uint8); im[...,:3]=(24,58,104); im[...,3]=g*255; cv2.imwrite('bk/curl.png',im); im[...,3]=((1-u)**2*.55)*255; im[...,:3]=(16,34,62); cv2.imwrite('bk/cast.png',im)      # the roll of the paper at the crease, and the shadow it throws
    print((P0-0)/W,P1/W,Q0/H,Q1/H,mid/W)
def bits():
    for i,(c,d,l) in enumerate((('#e9c46a','#c4933a','#f8e0a0'),('#e88aa0','#bf5673','#f9bccb'),('#a68ad6','#7659ac','#cdb8f0'),('#ee9a5c','#c36a30','#fbc596'),('#7fb3d9','#4f83ac','#b8daf0'),('#8fbf6a','#5f9140','#c2e0a2'),('#e07a6a','#b04c40','#f5b0a2'),('#6dbfae','#3f8d7e','#abe2d5'))):
        L=Layer(100,74); p=rnd([(4,6),(80,6),(94,18),(94,54),(80,68),(4,68)],7); L.shape(p,c,line=0,bev=0,ga=0); m=L.clipmask(p); L.shape(rect(0,0,100,10),l,line=0,bev=0,ga=0,clip=m,al=.6); L.shape(rect(0,0,14,74),d,line=0,bev=0,ga=0,clip=m,al=.45,soft=2); L.stroke(p,2.8,INK,True); out(L,f'bk/tab{i}.png')
    L=Layer(96,96); f=[(94,6),(94,94),(6,94)]; L.shape(f,'#ecd6a6',line=0,bev=0,ga=0)         # the corner you pull: underside of the page, folded over
    fold=smooth([(94,6),(60,14),(26,26),(14,60),(6,94)],False,6); fl=np.vstack([[(94,6)],smooth([(94,6),(56,20),(22,22),(20,56),(6,94)],False,8),[(6,94)]]); L.a[:]=0; L.shape([(94,6),(94,94),(6,94)],'#e9d3a2',line=1.6,bev=0,ga=0,ink='#a37c4c')
    L.shadow(fl,-3,-3,3,.3); L.shape(fl,'#f3dfb0',line=0,bev=0,ga=0); m=L.clipmask(fl); L.shape([(94,6),(6,94),(30,94),(94,30)],'#d9ba80',line=0,bev=0,ga=0,clip=m,al=.6,soft=4); L.stroke(fl,2.6,'#6e4522',True)
    ar=[(30,46),(46,46),(46,36),(63,51),(46,66),(46,57),(30,57)]; ar=np.array(ar)*1.05+[-13,-9]; L.shape(rnd(ar,2.5),'#d9534a',line=2.2,bev=0,ga=0,ink='#7c2422'); out(L,'bk/corner.png')
    L=Layer(84,34); p=[(4,8),(10,5),(76,3),(80,8),(77,14),(81,20),(78,28),(8,31),(4,26),(7,19),(3,13)]; L.shape(p,'#f2d79a',line=0,bev=0,ga=0,al=.86); m=L.clipmask(p); [L.stroke([(x,0),(x-9,34)],2.2,'#fff0c4',clip=m,al=.6) for x in range(14,90,15)]; L.stroke(p,1.5,'#a57f45',True,al=.75); out(L,'bk/tape.png')
    L=Layer(190,190); r=np.random.default_rng(2)                                                          # a watercolour wash behind the chosen flower
    for k,al in((1,.34),(.9,.30),(.74,.22)): t=np.linspace(0,2*math.pi,40,endpoint=False); q=86*k*(1+.05*np.sin(3*t+k*9)+.035*np.sin(7*t+k*4)); L.shape(np.stack([95+np.cos(t)*q,95+np.sin(t)*q],1),'#b9d98a',line=0,bev=0,ga=0,al=al)
    out(L,'bk/wash.png')
if __name__=='__main__': bits(); book()
