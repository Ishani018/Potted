import ast,json,os; from PIL import Image
P='/Users/ishani/Desktop/Projects/potted/'; os.makedirs(P+'assets/pantry',exist_ok=True)
Image.open('rooms/pantry.png').convert('RGB').save(P+'assets/pantry/room.webp',quality=88,method=6)
t=open('pantry.txt').read(); S=ast.literal_eval(t[:t.index('} arch')+1]); M=json.load(open('../fu/qk/meta.json'))
ROWS=[['dogfood','catfood','puppyfood','kittenfood','grainfree','seniorcare'],['wetdog','biscuits','training','dental','treats','wetcat'],['catlitter','puppypads','wipes','deodoriser','shampoo']]
K=dict(wetdog=.42,wetcat=.42,biscuits=.38,treats=.38,training=.44,dental=.37,catlitter=.41,puppypads=.42,wipes=.42,deodoriser=.47,shampoo=.47,kittenfood=.40,puppyfood=.39,seniorcare=.37,grainfree=.35,catfood=.35,dogfood=.32)
o="// Made by tools/art/wpantry.py: the food on the pantry shelves. w, h = drawn size, mid = its middle without the shadow; x, y = where it stands (1376x768).\nexport const PANTRY = [\n"
for r,row in enumerate(ROWS):
    (x0,y),(x1,_),(_,yb)=S[2-r]; w=(x1-x0-50)/len(row)
    for i,n in enumerate(row):
        im=Image.open(f'../fu/qk/{n}_big.png').convert('RGBA'); im.save(P+f'assets/pantry/{n}.webp',quality=92,method=6); k=K[n]; m=M[n+'_big']
        o+=f"  {{ key: '{n}', x: {x0+25+w*(i+.5):.0f}, y: {y-4:.0f}, slot: {w:.0f}, lip: [{y:.0f}, {yb:.0f}], w: {im.width*k:.0f}, h: {im.height*k:.0f}, mid: {(m['ox']+m['mw']/2)*2*k:.0f} }},\n"
