# pet shop family, market and pet room: same grid; the four pet shop states share one palette so doors don't flicker
from px import *
import redraw as rd
from concurrent.futures import ProcessPoolExecutor as P
R=rd.R
def shop():
    ims=[load(R+f'petshop/shop_{s}.png') for s in('closed','food_open','foster_open','both_open')]
    h=ims[0].shape[0]; st=np.vstack([cv2.resize(i,(1672,940),interpolation=cv2.INTER_AREA) for i in ims])
    p=pixelate2(regrade(st,.25,1.0,1.0,(1,14)),836,120)
    for i,s in enumerate(('closed','food','foster','both')): cv2.imwrite(f'out/shop_{s}.png',p[i*470:(i+1)*470])
def one(a):
    n,f,g,c=a; o=load(R+f); cv2.imwrite(f'out/{n}.png',pixelate2(regrade(o,*g),836,c))
J=[('foster','foster/center.png',(.35,1.02,1.0,(1,14)),110),('aisle','petfood/aisle.png',(.2,1.0,1.0,(1,10)),120),('petroom','petroom.png',(.2,1.0,1.0,(1,14)),80),('trade','flowertradeshop.png',(.25,1.12,1.0,(2,12)),110)]
if __name__=='__main__':
    with P(5) as ex: a=ex.submit(shop); list(ex.map(one,J)); a.result()
