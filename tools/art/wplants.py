import json,re,os,shutil,cv2,numpy as np; from PIL import Image
P='/Users/ishani/Desktop/Projects/potted/'
def ed(f,*rs):
    s=open(P+f).read()
    for a,b in rs:
        assert a in s,(f,a[:70]); s=s.replace(a,b,1)
    open(P+f,'w').write(s)
# plants
M=json.load(open('hg/meta.json')); K=dict(philodendron='Philodendron',bougainvillea='Bougainvillea'); o="export const HANGING_PLANT_ART = {\n"
for n in('bougainvillea','jasmine','petunia','philodendron','stringofpearls'):
    e=[]
    for w in('','w'):
        r=[]
        for st in(1,2,3):
            k=f'{n}_{st}{w}'; c=[]
            for j,x in((1,'f'),(0,'b')):
                m=M[k][j]
                if not m: c.append('null'); continue
                Image.open(f'hg/{k}{x}.png').save(P+f'assets/plants/h_{k}{x}.webp',quality=92,method=5); c.append(f"{{ src: require('../../assets/plants/h_{k}{x}.webp'), w: {m['w']}, h: {m['h']}, ax: {m['ax']}, ay: {m['ay']} }}")
            r.append(c[0] if c[1]=='null' else c[0][:-2]+f", back: {c[1]} }}")
        e.append('['+', '.join(r)+']')
    o+=f"  {K.get(n,n)}: {{ fresh: {e[0]}, dry: {e[1]} }},\n"
s=open(P+'src/engine/plants.js').read(); a=s.index('export const HANGING_PLANT_ART'); b=s.index('};\n',a)+3; open(P+'src/engine/plants.js','w').write(s[:a]+o+'};\n'+s[b:])