open(P+'src/engine/pantryArt.js','w').write(o+"];\n")
import re
s=open(P+'src/engine/assets.js').read(); s=re.sub(r"export const PETFOOD_BG = .*","export const PETFOOD_BG = require('../../assets/pantry/room.webp');",s); s=re.sub(r"require\('\.\./\.\./assets/petfood/(\w+)\.png'\)",r"require('../../assets/pantry/\1.webp')",s); open(P+'src/engine/assets.js','w').write(s)
s=open(P+'src/screens/PetFoodScreen.js').read()
a=s.index("// The pet food aisle:"); b=s.index("const KIND_LABEL"); s=s[:a]+"""// The pet food pantry: an empty dresser in the picture, and every sack, jar and tin standing on it as its own object
// (pantryArt.js). Tap one and a sheet opens: pick a pet and it eats right away; litter and pads look after every pet of
// that kind at once.
const BG_W = 1376, BG_H = 768;
const ARCH = { x0: 0, y0: 225, x1: 262, y1: 700 };

"""+s[b:]
a=s.index("// Card text in the same"); b=s.index("export default function PetFoodScreen"); s=s[:a]+"""const HEAD = 'PottedSerif';
const T = ({ size = 14, color = '#4a2a10', style, children }) => <Text style={[{ fontFamily: HEAD, fontSize: size, lineHeight: Math.round(size * 1.25), color }, style]}>{children}</Text>;

function FoodSheet({ item, onClose }) {
  const { state, dispatch } = useGame();
  const [size, setSize] = useState({ w: 0, h: 0 });
  const owned = state.player.ownedPets ?? [];
  const names = state.player.petNames ?? {};
  const pets = eligible(item, owned);
  const canAfford = state.player.coins >= item.price;
  const now = Date.now();
  const [done, setDone] = useState(null);
  const all = item.scope === 'species';

  const feed = (petKey) => {
    dispatch({ type: 'FEED_PET', itemKey: item.key, petKey, now: Date.now() });
    setDone(all ? `All your ${KIND_LABEL[item.for]} are happy!` : `${names[petKey] ?? PETS[petKey].name} is happy!`);
  };

  return (
    <Pressable style={styles.overlay} onPress={onClose}>
      <Pressable onPress={() => {}} style={styles.sheet} onLayout={(e) => setSize({ w: e.nativeEvent.layout.width, h: e.nativeEvent.layout.height })}>
        {size.w > 0 && <Paper w={size.w} h={size.h} />}
        <View style={styles.row}>
          <Image source={PETFOOD_IMAGES[item.key]} style={styles.big} resizeMode="contain" />
          <View style={{ flex: 1 }}>
            <T size={24}>{item.name}</T>
            <T size={14} color="#7a5030">{`For ${KIND_LABEL[item.for]}. Keeps ${all ? 'all of them' : 'one pet'} happy for ${item.hours} hours, and a happy pet helps ${FED_BOOST} times as much.`}</T>
            <View style={styles.price}>
              <Image source={UI_IMAGES.goldcoins} style={{ width: 20, height: 20 }} resizeMode="contain" />
              <T size={17} color={canAfford ? '#8a5a10' : '#b04a2a'}>{canAfford ? item.price : `${item.price}, not enough coins yet`}</T>
            </View>
          </View>
        </View>

        {done ? (
          <View style={styles.middle}><T size={18} color="#3f7a2e">{done}</T></View>
        ) : pets.length === 0 ? (
          <View style={styles.middle}><T size={16} color="#7a5030">{`You need a ${SINGULAR[item.for]} first. Adopt one at the pet shop!`}</T></View>
        ) : all ? null : (
          <View style={styles.pets}>
            {pets.map((k) => {
              const left = (state.player.petCare?.[k] ?? 0) - now;
              return (
                <TouchableOpacity key={k} style={[styles.pet, !canAfford && { opacity: 0.5 }]} disabled={!canAfford} onPress={() => feed(k)} activeOpacity={0.8}>
                  <Image source={PET_IMAGES[k]} style={styles.petImg} resizeMode="contain" />
                  <T size={13}>{names[k] ?? PETS[k].name}</T>
                  <T size={11} color={isFed(state.player, k, now) ? '#3f7a2e' : '#a0703a'}>{left > 0 ? formatDuration(left) : 'hungry'}</T>
                </TouchableOpacity>
              );
            })}
          </View>
        )}

        <View style={styles.foot}>
          <PaintedButton label={done ? 'Done' : 'Close'} tone="cream" h={36} fontSize={15} onPress={onClose} style={{ width: 110 }} />
          {all && !done && pets.length > 0 && <PaintedButton label={`Use for ${pets.length} ${pets.length === 1 ? SINGULAR[item.for] : KIND_LABEL[item.for]}`} tone="green" h={36} fontSize={15} disabled={!canAfford} onPress={() => feed(null)} style={{ width: 170 }} />}
        </View>
      </Pressable>
    </Pressable>
  );
}

// One product on its shelf. It hops when you touch it; its name is lettered on the shelf edge below it.
function Product({ p, item, sw, sh, onPress }) {
  const a = useRef(new Animated.Value(0)).current;
  const u = sw / BG_W, v = sh / BG_H, w = p.w * u, h = p.h * u;
  const hop = () => {
    a.setValue(0);
    Animated.timing(a, { toValue: 1, duration: 420, easing: Easing.out(Easing.quad), useNativeDriver: true }).start();
    onPress();
  };
  return (
    <>
      <Pressable onPress={hop} accessibilityLabel={item.name} style={{ position: 'absolute', left: (p.x - p.slot / 2) * u, top: p.y * v - h, width: p.slot * u, height: h + (p.lip[1] - p.y) * v }}>
        {/* a soft pool of shade on the board under it */}
        <Image source={GROUND_SHADOW} resizeMode="stretch" style={{ position: 'absolute', left: (p.slot / 2 - p.mid * 1.1) * u, top: h - 9 * v, width: p.mid * 2.2 * u, height: 15 * v }} />
        <Animated.Image source={PETFOOD_IMAGES[p.key]} resizeMode="stretch" style={{
          position: 'absolute', left: (p.slot / 2 - p.mid) * u, top: 0, width: w, height: h,
          transform: [
            { translateY: a.interpolate({ inputRange: [0, 0.35, 0.7, 1], outputRange: [0, -h * 0.1, 0, 0] }) },
            { rotate: a.interpolate({ inputRange: [0, 0.25, 0.5, 0.75, 1], outputRange: ['0deg', '-3deg', '2deg', '-1deg', '0deg'] }) },
          ],
        }} />
      </Pressable>
      <View pointerEvents="none" style={{ position: 'absolute', left: (p.x - p.slot / 2) * u, width: p.slot * u, top: p.lip[0] * v, height: (p.lip[1] - p.lip[0]) * v, alignItems: 'center', justifyContent: 'center' }}>
        <Text numberOfLines={1} style={{ fontFamily: HEAD, fontSize: Math.max(11, 20 * u), lineHeight: Math.max(13, 24 * u), color: '#fff1d2', textShadowColor: '#4a2410', textShadowRadius: 3, textShadowOffset: { width: 0, height: 1 } }}>{item.name}</Text>
      </View>
    </>
  );
}

"""+s[b:]
a=s.index("      {sw > 0 && SPOTS.map("); b=s.index("      <CoinHUD />"); s=s[:a]+"""      {sw > 0 && PANTRY.map((p) => {
        const item = PET_FOOD.find((f) => f.key === p.key);
        return <Product key={p.key} p={p} item={item} sw={sw} sh={sh} onPress={() => setPicked(item)} />;
      })}

      {/* the arch on the left leads back into the pet shop */}
      {sw > 0 && (
        <Pressable accessibilityLabel="Pet shop" onPress={() => navigation.navigate('PetShop')}
          style={{ position: 'absolute', left: (ARCH.x0 / BG_W) * sw, top: (ARCH.y0 / BG_H) * sh, width: ((ARCH.x1 - ARCH.x0) / BG_W) * sw, height: ((ARCH.y1 - ARCH.y0) / BG_H) * sh, alignItems: 'center' }}>
          <View pointerEvents="none" style={{ marginTop: '-14%' }}><MapTag label="Pet shop" u={sw / BG_W} /></View>
        </Pressable>
      )}

"""+s[b:]
s=s.replace("  const [hovered, setHovered] = useState(null);\n","").replace("<FoodCard item","<FoodSheet item")
a=s.index("  spot: {"); s=s[:a]+"""  overlay: { ...StyleSheet.absoluteFillObject, backgroundColor: 'rgba(40,20,8,0.5)', alignItems: 'center', justifyContent: 'center', zIndex: 200 },
  sheet: { width: 440, maxWidth: '94%', padding: 24, paddingBottom: 20 },
  row: { flexDirection: 'row', alignItems: 'center', gap: 16 },
  big: { width: 96, height: 104 },
  price: { flexDirection: 'row', alignItems: 'center', gap: 6, marginTop: 6 },
  middle: { alignItems: 'center', marginTop: 14 },
  pets: { flexDirection: 'row', flexWrap: 'wrap', justifyContent: 'center', gap: 10, marginTop: 12 },
  pet: { width: 74, alignItems: 'center' },
  petImg: { width: 60, height: 52 },
  foot: { flexDirection: 'row', justifyContent: 'center', gap: 12, marginTop: 14 },
});
"""
s=s.replace("import React, { useState } from 'react';\nimport { View, Text, Image, Pressable, TouchableOpacity, StyleSheet, Platform } from 'react-native';","import React, { useRef, useState } from 'react';\nimport { View, Text, Image, Pressable, TouchableOpacity, Animated, Easing, StyleSheet } from 'react-native';").replace("PETFOOD_BG, PETFOOD_IMAGES, PET_IMAGES }","PETFOOD_BG, PETFOOD_IMAGES, PET_IMAGES, UI_IMAGES, GROUND_SHADOW }").replace("import { PixelText, PixelPanel, PixelButton, COLORS } from '../components/Pixel';\nimport PetTag from '../components/PetTag';\nimport { BOOK_STAMP } from '../engine/assets';","import Paper from '../components/Paper';\nimport PaintedButton from '../components/PaintedButton';\nimport MapTag from '../components/MapTag';\nimport { PANTRY } from '../engine/pantryArt';").replace("PET_SPECIES, FED_BOOST, FED_MAX_HOURS,","PET_SPECIES, FED_BOOST,")
open(P+'src/screens/PetFoodScreen.js','w').write(s)
