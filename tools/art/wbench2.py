from PIL import Image
P='/Users/ishani/Desktop/Projects/potted/'
for n in('kraft','floral'):
    a=Image.open(f'bt/wrap_{n}_back.png').convert('RGBA'); a.alpha_composite(Image.open(f'bt/wrap_{n}_front.png').convert('RGBA')); a.resize((360,378),Image.LANCZOS).save(P+f'assets/bench/wrap_{n}_all.webp',quality=90)
def ed(f,*rs):
    s=open(P+f).read()
    for a,b in rs: assert a in s,(f,a[:80]); s=s.replace(a,b,1)
    open(P+f,'w').write(s)
import re
s=open(P+'src/engine/assets.js').read()
for k,n in(('bouquetempty','kraft'),('bouquetmixed','floral'),('bouquetfancy','floral')): s,c=re.subn(rf"({k}:\s*)require\([^)]*\)",rf"\1require('../../assets/bench/wrap_{n}_all.webp')",s); assert c==1,k
open(P+'src/engine/assets.js','w').write(s)
open(P+'src/components/BouquetArt.js','w').write('''import React from 'react';
import { View, Image } from 'react-native';
import { TRADE_IMAGES } from '../engine/assets';
import { WRAPS } from '../engine/benchArt';
import { TRADE_FLOWERS } from '../constants/gameData';

// A wrapped bouquet, built in layers: the paper and greenery behind, the very flowers you picked, then the paper folded over in front.
// flowers: up to three flower keys (null = an empty place). paper: 'plain' | 'layered' | 'fancy'. size = the height; it is 600:630.
// Listed in draw order: the middle flower stands in front of the other two.
const FAN = [
  { i: 0, x: 0.325, y: 0.36, rot: '-14deg' },
  { i: 2, x: 0.675, y: 0.36, rot: '14deg' },
  { i: 1, x: 0.5, y: 0.27, rot: '0deg' },
];

export default function BouquetArt({ flowers = [], size = 120, paper = 'plain', fancy }) {
  const wrap = WRAPS[fancy ? 'fancy' : paper] || WRAPS.plain;
  const h = size, w = size * 600 / 630, d = w * 0.36;
  const layer = { position: 'absolute', left: 0, top: 0, width: w, height: h };
  return (
    <View style={{ width: w, height: h }} pointerEvents="none">
      <Image source={wrap.back} style={layer} resizeMode="stretch" />
      {FAN.map((q) => {
        const f = TRADE_FLOWERS[flowers[q.i]];
        return f ? <Image key={q.i} source={TRADE_IMAGES[f.img]} resizeMode="contain" style={{ position: 'absolute', left: w * q.x - d / 2, top: h * q.y - d / 2, width: d, height: d, transform: [{ rotate: q.rot }] }} /> : null;
      })}
      <Image source={wrap.front} style={layer} resizeMode="stretch" />
    </View>
  );
}
''')
# recipes for orders: only the flower mixes are needed now, the picture is built from the flowers
s=open(P+'src/engine/bouquetPics.js').read(); s=re.sub(r", img: require\([^)]*\)","",s); a=s.index("// flowers with no picture of their own"); b=s.index("// Which flowers have"); s=s[:a]+s[b:]
s=re.sub(r"^//.*?\n\n","// The flower mixes customers ask for, on kraft ('k') and on floral ('f') paper. The bouquet itself is drawn by components/BouquetArt.\n\n",s,1,re.S); open(P+'src/engine/bouquetPics.js','w').write(s)
ed('src/screens/CounterScreen.js',("import { bouquetPic } from '../engine/bouquetPics';\n",""),("layered: MAKE_IMAGES.wrapLayered","layered: MAKE_IMAGES.paperFancy"),
 ("BOX_IMAGES.top} style={{ position: 'absolute', width: '100%', height: '100%' }}","BOX_IMAGES.top} style={boxState === 'closed' ? { position: 'absolute', left: '14%', top: '30%', width: '72%', height: '68%' } : { position: 'absolute', width: '100%', height: '100%' }}"),
 ("left: `${22 + i * 22}%`, top: '32%', width: '30%', height: '40%'","left: `${17 + i * 18}%`, top: '36%', width: '30%', height: '40%'"))
