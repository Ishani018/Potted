from paint import *; import re
P='/Users/ishani/Desktop/Projects/potted/'; t=open(P+'src/engine/assets.js').read(); L=Layer(1672,941); b=cv2.imread('nursery_bg2x.png').astype(np.float32); L.a[...,:3]=b[...,::-1]; L.a[...,3]=1
def put(f,cx,feet,w,h=None,top=False,sh=True):
    p=cv2.imread(P+f,-1); 
    if h: w=min(w,h*p.shape[1]/p.shape[0])
    H=w*p.shape[0]/p.shape[1]; feet=feet+H if top else feet
    if sh: 
        o=Layer(1672,941); sprite(o,P+f,cx,feet,w); 
        if not top: L.shadow(ell(cx+2,feet-3,w*.44,5),0,0,3,.75)
        drop(L,o,9,3 if not top else 9,6,.48)
for row,ids in zip((288,402,516),((13,16,15,20,1,26),(5,8,10,22,17,30),(11,14,18,3,29,25))):
    for i,n in enumerate(ids): put(f'assets/ppots/pot_{n:02d}.png',322+460*(i+.5)/6,row+1,70,82)
HO=dict(re.findall(r"(\w+): \{[^}]*?assets/(hpots/[^']+)'",t)); print(HO)
for i,k in enumerate(("macramethin","terracotta","basket","chain","bowl","barrel")): put('assets/'+HO[k],858+434*(i+.5)/6,190,68,158,True)
SE=['daisy','snapdragon','poppy','marigold','peony','hydrenga','rose','stringofpearls','Philodendron','jasmine','petunia','Bougainvillea']
for i,k in enumerate(SE): put(f'assets/seeds4/{k}.png',858+434*(i%4+.5)/4,(462,557,647)[i//4]+1,86,74)
put('assets/cans/red.png',654,647,92) if __import__('os').path.exists(P+'assets/cans/red.png') else None
cv2.imwrite('nursery_full.png',L.image()[...,:3])
