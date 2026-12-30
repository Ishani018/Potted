from paint import *; import papers,cv2
L=Layer(1600,800); 
for i,n in enumerate(papers.IDS[1:]+['stripe']):
    x,y=(i%4)*400,(i//4)*400; q=[(x+3,y+3),(x+397,y+3),(x+397,y+397),(x+3,y+397)]; papers.draw(n,L,lambda u,v:(x+u*225,y+400-v*225),0,1.8,0,1.8,L.clipmask(q),1.,3)
cv2.imwrite('ptest.png',cv2.cvtColor(L.a[...,:3].clip(0,255).astype(np.uint8),cv2.COLOR_RGB2BGR))
