p=open('paint.py').read()
a=p.index("def rope(L"); b=p.index("# ── layers and light")
p=p[:a]+'''def rope(L,x,y0,y1,w,col='#e6bd82'):
    """a post wound with thick rope"""
    c=C(col); L.shape(rect(x-w/2+1,y0,x+w/2-1,y1),c*.5,line=2.4,bev=0); m=L.clipmask(rect(x-w,y0,x+w,y1)); y=y0-2
    while y<y1+3: L.shape(smooth([(x-w/2-1,y+4),(x-w/2+1,y+.6),(x,y-1.2),(x+w/2-1,y-2.4),(x+w/2+1,y+1.2),(x+w/2-1,y+6.6),(x,y+8.4),(x-w/2+1,y+9.4)],True,4),col,hi=.6,lo=.5,g=(1,.35),ga=.42,bev=3,bk=.55,line=1.1,ink=c*.45,clip=m); y+=9.4
def basket(L,cx,cy,rx,ry,bx,h,col='#a5632f',rows=6,cols=11,seed=0,hang=False):
    """woven basket: fat rounded strands over and under, bent round the body; braided rim, dark mouth"""
    r=np.random.default_rng(seed); body=lambda t:(rx+(bx-rx)*t+math.sin(math.pi*t)*rx*.05 if not hang else rx*math.sqrt(max(.02,1-(t*.93)**2.3)))
    side=[(cx+body(t),cy+h*t) for t in np.linspace(0,1,14)]; O=side+list(ell(cx,cy+h,body(1),ry*.75,n=14,a0=0,a1=180))+[(2*cx-x,y) for x,y in side[::-1]]; dk=C(col)*.42; L.shape(O,dk,line=3,bev=0)
    rows=max(4,round(rows*.8)); cols=max(6,round(cols*.8)); M=L.clipmask(O)
    for j in range(rows):
        t0,t1=j/rows,(j+1)/rows
        for i in range(-1,cols+1):
            a0=math.pi*(i+(.5 if j%2 else 0))/cols; a1=a0+math.pi/cols
            if a1<.03 or a0>math.pi-.03: continue
            a0,a1=max(a0,0.0),min(a1,math.pi); f=lambda a,t:(cx-math.cos(a)*body(min(1,t)),cy+h*t+math.sin(a)*ry*(1-.25*t)); am=(a0+a1)/2; tm=(t0+t1)/2; d=(t1-t0)
            c=C(col)*(1+r.uniform(-.06,.06))*(1.22-.42*(am/math.pi)); L.shape(smooth([f(a0,tm),f(a0*.8+a1*.2,t0+d*.02),f(am,t0-d*.06),f(a0*.2+a1*.8,t0+d*.02),f(a1,tm),f(a0*.2+a1*.8,t1-d*.02),f(am,t1+d*.06),f(a0*.8+a1*.2,t1-d*.02)],True,4),c.clip(0,255),hi=.6,lo=.5,ga=.34,g=(.25,1),bev=4.2,bk=.75,line=.9,ink=dk,clip=M)
    L.shape(ell(cx,cy,rx+3.5,ry+2.5),C(col)*.9,line=2.6,bev=0); n=int(rx*.62)
    for i in range(n): a=2*math.pi*i/n; x,y=cx+math.cos(a)*(rx-.5),cy+math.sin(a)*(ry-.5); L.shape(ell(x,y,rx*.135,max(3.2,ry*.25),(.5 if math.sin(a)>0 else -.5),16),C(col)*(1.22-.2*math.cos(a)),line=1,bev=2.4,bk=.7,ga=.25,ink=dk)
    L.shape(ell(cx,cy,rx-rx*.10,ry-ry*.22),'#3a2016',line=1.5,bev=0,ga=.3,g=(0,-1))
'''+p[b:]
open('paint.py','w').write(p)
s=open('shop.py').read()
def R(a,b):
    global s
    assert a in s,a[:60]; s=s.replace(a,b,1)
R("GR='#2f7a45'; GD='#1f5a35'; GL='#4c9a57'","GR='#3a7d42'; GD='#265c33'; GL='#5b9f50'")
R("m=max(8,int(2*math.pi*k*46))","m=max(9,int(2*math.pi*k*21))"); R("line=.9,bev=2.2,bk=.6,ga=.22,g=(.5,1),ink=C(c)*.52)","line=.8,bev=3.2,bk=.6,ga=.2,g=(.5,1),ink=C(c)*np.array([.76,.66,.56]))"); R("0,120),1.4,C(c)*.55,True)","0,120),1.2,C(c)*np.array([.7,.58,.46]),True)")
R("D=mix(col,(70,40,80),.28)","D=C(col)*(np.array([.86,.70,.60]) if C(col)[2]<215 and C(col)[0]>240 else np.array([.74,.68,.80]))")
a=s.index("    for u,v in((-.24,-.05)"); b=s.index("    o.stroke(I,3,mix(col",a)
s=s[:a]+'''    cJ=o.clipmask(J)*cI
    for u,v,l in((-.20,-.10,.16),(.12,-.16,.18),(.22,.12,.14),(-.08,.16,.2)):   # soft creases where a pet has slept
        x,y=m+[u*w,v*hh]; k=smooth([(x-l*w/2,y+hh*.03),(x,y-hh*.045),(x+l*w/2,y+hh*.03)],False); o.stroke(k+[0,2.5],5,mix(cu,col,.75),clip=cJ,al=.35); o.stroke(k,1.5,mix(C(cu)*.7,col,.4),clip=cJ,al=.75)
'''+s[b:]
open('shop.py','w').write(s)
n=open('nursery.py').read(); open('nursery.py','w').write(n)
