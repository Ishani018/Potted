import json,re; from PIL import Image
P='/Users/ishani/Desktop/Projects/potted/'; M=json.load(open('hg/meta.json')); t=open(P+'src/engine/assets.js').read()
H={k:(f,*map(int,v)) for k,f,*v in re.findall(r"(\w+): \{ src: require\('../../(assets/hpots/[^']+)'\), w: (\d+), h: (\d+), cx: (\d+), cy: (\d+), sw: (\d+)",t)}
bg=Image.open('room_balcony.png').convert('RGB'); W=Image.new('RGB',(2000,1500)); 
b=Image.open(P+'assets/rooms/balcony.webp').crop((620,120,2120,720)).resize((2000,800)); W.paste(b.crop((0,0,2000,500)),(0,0)); W.paste(b.crop((0,0,2000,500)),(0,500)); W.paste(b.crop((0,0,2000,500)),(0,1000))
pots=['basket','macrame','terracotta','chain','bowl']
def put(im,x,y): W.paste(im,(round(x),round(y)),im)
for r,sfx in enumerate(('3','2','3w')):
    for i,k in enumerate(('petunia','jasmine','bougainvillea','philodendron','stringofpearls')):
        f,w,h,cx,cy,sw=H[pots[i]]; x0,y0=200+i*400-cx,10+r*500; q=sw/212; m=M[f'{k}_{sfx}']
        for j,n in((0,'b'),(None,None),(1,'f')):
            if n is None: p=Image.open(P+f).convert('RGBA'); put(p,x0,y0); continue
            a=m[j]; 
            if a: im=Image.open(f'hg/{k}_{sfx}{n}.png'); put(im.resize((round(a['w']*q),round(a['h']*q)),3),x0+cx-a['ax']*q,y0+cy-a['ay']*q)
W.save('hv.png')
