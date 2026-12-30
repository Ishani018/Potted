import cv2,numpy as np,re
P='/Users/ishani/Desktop/Projects/potted/'
from PIL import Image
im=Image.open('nursery_bg2x.png').convert('RGB'); im.resize((2508,1412),Image.LANCZOS).save(P+'assets/shop/nursery_bg.webp',quality=88,method=6)
# soft shadow that every object on a shelf stands on: a dark foot and a paler cast shape to the right
S=160; a=np.zeros((S,S),np.float32); cv2.ellipse(a,(84,74),(50,56),0,0,360,.42,-1); a=cv2.GaussianBlur(a,(0,0),9); f=np.zeros((S,S),np.float32); cv2.ellipse(f,(80,146),(60,6),0,0,360,.75,-1); a=np.maximum(a,cv2.GaussianBlur(f,(0,0),3.5)); o=np.zeros((S,S,4),np.uint8); o[...,:3]=(52,22,20); o[...,3]=(a*255).clip(0,255); Image.fromarray(o).save(P+'assets/shop/soft_shadow.webp',quality=90)
p=P+'src/engine/assets.js'; s=open(p).read()
s=s.replace("export const NURSERY_BG = require('../../assets/shop/nursery_v12.png');","export const NURSERY_BG = require('../../assets/shop/nursery_bg.webp');   // the empty nursery; everything for sale stands on it as its own object\nexport const SOFT_SHADOW = require('../../assets/shop/soft_shadow.webp');"); open(p,'w').write(s)
p=P+'src/screens/NurseryScreen.js'; s=open(p).read()
s=s.replace("PPOT_META, PPOT_IDS, PPLANT_IMAGES, HPOT_META, HPOT_ORDER, CAN_IMAGES, SET_UI","PPOT_META, HPOT_META, CAN_IMAGES, SET_UI, SOFT_SHADOW")
s=re.sub(r"// The nursery: seeds on the big.*?pay for it all\.","// The nursery: an empty shop (the background) with everything for sale standing on its shelves as separate objects.\n// Clay and wood, painted and glazed pots on the left, hanging pots on the rail, seed bags in the cubbies.\n// Tap or drag anything to look at it, then tap the register to pay for it all.",s,flags=re.S)
a=s.index("// The shop picture has everything painted in."); b=s.index("const REGISTER = ")
s=s[:a]+'''// What stands where. Each row is a shelf: y is where feet rest, x0..x1 its inside width, h the tallest thing that fits.
const SHELVES = [
  { y: 289, x0: 322, x1: 782, w: 70, h: 84, ids: ['p:13', 'p:16', 'p:15', 'p:20', 'p:1', 'p:26'] },   // clay, wicker and wood
  { y: 403, x0: 322, x1: 782, w: 70, h: 84, ids: ['p:5', 'p:8', 'p:10', 'p:22', 'p:17', 'p:30'] },    // painted
  { y: 517, x0: 322, x1: 782, w: 70, h: 84, ids: ['p:11', 'p:14', 'p:18', 'p:3', 'p:29', 'p:25'] },   // glazed
  { y: 190, x0: 858, x1: 1292, w: 68, h: 158, hanging: true, ids: ['h:macramethin', 'h:terracotta', 'h:basket', 'h:chain', 'h:bowl', 'h:barrel'] },
  { y: 463, x0: 858, x1: 1292, w: 88, h: 76, ids: SEED_ORDER.slice(0, 4).map((x) => 's:' + x) },
  { y: 558, x0: 858, x1: 1292, w: 88, h: 76, ids: SEED_ORDER.slice(4, 8).map((x) => 's:' + x) },
  { y: 648, x0: 858, x1: 1292, w: 88, h: 74, ids: SEED_ORDER.slice(8).map((x) => 's:' + x) },
];
const BAG = { w: 106, h: 97 };
const STOCK = SHELVES.flatMap((sh) => sh.ids.map((id, i) => {
  const d = describe(id), fit = Math.min(sh.w / d.w, sh.h / d.h);
  return { id, at: [sh.x0 + (sh.x1 - sh.x0) * (i + 0.5) / sh.ids.length, sh.y], it: { ...d, w: d.w * fit, h: d.h * fit, hanging: !!sh.hanging } };
}));
const CAN_SPOT = [662, 649];
'''+s[b:]
s=s.replace("src: CAN_IMAGES.red.up.src, w: 105, h: 94 }","src: CAN_IMAGES.red.up.src, w: 100, h: 78 }")
# the object itself: stands on its shadow, hops when touched, lifts when dragged
s=s.replace("function DragItem({ it, at, k, onDrop, onTap, z, mul = 1, ghost = false }) {\n  const [pos, setPos] = useState(null);","function DragItem({ it, at, k, onDrop, onTap, z }) {\n  const [pos, setPos] = useState(null);\n  const hop = useRef(new Animated.Value(0)).current;\n  const jump = () => { hop.setValue(0); Animated.timing(hop, { toValue: 1, duration: 420, easing: Easing.out(Easing.quad), useNativeDriver: true }).start(); };")
s=s.replace("onPanResponderGrant: () => { start.current","onPanResponderGrant: () => { jump(); start.current")
s=s.replace("const w = it.w * k * mul, h = it.h * k * mul;","const w = it.w * k, h = it.h * k;")
a=s.index("      {it.seedling"); b=s.index("    </View>",a)
s=s[:a]+'''      {!pos && <Image source={SOFT_SHADOW} pointerEvents="none" resizeMode="stretch" style={{ position: 'absolute', left: w * (it.hanging ? 0.04 : -0.06), top: it.hanging ? h * 0.46 : h * 0.06, width: w * 1.2, height: it.hanging ? h * 0.56 : h * 1.02, opacity: it.hanging ? 0.6 : 1 }} />}
      <Animated.View pointerEvents="none" style={{
        width: w, height: h, transformOrigin: it.hanging ? 'top' : 'bottom',
        transform: it.hanging
          ? [{ rotate: hop.interpolate({ inputRange: [0, 0.25, 0.55, 0.8, 1], outputRange: ['0deg', '7deg', '-5deg', '2deg', '0deg'] }) }]
          : [{ translateY: hop.interpolate({ inputRange: [0, 0.35, 0.7, 0.85, 1], outputRange: [0, -h * 0.12, 0, -h * 0.03, 0] }) }, { rotate: hop.interpolate({ inputRange: [0, 0.35, 0.7, 1], outputRange: ['0deg', '-4deg', '3deg', '0deg'] }) }, { scale: pos ? 1.12 : 1 }],
      }}>
        <Image source={it.src} style={{ width: w, height: h }} resizeMode="contain" />
      </Animated.View>
'''+s[b:]
s=s.replace("import { Text, Image, ScrollView, Animated, StyleSheet, Platform }","import { Text, Image, ScrollView, Animated, Easing, StyleSheet, Platform }")
s=re.sub(r"  const \[potPage.*?\n  const \[hookPage.*?\n","",s); s=re.sub(r"  const \[panel, setPanel\].*?\n","",s)
a=s.index("  const boxItem ="); b=s.index("  return (\n    <View style={styles.root}")
s=s[:a]+'''  // a pot you own or have in your cart has left the shelf; seed bags are always restocked
  const onShelf = STOCK.filter(({ id }) => id.startsWith('s:') || !(owns(id) || basket.includes(id)));
  const showCan = !(ownedCans.includes('red') || basket.includes('c:red'));

'''+s[b:]
a=s.index("          {onShelf.map("); b=s.index("          {showCan &&")
s=s[:a]+"          {onShelf.map(({ id, at, it }) => (\n            <DragItem key={id} it={it} at={at} k={k} z={6} onDrop={() => setDetail(id)} onTap={() => setDetail(id)} />\n          ))}\n\n"+s[b:]
a=s.index('      <PlateBtn label="Pots & Cans"'); b=s.index("      {detail && (() => {")
s=s[:a]+s[b:]
open(p,'w').write(s)
