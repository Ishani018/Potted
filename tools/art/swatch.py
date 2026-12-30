"""one small sample of each wallpaper for the decorating tray"""
import papers; from paint import *
P='/Users/ishani/Desktop/Projects/potted/assets/wall/'; import os; os.makedirs(P,exist_ok=True)
for n in papers.IDS:
    L=Layer(198,126); papers.draw(n,L,lambda u,v:(u*150,126-v*150),0,1.32,0,.84,L.clipmask([(0,0),(198,0),(198,126),(0,126)])); cv2.imwrite(P+f'swatch_{n}.webp',cv2.resize(L.a[...,:3][...,::-1].clip(0,255).round().astype(np.uint8),(198,126),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,88])