ed('src/screens/BouquetScreen.js',
 ("import { bouquetPic } from '../engine/bouquetPics';","import BouquetArt from '../components/BouquetArt';\nimport { BUCKETS, RACK, TRAY as TRAY_ART } from '../engine/benchArt';"),
 ("// Bouquet workspace: a top-down table (workspace_zoom.png, 1536×1024)","// Bouquet workspace: a top-down table (benchArt.js: the empty table and its loose things)"),
 ("""  { x: 1062, y: 128, key: 'ribbonRed' }, { x: 1148, y: 128, key: 'ribbonPink' }, { x: 1226, y: 128, key: 'ribbonCream' },
  { x: 1070, y: 222, key: 'ribbonPinkFloral' }, { x: 1148, y: 222, key: 'ribbonCreamFloral' }, { x: 1230, y: 222, key: 'ribbonGreen' },""","""  { x: 1077, y: 151, key: 'ribbonRed' }, { x: 1163, y: 151, key: 'ribbonPink' }, { x: 1249, y: 151, key: 'ribbonCream' },
  { x: 1077, y: 239, key: 'ribbonPinkFloral' }, { x: 1163, y: 239, key: 'ribbonCreamFloral' }, { x: 1249, y: 239, key: 'ribbonGreen' },"""),
 ("{ cx: 1181, cy: 477, w: 330, h: 215 }","{ cx: 1181, cy: 478, w: 300, h: 194 }"),
 ("""  { x: 111, y: 155 }, { x: 267, y: 155 }, { x: 421, y: 151 },
  { x: 99, y: 318 }, { x: 263, y: 322 }, { x: 412, y: 322 },
  { x: 107, y: 481 }, { x: 263, y: 481 }, { x: 420, y: 481 },""","""  { x: 98, y: 128 }, { x: 252, y: 128 }, { x: 406, y: 128 },
  { x: 98, y: 296 }, { x: 252, y: 296 }, { x: 406, y: 296 },
  { x: 98, y: 464 }, { x: 252, y: 464 }, { x: 406, y: 464 },"""),
 ("style={styles.bg} resizeMode=\"stretch\" />\n","""style={styles.bg} resizeMode="stretch" />
      {sw > 0 && [RACK, TRAY_ART].map((a, i) => <Image key={i} source={a.src} resizeMode="stretch" style={{ position: 'absolute', left: fx(a.x), top: fy(a.y), width: fx(a.w), height: fy(a.h) }} />)}
"""),
 ("BOX_IMAGES.top} style={{ position: 'absolute', width: '100%', height: '100%' }}","BOX_IMAGES.top} style={boxLid === 'closed' ? { position: 'absolute', left: '14%', top: '30%', width: '72%', height: '68%' } : { position: 'absolute', width: '100%', height: '100%' }}"),
 ("left: `${14 + i * 17}%`, top: '18%', width: '32%', height: '42%'","left: `${17 + i * 17}%`, top: '35%', width: '31%', height: '42%'"),
 ("w={fx(200)} mat","w={fx(178)} mat"),("const h = w * 235 / 383;","const h = w * 246.5 / 364.5;"),
 ("picks={picks} art={bouquetPic(picks, paper)} reveal={true}","picks={picks} paper={paper} reveal={true}"),
 ("function Wrapped({ art, reveal,","function Wrapped({ paper, reveal,"),
 ("rw = w * 0.2, rh = w * 0.075","rw = w * 0.165, rh = w * 0.07"),
 ("<Animated.Image source={art} style={[{ position: 'absolute', left, top, width: w, height: h, transform: [{ scale: pop.interpolate({ inputRange: [0, 1], outputRange: [0.8, 1] }) }] }, SOFT]} resizeMode=\"contain\" />","<Animated.View style={[{ position: 'absolute', left, top, width: w, height: h, transform: [{ scale: pop.interpolate({ inputRange: [0, 1], outputRange: [0.8, 1] }) }] }, SOFT]}><BouquetArt flowers={picks} paper={paper} size={h} /></Animated.View>"),
 ("layered: MAKE_IMAGES.wrapLayered }[o.paper]","layered: MAKE_IMAGES.paperFancy }[o.paper]"),
 ("top: fy(706), zIndex: 30","top: fy(704), zIndex: 30"),("top: fy(660), zIndex: 30","top: fy(638), zIndex: 30"),
 ("plate={{ x: fx(PLATES[i].x), y: fy(PLATES[i].y) }} fxs={fx(1)}","bucket={BUCKETS[(i + Math.floor(i / 3)) % 3]} fxs={fx(1)}"),
 ("onAdd, fs, plate, fxs })","onAdd, fs, bucket, fxs })"),
 ("zIndex: lifted ? 50 : 5, opacity: disabled && dim ? 0.55 : 1 }]}>","zIndex: lifted ? 50 : 5 }]}>\n      <Image source={bucket.back} resizeMode=\"stretch\" style={pail} />"),
 ("top: size * 0.47 + q.y * size -","top: size * 0.40 + q.y * size * 0.8 -"),
 ("zIndex: PILE.length - i, ...SOFT,","zIndex: top && lifted ? 20 : PILE.length - i, ...SOFT,"),
 ("      <View pointerEvents=\"none\" style={[styles.plate, { left: plate.x - x - PLATE_W / 2 * fxs, top: plate.y - y - PLATE_H / 2 * fxs,","      <Image source={bucket.front} resizeMode=\"stretch\" style={[pail, { zIndex: 8 }]} />\n      <View pointerEvents=\"none\" style={[styles.plate, { zIndex: 9, left: size / 2 - PLATE_W / 2 * fxs, top: size / 2 + 34 * fxs,"),
 ("  const src = TRADE_IMAGES[TRADE_FLOWERS[flowerKey].img];\n  return (\n    <View {...pan","  const src = TRADE_IMAGES[TRADE_FLOWERS[flowerKey].img];\n  // the bucket is two pictures: its inside, and its front, which hides the flowers' feet (188x134, rim centre at 94, 46)\n  const u = 0.8 * fxs, pail = { position: 'absolute', left: size / 2 - 94 * u, top: size / 2 - 46 * u, width: 188 * u, height: 134 * u };\n  return (\n    <View {...pan"),
 ("  plate: { position: 'absolute', flexDirection: 'row', alignItems: 'center', justifyContent: 'center' },","  plate: { position: 'absolute', flexDirection: 'row', alignItems: 'center', justifyContent: 'center', backgroundColor: '#fff4da', borderWidth: 1.5, borderColor: '#5c3a22', borderRadius: 5 },"),
 ("const PLATE_W = 60, PLATE_H = 29;","const PLATE_W = 58, PLATE_H = 27;"),
 ("stackLabel: { fontFamily: 'Nunito', fontSize: 13, color: '#fff3d6', textAlign: 'center', textShadowColor: '#2a1608', textShadowRadius: 4 }","stackLabel: { fontFamily: HEAD, fontSize: 14, color: '#fff3d6', textAlign: 'center', textShadowColor: '#4a2410', textShadowRadius: 4 }"),
)
s=open(P+'src/screens/BouquetScreen.js').read(); a=s.index("// centre of each bin's painted name tag"); b=s.index("const PLATE_W"); s=s[:a]+s[b:]
a=s.index("const BOW_SPOTS = ["); b=s.index("];",a)+2; s=s[:a]+"""const BOW_SPOTS = [
  { c: 'red', x: 0.2, y: 0.29, r: -6 }, { c: 'pink', x: 0.5, y: 0.26, r: 4 }, { c: 'cream', x: 0.8, y: 0.29, r: 7 },
  { c: 'pinkfloral', x: 0.2, y: 0.73, r: 5 }, { c: 'creamfloral', x: 0.5, y: 0.76, r: -4 }, { c: 'green', x: 0.8, y: 0.73, r: -6 },
];"""+s[b:]; open(P+'src/screens/BouquetScreen.js','w').write(s)
