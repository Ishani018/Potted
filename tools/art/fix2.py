s=open('nursery.py').read()
def R(a,b):
    global s
    assert a in s,a[:70]; s=s.replace(a,b,1)
R(".clip(0,1)**.86)*255)",".clip(0,1)**.93)*255)"); R("(im-m)*1.07","(im-m)*1.13")
R("L.shape(fl,'#a88a6c'","L.shape(fl,'#bb9a78'"); R(",'#c9a27c',r.uniform(0,.5)),line=1.7","  ,'#cfa983',r.uniform(0,.5)),line=1.2,ink='#94704f'")
R("L.shape(R,'#f4e6cb',line=2.2,bev=3,tex=cloth(.9,4))","L.shape(R,'#fbf0da',line=2.2,bev=3,ga=.04,tex=cloth(.25,4))")
R("o.shape(gl,'#ffd98a',line=0,bev=8,bk=-.5,ga=-.2)","o.shape(gl,'#ffe08a',line=0,bev=8,bk=-.35,ga=0,hi=.6)"); R("60,64),30,.26,(255,214,130)","66,70),26,.42,(255,216,130)")
# the potting shelf at the bottom left: stacked clay pots, a sack of soil, a trowel and twine, room left for the watering can
R("# iron rail for the hanging pots",'''def clay(o,x,y,w,h,c='#cf7443'):
    o.shape([(x-w*.40,y-h*.72),(x+w*.40,y-h*.72),(x+w*.29,y),(x-w*.29,y)],c,g=(1,.3),ga=.42,bev=5,tex=cloth(.5,int(x))); o.shape(rnd(rect(x-w/2,y-h,x+w/2,y-h*.70),4),c,g=(1,.3),ga=.42,bev=4,bk=.75); rimlight(o,[(x-w*.42,y-h*.95),(x+w*.2,y-h*.95)],1.6,.6)
o=Layer(W,H)
for x,n,w in((346,3,50),(396,2,46)):
    for j in range(n,0,-1): pass
    for j in range(n): 
        yy=646-j*17; o.shape(rnd(rect(x-w/2,yy-44,x+w/2,yy-29),4),('#cf7443','#d98250','#c66b3c')[j],g=(1,.3),ga=.42,bev=4,bk=.75) if 0 else None
    for j in range(n-1,-1,-1): clay(o,x,646-j*17,w,44,('#cf7443','#dc8453','#c86d3e')[j])
drop(L,o,9,4,6,.5); L.shadow(ell(372,645,56,6),0,0,3,.6)
o=Layer(W,H); q=[(446,646),(440,610),(448,578),(462,566),(500,563),(522,571),(530,604),(526,646)]; o.shape(smooth(q),'#e9d3a4',bev=11,ga=.25,tex=cloth(1.5,8)); 
for a,b in(((462,566),(456,590)),((482,563),(480,584)),((506,565),(512,588))): o.stroke([a,b],1.5,'#a98452')
for y in range(572,646,3): o.stroke([(444,y),(528,y)],.6,'#b8935f',al=.35,clip=o.clipmask(smooth(q)))
o.shape(rnd(rect(456,596,514,630),4),'#7fae63',line=1.8,bev=2,bk=.4); small(o,472,622,-1.0,24,14,'#e9f0c6',0,1.2); small(o,486,623,-1.9,22,13,'#d8e8ae',0,1.2); small(o,498,622,-1.2,20,12,'#e9f0c6',0,1.2); o.tube([(458,572),(486,575),(520,573)],3,'#a5703c',1.5)
drop(L,o,9,4,6,.5); L.shadow(ell(488,646,44,5),0,0,3,.6)
o=Layer(W,H); o.shape(rnd(rect(556,612,590,646),6),'#d9ae6c',bev=6,g=(1,0),ga=.3); [o.stroke(smooth([(556,616+i*4),(573,620+i*4),(590,616+i*4)],False),1.1,'#9a6c34') for i in range(7)]; o.shape(ell(573,613,17,5),'#ecc98c',line=1.8,bev=2); o.shape(ell(573,613,6,2),'#7a4c28',line=1,bev=0); drop(L,o,8,4,5,.5)
o=Layer(W,H); o.tube([(735,646-62),(728,646-30)],8,'#c9824a'); o.shape(smooth([(727,617),(738,622),(734,642),(724,646),(716,640),(718,620)]),'#9fb0b4',bev=5,bk=.8); drop(L,o,8,4,5,.5)
# iron rail for the hanging pots''')
open('nursery.py','w').write(s)
t=open('stock.py').read()
t=t.replace("(4,13,16,15,20,1)","(13,16,15,20,1,26)").replace("190,80,162,True","190,68,158,True").replace("cv2.imwrite('nursery_full","put('assets/cans/red.png',654,647,92) if __import__('os').path.exists(P+'assets/cans/red.png') else None\ncv2.imwrite('nursery_full"); open('stock.py','w').write(t)
