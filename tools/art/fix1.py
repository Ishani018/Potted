s=open('nursery.py').read()
def R(a,b,n=1):
    global s
    assert a in s,a[:70]; s=s.replace(a,b,n)
# smooth bay shading
a=s.index("    clip=L.clipmask(rect(*I)); ys="); b=s.index("    for k,y in enumerate(shelves):\n        # board")
s=s[:a]+'''    clip=L.clipmask(rect(*I)); ys=[I[1]]+shelves
    for k,y in enumerate(ys):
        ny=(shelves+[I[3]])[k]; Y0,Y1,X0,X1=[int(v*S) for v in(y-4,ny+2,I[0],I[2])]; g=L.a[Y0:Y1,X0:X1,:3]; v,u=np.mgrid[0:Y1-Y0,0:X1-X0].astype(np.float32); t=v/(Y1-Y0); uu=u/(X1-X0); px=u/S; pr=(X1-X0)/S-px
        dark=.62*np.exp(-(t/.34)**1.6)+.42*np.exp(-(px/22)**1.4)+.26*np.exp(-(pr/16)**1.4); dark=np.clip(dark,0,.78); lit=np.clip(t-.25,0,1)*np.exp(-((uu-.55)/.42)**2)*.42
        g+=(np.array([228,140,80],np.float32)-g)*lit[...,None]*.8; g*=1-dark[...,None]*np.array([.80,.92,.90],np.float32)
'''+s[b:]
R("L.shape(rect(x0+30,y0+40,x1-30,y0+58),(38,14,16),line=0,bev=0,ga=0,al=.55,soft=5,clip=clip)","pass")
R("wood(L,[(I[0],y-9),(I[2],y-9),(I[2]+4,y+3),(I[0]-4,y+3)],'#c88650'","wood(L,[(I[0],y-9),(I[2],y-9),(I[2]+4,y+3),(I[0]-4,y+3)],'#d6955c'")
# brighter day
R("'#a9dcf2',line=0,bev=0,ga=-.55,hi=.75","'#bfe6f4',line=0,bev=0,ga=-.10,hi=.75")
R("win=np.exp(-((xx/S-60)/330)**2)*.10+np.exp(-((xx/S-1640)/260)**2)*.07","win=np.exp(-((xx/S-60)/330)**2)*.05+np.exp(-((xx/S-1640)/260)**2)*.03")
R("(sun*.15)","(sun*.20)"); R("im[:]=(im/255).clip(0,1)**1.04*255","m=im.mean(2,keepdims=True); im[:]=((((m+(im-m)*1.07)/255).clip(0,1)**.86)*255)")
R("(yy/h-.80)*1.0,0,.2)","(yy/h-.84)*1.0,0,.14)")
R("mix(('#d9bd97','#cdae88','#e2c8a2')","mix(('#e6cda6','#dbbf98','#efdab4')")
# lantern in its own space, basket lower, garland stops before it
R("lantern(236,196,-1)","lantern(250,176,-1)"); R("hangbasket(1384,60,150,42,4)","hangbasket(1386,70,168,40,4)"); R("print_(1350,262,62,128,1)","print_(1356,300,60,112,1)")
R("[(1130,92),(1220,104),(1300,88),(1392,100),(1450,88)],.13,21,13,8,.13","[(1040,86),(1110,98),(1190,86),(1270,98),(1335,82)],.14,20,12,8,.13"); R("(1218,30),(1300,34)","(1100,26),(1262,30)")
R("[(186,88),(270,102),(360,86),(450,104),(520,90)],.13,21,13,5,.13","[(186,86),(270,100),(360,86),(450,100),(540,84)],.14,20,12,5,.13")
R("[(1396,650),(1386,580),(1398,510),(1384,445),(1394,410)]","[(1396,650),(1384,590),(1400,530),(1386,470),(1392,436)]")
R("fern(o,178,630,205,3)","fern(o,140,628,184,3)"); R("'ppots/pot_12.png',178,712,112","'ppots/pot_12.png',140,712,108"); R("ell(190,712,64,12)","ell(152,712,62,12)")
for q in("262,682","262,718","ell(268,718"): R(q,q.replace("262","236").replace("268","242"))
open('nursery.py','w').write(s)
p=open('paint.py').read()
# calmer small leaves: softer rib, coloured line; vines thin out towards both ends
p=p.replace("L.stroke(T([(0,0),(.88,0)]),max(.8,wd*.07),np.minimum(col*1.45+12,255),clip=clip)","L.stroke(T([(.05,0),(.85,0)]),max(.8,wd*.06),np.minimum(col*1.28+6,255),clip=clip,al=.8)")
p=p.replace("ink=mix(col*.3,(18,32,16),.6),clip=clip)\n    L.shape(np.vstack([A","ink=mix(col*.42,(22,44,24),.5),clip=clip)\n    L.shape(np.vstack([A")
p=p.replace("i=r.integers(0,len(p)); t=math.atan2","i=int(r.beta(1.25,1.25)*(len(p)-1)); fd=.55+.45*math.sin(math.pi*min(1,max(0,i/(len(p)-1)*.92+.04))); t=math.atan2").replace("o=r.normal(0,spread*(.62 if lay==2 else .9))","o=r.normal(0,spread*fd*(.62 if lay==2 else .9))").replace("s=size*sz*r.uniform(.72,1.18);","s=size*sz*r.uniform(.72,1.18)*(.6+.4*fd);")
p=p.replace("ink=mix(c*.32,(16,34,16),.6))\n    L.stroke(q,1.3","ink=mix(c*.45,(18,44,24),.5))\n    L.stroke(q,1.3").replace("line=1.1,bev=2,bk=.6,ga=.12,ink=(120,84,66)","line=.9,bev=2,bk=.6,ga=.12,ink=(168,128,104)")
open('paint.py','w').write(p)
