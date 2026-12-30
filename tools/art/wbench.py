import json,glob,os,re; from PIL import Image
P='/Users/ishani/Desktop/Projects/potted/'; os.makedirs(P+'assets/bench',exist_ok=True); M={}
for f in glob.glob('bt/meta_*.json'): M.update(json.load(open(f)))
MAXW=dict(paper=760,wrap=720,box=640,ribbon=1000,bow=300,reel=160,bucket=376,rack=621,tray=693)
for n in M:
    im=Image.open(f'bt/{n}.png').convert('RGBA'); w=MAXW[n.split('_')[0]]
    if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save(P+f'assets/bench/{n}.webp',quality=90,method=6)
Image.open('rooms/table.png').convert('RGB').save(P+'assets/bench/table.webp',quality=88,method=6)
r=lambda n:f"require('../../assets/bench/{n}.webp')"
T={k:M[k] for k in('rack','tray')}
o="// Made by tools/art/btable.py: the bouquet table's loose things. Backs and fronts are separate so flowers can stand in between.\n"
o+="export const BENCH_BG = "+r('table')+";\nexport const BUCKETS = [\n"+''.join(f"  {{ back: {r(f'bucket_{c}_back')}, front: {r(f'bucket_{c}_front')} }},\n" for c in('cream','sage','blue'))+"];\n"
o+="// x, y, w, h in the 1376x768 picture\n"+''.join(f"export const {k.upper()} = {{ src: {r(k)}, x: {v[0]}, y: {v[1]}, w: {v[2]}, h: {v[3]} }};\n" for k,v in T.items())
o+="export const WRAPS = {\n"+''.join(f"  {a}: {{ back: {r(f'wrap_{b}_back')}, front: {r(f'wrap_{b}_front')} }},\n" for a,b in(('plain','kraft'),('layered','floral'),('fancy','floral')))+"};\n"
open(P+'src/engine/benchArt.js','w').write(o)
s=open(P+'src/engine/assets.js').read()
def block(name,body):
    global s; a=s.index('export const '+name+' = {'); b=s.index('\n};\n',a)+4; s=s[:a]+body+s[b:]
CK=[('Red','red'),('Pink','pink'),('Cream','cream'),('PinkFloral','pinkfloral'),('Green','green'),('CreamFloral','creamfloral')]
R=lambda n:f"require('../../assets/bench/{n}.webp')"
block('BOW_IMAGES','export const BOW_IMAGES = {\n'+''.join(f"  {c}: [{R(f'bow_{c}_0')}, {R(f'bow_{c}_1')}],\n" for _,c in CK)+'};\n')
block('BOX_IMAGES',f"export const BOX_IMAGES = {{\n  open: {R('box_open')}, closing: {R('box_closing')}, top: {R('box_top')}, iso: {R('box_top')},\n}};\n")
block('MAKE_IMAGES',f"export const MAKE_IMAGES = {{\n  paper: {R('paper_kraft')},        // kraft sheet\n  paperFancy: {R('paper_floral')},   // flowered sheet\n"+''.join(f"  spool{a}: {R(f'reel_{c}')}, ribbon{a}: {R(f'ribbon_{c}')},\n" for a,c in CK)+'};\n')
s=re.sub(r"export const BOUQUET_BG = .*\n","export { BENCH_BG as BOUQUET_BG } from './benchArt';\n",s); open(P+'src/engine/assets.js','w').write(s)
