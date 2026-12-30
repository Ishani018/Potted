import json,shutil,re; from PIL import Image
P='/Users/ishani/Desktop/Projects/potted/'; M=json.load(open('sf/meta.json')); R=('goldenrose','moonbell','dreamhydrangea','blushmonstera','midnightlily','frostrose','bleedingheart','ivoryhibiscus'); o='export const SHELF_PLANTS = {\n'
for n in('daisy','hydrangea','marigold','peony','poppy','rose','snapdragon')+R:
    e=[]
    for w in('','w'):
        r=[]
        for st in((1,2) if n in R else (1,2,3)): k=f'{n}_{st}{w}'; m=M[k]; Image.open(f'sf/{k}.png').save(P+f'assets/plants/s_{k}.webp',quality=92,method=5); r.append(f"{{ src: require('../../assets/plants/s_{k}.webp'), w: {m['w']}, h: {m['h']}, ax: {m['ax']}, ay: {m['ay']} }}")
        e.append('['+', '.join(r)+']')
    o+=f"  {'hydrenga' if n=='hydrangea' else n}: {{ fresh: {e[0]}, dry: {e[1]} }},\n"
s=open(P+'src/engine/plants.js').read(); a=s.index('export const SHELF_PLANTS'); b=s.index('};\n',a)+3; open(P+'src/engine/plants.js','w').write(s[:a]+o+'};\n'+s[b:])
shutil.copy('hud/drop.png',P+'assets/ui/drop.png')
def ed(f,*rs):
    s=open(P+f).read()
    for a,b in rs: assert a in s,(f,a[:60]); s=s.replace(a,b)
    open(P+f,'w').write(s)
