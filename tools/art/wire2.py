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
ed('src/components/HangingArt.js',("  let pw = 0, ph = 0, left = 0, top = 0;","  const back = pl && pl.back;      // the leaves that stand behind the ropes\n  let pw = 0, ph = 0, left = 0, top = 0, q = 0;"),("const q = m.sw","q = m.sw"),
 ("      <View style={{ position: 'absolute', left: 0, top: 0, width: w, height: vis, overflow","      {back && <LivePlant pic={back} left={m.cx * s - back.ax * q} top={m.cy * s - back.ay * q - cut} width={back.w * q} height={back.h * q} hanging seed={seed} nudge={nudge} still={still} />}\n      <View style={{ position: 'absolute', left: 0, top: 0, width: w, height: vis, overflow"))
# cans
m=json.load(open('can/meta.json')); os.makedirs(P+'assets/cans3',exist_ok=True); o="export const CAN_IMAGES = {\n"
for c in('blue','red'):
    f={}
    for k in('up','mid','pour1','pour2'): Image.open(f'can/{c}_{k}.png').save(P+f'assets/cans3/{c}_{k}.webp',quality=92,method=5); w,h=m[f'{c}_{k}']; f[k]=f"{{ src: require('../../assets/cans3/{c}_{k}.webp'), w: {w}, h: {h} }}"
    o+=f"  {c}: {{ up: {f['up']}, tilt: {f['mid']}, mid: {f['mid']}, pour: [{f['pour1']}, {f['pour2']}] }},\n"
s=open(P+'src/engine/assets.js').read(); a=s.index('export const CAN_IMAGES'); b=s.index('};\n',a)+3; s=s[:a]+o+'};\n'+s[b:]
s=s.replace("wateringcan1: require('../../assets/wateringcan1.png')","wateringcan1: require('../../assets/cans3/blue_up.webp')").replace("wateringcan2: require('../../assets/wateringcan2.png')","wateringcan2: require('../../assets/cans3/blue_mid.webp')"); open(P+'src/engine/assets.js','w').write(s)
ed('src/components/WateringCan.js',("CAN_IMAGES, SFX }","CAN_IMAGES, SFX, SOFT_SHADOW }"),("const BASE_CAN_SIZE = 135;","const BASE_CAN_SIZE = 118;"),("        <Image source={frame.src}","        {!isDragging && <Image source={SOFT_SHADOW} resizeMode=\"stretch\" style={{ position: 'absolute', left: size * 0.22, width: size * 0.72, top: (size + frame.h * k) / 2 - size * 0.09, height: size * 0.16 }} />}\n        <Image source={frame.src}"))
# buttons
MP=dict(i_gear='gear',i_map='map',i_bag='bag',i_book='book',i_left='back',i_right='fwd',i_close='close',i_plus='plus',i_minus='minus',i_check='check',i_play='play',i_info='info',i_turn='turn',i_flip='flip'); s=open(P+'src/engine/ui.js').read()
for k,f in MP.items(): shutil.copy(f'hud/{f}.png',P+f'assets/ui/{k}.png'); s=re.sub(rf"({k}: .*?)w: \d+, h: \d+",r"\1w: 240, h: 248",s)
shutil.copy('hud/blank.png',P+'assets/ui/i_blank.png'); s=s.replace("  i_book:","  i_blank: { src: require('../../assets/ui/i_blank.png'), w: 240, h: 248 },\n  i_book:",1); open(P+'src/engine/ui.js','w').write(s)
ed('src/components/ScreenHud.js',("w: 98, h: 88","w: 88, h: 88"),("w: 96, h: 96","w: 88, h: 88"),("inventory: { x: 66,   y: 702","inventory: { x: 62,   y: 708"),("y: 152,","y: 158,"))
s=open(P+'src/components/SupplyTile.js').read(); a=s.index("  return (\n    <View"); s=s[:a]+'''  return (
    <View pointerEvents="none" style={{ position: 'absolute', left: t.cx - t.size / 2, top: t.cy - t.size / 2, width: t.size, height: t.size * 1.033, zIndex: 29, alignItems: 'center' }}>
      <Image source={UI.i_blank.src} resizeMode="stretch" style={{ position: 'absolute', left: 0, top: 0, width: t.size, height: t.size * 1.033 }} />
      <View style={{ height: t.size, justifyContent: 'center' }}><Image source={source} resizeMode="contain" style={{ width: pic, height: pic * aspect }} /></View>
    </View>
  );
}
'''; s=s.replace("import { View } from './Frame';","import { View } from './Frame';\nimport { UI } from '../engine/ui';").replace("x0: 60, y: 715, size: 76, pitch: 90","x0: 62, y: 708, size: 88, pitch: 98").replace("t.size * 0.68","t.size * 0.56").replace("one cream tile each","the same round button as every other one"); open(P+'src/components/SupplyTile.js','w').write(s)
ed('src/components/CoinHUD.js',("import { View } from './Frame';",""),("import { Image, StyleSheet } from","import { Image, StyleSheet, View } from"),("backgroundColor: '#f3e0b6', borderWidth: 3, borderColor: '#8a5a2a', borderRadius: 14,\n    paddingHorizontal: 8, paddingVertical: 4,","backgroundColor: '#fff1d6', borderWidth: 1.5, borderBottomWidth: 3, borderColor: '#4a2a18', borderRadius: 99,\n    paddingLeft: 6, paddingRight: 13, paddingVertical: 3,"))
# rhythm: painted hooks hold the high pots, the rod's own wires hold the low ones
s=open(P+'src/engine/snapPoints.js').read()
for i,(x,y,w) in enumerate(((344,150,75),(445,104,0),(578,104,0),(695,158,83),(812,104,0),(906,150,75),(1000,104,0),(1105,158,83))): s=re.sub(rf"\{{ id: 'r2_h{i+1}',[^}}]*\}}",f"{{ id: 'r2_h{i+1}', x: {x}, y: {y}"+(f", wire: {w}" if w else "")+" }",s)
s=s.replace("2: { x: 1144, y: 384 }","2: { x: 1150, y: 379 }"); open(P+'src/engine/snapPoints.js','w').write(s)
# the town steps back: evening haze over everything past the railing
im=np.array(Image.open(P+'art_originals/rooms/balcony.png').convert('RGB')).astype(np.float32); im[...,2]=(im[...,2]/255)**.93*255; H,W=im.shape[:2]; m=np.zeros((H,W),np.float32)
cv2.fillPoly(m,[np.array([(412,108),(480,60),(1322,60),(1452,190),(1452,503),(412,503)])],1.); 
m[82:101]=0
for x in(541,703,986,1215): m[80:140,x-9:x+10]=0
m=cv2.GaussianBlur(m,(0,0),1.2); Y=np.linspace(0,1,H)[:,None]; hz=np.array([255,206,158],np.float32); sky=np.clip((230-np.arange(H))/140,0,1)[:,None]; al=(m*(.34*(1-sky*.75)))[...,None]; g=cv2.GaussianBlur(im,(0,0),1.6); base=im*(1-m[...,None]*.6)+g*m[...,None]*.6; o=base*(1-al)+hz*al
o=(np.clip(o/255,0,1)**.95); o=cv2.resize(o,None,fx=1.5,fy=1.5,interpolation=cv2.INTER_LANCZOS4).clip(0,1); Image.fromarray((o*255).round().astype(np.uint8)).save(P+'assets/rooms/balcony.webp',quality=88,method=5)
