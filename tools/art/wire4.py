import re,os; from PIL import Image
P='/Users/ishani/Desktop/Projects/potted/'; os.makedirs(P+'assets/flowers',exist_ok=True)
KEYS=['daisy','snapdragon','poppy','marigold','peony','hydrenga','rose','stringofpearls','Philodendron','jasmine','petunia','Bougainvillea','goldenrose','moonbell','dreamhydrangea','blushmonstera','midnightlily','frostrose','bleedingheart','ivoryhibiscus']
for k in KEYS:
    for t,w in(('sp',405),('sk',300),('hd',240)): im=Image.open(f'bk/{t}_{k}.png'); im.resize((w,round(im.height*w/im.width)),3).save(P+f'assets/flowers/{t}_{k}.webp',quality=90,method=5)
Image.open('bk/book.png').save(P+'assets/book/book.webp',quality=88,method=5)
for f in['corner','tape','wash']+[f'tab{i}' for i in range(8)]: Image.open(f'bk/{f}.png').save(P+f'assets/book/{f}.webp',quality=92,method=5)
o='// Cut flowers for the book, the pencil sketch of each (not found yet), and the bloom on its own (used all over the game).\n'
for n,t in(('SPRIG','sp'),('SPRIG_SKETCH','sk'),('BLOOM','hd')): o+=f'export const {n} = {{\n'+''.join(f"  {k}: require('../../assets/flowers/{t}_{k}.webp'),\n" for k in KEYS)+'};\n'
o+="export const BOOK_ART = {\n  book: require('../../assets/book/book.webp'),\n  corner: require('../../assets/book/corner.webp'),\n  tape: require('../../assets/book/tape.webp'),\n  wash: require('../../assets/book/wash.webp'),\n  tabs: ["+', '.join(f"require('../../assets/book/tab{i}.webp')" for i in range(8))+"],\n};\n"
open(P+'src/engine/flowers.js','w').write(o)
f=P+'src/engine/assets.js'; s=open(f).read(); a=s.index('export const TRADE_IMAGES = {'); b=s.index('Object.assign(TRADE_IMAGES',a); e=s.index('});',b)+3; print(s[b:e][:300])
sp={'bougenvillatrade':'Bougainvillea','philodendrontrade':'Philodendron'}
names=[('hydrengatrade','hydrenga')]+[(k+'trade',k) for k in KEYS if k not in('hydrenga','Philodendron','Bougainvillea')]+list(sp.items())
s=s[:a]+'export const TRADE_IMAGES = {\n'+''.join(f'  {n}: BLOOM.{k},\n' for n,k in names)+'};'+s[e:]
if "from './flowers'" not in s: s="import { BLOOM } from './flowers';\n"+s
s=re.sub(r"export const BOOK_IMG = .*\n",'',s); s=re.sub(r"export const BOOK_DIVIDER = .*\n",'',s); open(f,'w').write(s)
c=P+'src/components/'
open(c+'BookFrame.js','w').write('''import React from 'react';
import { View, Image, Text, TouchableOpacity, Animated, Platform, StyleSheet } from 'react-native';
import { BOOK_ART, BLOOM } from '../engine/flowers';
import { UI_IMAGES, PET_IMAGES, PAINTING_IMAGES } from '../engine/assets';
import { useLayout } from '../context/LayoutContext';
import { useBook, CHAPTERS } from './BookNav';
import Portrait from './Portrait';

// A swipe across the page would otherwise start selecting text on web (and cancel the turn).
const NO_SELECT = Platform.OS === 'web' ? { userSelect: 'none' } : null;

// The open journal on the potting bench (drawn by tools/art/book.py at 1376 x 768; it fills the whole stage).
// Everything below is placed in that picture's own coordinates.
const W = 1376, H = 768;
const LEFT = { x0: 146, y0: 74, x1: 636, y1: 676 };
const RIGHT = { x0: 734, y0: 74, x1: 1212, y1: 694 };
const TAB = { x: 1231, y: 62, w: 100, h: 74, pitch: 79 };
const CORNER = 78;

const TABS = [{ key: 'contents', title: 'Contents', page: 0 }, ...CHAPTERS];
const ICON = {
  contents: UI_IMAGES.i_book, flowers: BLOOM.daisy, rare: BLOOM.moonbell, bouquets: UI_IMAGES.bouquetmixed,
  care: UI_IMAGES.wateringcan1, pets: PET_IMAGES.george, paintings: PAINTING_IMAGES.beachpainting,
};

// Turn a page about the spine like a real leaf: it swings (rotateY, with perspective) from flat to edge-on,
// the spread changes at that moment, and the new page swings open again. `edge` is the side the spine is on.
function turnStyle(w, angle, edge) {
  const half = w / 2, sign = edge === 'left' ? 1 : -1;
  return { transform: [{ perspective: 1100 }, { translateX: -sign * half }, { rotateY: angle }, { translateX: sign * half }] };
}

export default function BookFrame({ left, right }) {
  const { width: sw, height: sh } = useLayout();
  const book = useBook();
  const kx = sw / W, ky = sh / H, k = Math.min(kx, ky);
  const rect = (r) => ({ position: 'absolute', left: r.x0 * kx, top: r.y0 * ky, width: (r.x1 - r.x0) * kx, height: (r.y1 - r.y0) * ky });
  const swing = (to) => (book ? book.turn.interpolate({ inputRange: [0, 1], outputRange: ['0deg', to] }) : '0deg');
  const shade = book ? book.turn.interpolate({ inputRange: [0, 1], outputRange: [0, 0.3] }) : 0;
  const first = !book || book.page === 0, last = !book || book.page === book.total - 1;

  return (
    <View style={[StyleSheet.absoluteFill, NO_SELECT]} pointerEvents="box-none" {...(book ? book.panHandlers : {})}>
      <Image source={BOOK_ART.book} style={{ position: 'absolute', left: 0, top: 0, width: sw, height: sh }} resizeMode="stretch" />

      {/* one index tab per chapter, sticking out of the pages; the open one is pulled further out */}
      {book && TABS.map((t, i) => {
        const on = book.info.key === t.key;
        return (
          <TouchableOpacity key={t.key} accessibilityLabel={t.title} activeOpacity={0.85} onPress={() => book.goTo(t.page)}
            style={{ position: 'absolute', left: (TAB.x + (on ? 12 : 0)) * kx, top: (TAB.y + i * TAB.pitch) * ky, width: TAB.w * kx, height: TAB.h * ky, alignItems: 'center', justifyContent: 'center' }}>
            <Image source={BOOK_ART.tabs[i]} style={StyleSheet.absoluteFill} resizeMode="stretch" />
            {t.key === 'customers'
              ? <Portrait customerKey="clara" size={46 * k} bare />
              : <Image source={ICON[t.key]} style={{ width: 52 * k, height: 50 * k }} resizeMode="contain" />}
          </TouchableOpacity>
        );
      })}

      <Animated.View style={[rect(LEFT), turnStyle((LEFT.x1 - LEFT.x0) * kx, book && book.dir < 0 ? swing('88deg') : '0deg', 'right')]}>
        {left}
        {book && book.dir < 0 && <Animated.View pointerEvents="none" style={[styles.shade, { opacity: shade }]} />}
      </Animated.View>
      <Animated.View style={[rect(RIGHT), turnStyle((RIGHT.x1 - RIGHT.x0) * kx, book && book.dir > 0 ? swing('-88deg') : '0deg', 'left')]}>
        {right}
        {book && book.dir > 0 && <Animated.View pointerEvents="none" style={[styles.shade, { opacity: shade }]} />}
      </Animated.View>

      {/* pull a page corner to turn it */}
      {!first && (
        <TouchableOpacity accessibilityLabel="Previous page" onPress={() => book.flip(-1)} activeOpacity={0.8} hitSlop={PULL}
          style={{ position: 'absolute', left: 114 * kx, top: (715 - CORNER) * ky, width: CORNER * kx, height: CORNER * ky }}>
          <Image source={BOOK_ART.corner} style={[styles.fill, { transform: [{ scaleX: -1 }] }]} resizeMode="stretch" />
        </TouchableOpacity>
      )}
      {!last && (
        <TouchableOpacity accessibilityLabel="Next page" onPress={() => book.flip(1)} activeOpacity={0.8} hitSlop={PULL}
          style={{ position: 'absolute', left: (1240 - CORNER) * kx, top: (715 - CORNER) * ky, width: CORNER * kx, height: CORNER * ky }}>
          <Image source={BOOK_ART.corner} style={styles.fill} resizeMode="stretch" />
        </TouchableOpacity>
      )}
    </View>
  );
}

const PULL = { top: 10, bottom: 10, left: 10, right: 10 };
const styles = StyleSheet.create({
  fill: { width: '100%', height: '100%' },
  shade: { ...StyleSheet.absoluteFillObject, backgroundColor: '#5a3410' },
});
''')
open(c+'TileFrame.js','w').write('''import React from 'react';
import { Image, StyleSheet } from 'react-native';
import { BOOK_ART } from '../engine/flowers';

// What stands behind a picture on a book page: nothing, except a soft watercolour wash under the chosen one.
export default function TileFrame({ state = 'empty' }) {
  if (state !== 'selected') return null;
  return <Image source={BOOK_ART.wash} style={[StyleSheet.absoluteFill, { width: '100%', height: '100%' }]} resizeMode="contain" />;
}
''')
def ed(f,*rs):
    s=open(P+f).read()
    for a,b in rs: assert a in s,(f,a[:70]); s=s.replace(a,b)
    open(P+f,'w').write(s)
ed('src/components/BookParts.js',("      <View style={{ width: width * 0.8, height: 2, backgroundColor: '#cdae78', borderRadius: 1, marginTop: 1 }} />\n",""),("color: '#4a2a10' },\n  leaf","color: '#7a3e1a' },\n  leaf"),
 ("glow: { position: 'absolute', borderWidth: 3, borderColor: '#ecd48a', backgroundColor: '#fbeab0' }","glow: { position: 'absolute', backgroundColor: '#f6e2a8' }"),("glowLocked: { backgroundColor: '#e6d6b0', borderColor: '#d2bd90' }","glowLocked: { backgroundColor: '#efe0ba' }"))
f=P+'src/screens/FlowerBookScreen.js'; s=open(f).read()
def R(a,b):
    global s; assert a in s,a[:70]; s=s.replace(a,b)
R(", PAINTING_IMAGES, BOOK_DIVIDER } from '../engine/assets';",", PAINTING_IMAGES } from '../engine/assets';\nimport { SPRIG, SPRIG_SKETCH, BLOOM, BOOK_ART } from '../engine/flowers';")
R("  return TRADE_IMAGES[TRADE_FLOWERS[key]?.img];","  return BLOOM[key];")
a=s.index("          <Text style={styles.coverSmall}>The</Text>"); b=s.index("        </View>\n      )}\n      right={(\n        <View style={styles.pageInner}>\n          <View style={{ marginTop: 2",a)
s=s[:a]+'''          <Text style={styles.coverTitle}>Garden Journal</Text>
          <Text style={styles.coverSub}>all about your nursery</Text>
          <View style={styles.posy}>
            {POSY.map((q) => <Image key={q.k} source={SPRIG[q.k]} resizeMode="contain" style={[styles.posyStem, { transform: [{ translateX: q.x }, { translateY: q.y }, { rotate: q.r }] }]} />)}
            <Image source={BOOK_ART.tape} style={styles.posyTape} resizeMode="contain" />
          </View>
'''+s[b:]
R("// Left page: the book's title","// The flowers taped to the title page, back to front.\nconst POSY = [\n  { k: 'petunia', x: -46, y: 4, r: '-24deg' }, { k: 'jasmine', x: 46, y: 2, r: '24deg' },\n  { k: 'rose', x: -20, y: -4, r: '-9deg' }, { k: 'daisy', x: 22, y: -2, r: '10deg' },\n];\n\n// Left page: the book's title")
R('<View style={{ marginTop: 2, marginBottom: 8 }}><RibbonTitle width={236} size={24}>Contents</RibbonTitle></View>','<Text style={[styles.headTitle, { marginBottom: 6 }]}>Contents</Text>')
R("              <Text style={styles.contentsPage}>{c.page + 1}</Text>\n","")
R('''                  <Image source={flowerArt(f.key)} style={[{ width: tw * 0.72, height: tw * 0.72 }, !isFound && styles.silhouette]} resizeMode="contain" />''','''                  <Image source={isFound ? SPRIG[f.key] : SPRIG_SKETCH[f.key]} style={{ width: tw * 0.86, height: tw * 1.12 }} resizeMode="contain" />''')
R("<FitGrid items={list} cols={4} render","<FitGrid items={list} cols={4} gap={4} aspect={1.22} render")
a=s.index("            <View style={styles.nameRow}>\n              <View style={{ flex: 1 }}>\n                <Text style={styles.name}>{unlocked ?"); b=s.index("          </ScrollView>\n        )}\n      />\n      )}\n    </View>",a)
s=s[:a]+'''            <View style={styles.specimen}>
              <View style={styles.stemBox}>
                <Image source={unlocked ? SPRIG[selected] : SPRIG_SKETCH[selected]} style={styles.stem} resizeMode="contain" />
                <Image source={BOOK_ART.tape} style={styles.stemTape} resizeMode="contain" />
              </View>
              <View style={{ flex: 1 }}>
                <View style={styles.nameRow}>
                  <Text style={[styles.name, { flex: 1 }]}>{unlocked ? flowerName(selected) : 'Not found yet'}</Text>
                  {unlocked && <Heart id={'book:' + selected} size={24} />}
                </View>
                <Text style={styles.tagline}>{isRare ? 'Rare, ' : ''}{type === 'hanging' ? 'for a hanging pot' : 'for a shelf pot'}</Text>
                {unlocked ? (
                  <Text style={styles.blurb}>{entry.blurb}</Text>
                ) : (
                  <>
                    <Text style={styles.blurb}>Grow one to full bloom to fill in this page.</Text>
                    <Text style={styles.tip}>
                      {isRare
                        ? 'Pets sometimes bring its seed home from an adventure.'
                        : !SEED_LOCKS || level >= seedUnlockLevel(selected)
                        ? 'The seeds are waiting for you at the nursery.'
                        : `Its seeds unlock at level ${seedUnlockLevel(selected)}.`}
                    </Text>
                  </>
                )}
              </View>
            </View>
            {unlocked && (
              <>
                <Text style={styles.tip}>{entry.tip}</Text>
                <View style={styles.stageRow}>
                  {stagesOf(selected).map((st) => <PlantPic key={st.label} plantKey={selected} stage={st.stage} w={54} h={64} />)}
                </View>
                <View style={styles.stats}>
                  <Row k="Water every" v={formatDuration(hours)} />
                  <Row k="Blooms in" v={formatDuration(hours * (type === 'hanging' || isRare ? 1 : 2))} />
                  <Row k="Grown" v={`${record.grown} time${record.grown === 1 ? '' : 's'}`} />
                  <Row k="First bloom" v={new Date(record.firstAt).toLocaleDateString()} />
                </View>
              </>
            )}
'''+s[b:]
R("  coverSmall: { fontFamily: HEAD, fontSize: 17, color: SOFT, marginBottom: 0 },\n","  posy: { width: 200, height: 206, alignItems: 'center', justifyContent: 'flex-end', marginTop: 6 },\n  posyStem: { position: 'absolute', bottom: 0, width: 138, height: 184 },\n  posyTape: { width: 92, height: 37, marginBottom: 22 },\n  specimen: { flexDirection: 'row', gap: 10 },\n  stemBox: { width: 108, height: 146, alignItems: 'center' },\n  stem: { width: 108, height: 144 },\n  stemTape: { position: 'absolute', bottom: 16, width: 50, height: 20, transform: [{ rotate: '-7deg' }] },\n")
R("coverTitle: { fontFamily: HEAD, fontSize: 33.5, color: '#7a3e1a', lineHeight: 38 }","coverTitle: { fontFamily: HEAD, fontSize: 31, color: '#7a3e1a', lineHeight: 36 }")
R("head: { alignItems: 'center', marginBottom: 8 }","head: { marginBottom: 4 }"); R("gap: 8, marginTop: 3, alignSelf: 'stretch', paddingHorizontal: 6 }","gap: 8, marginTop: 2, alignSelf: 'stretch' }")
R("borderRadius: 4, backgroundColor: '#e3cf9c', borderWidth: 1, borderColor: '#cdae78', overflow","borderRadius: 4, backgroundColor: '#ead9ae', overflow")
R("contentsRow: { flexDirection: 'row', alignItems: 'center', paddingVertical: 2 }","contentsRow: { flexDirection: 'row', alignItems: 'center', paddingVertical: 2.5 }")
R("contentsCount: { fontFamily: BODY, fontSize: 11.5, color: SOFT, marginRight: 8, marginBottom: 1 }","contentsCount: { fontFamily: BODY, fontSize: 13, color: SOFT }")
R("blurb: { fontFamily: 'Nunito', color: INK, fontSize: 13, lineHeight: 18, marginTop: 2 }","blurb: { fontFamily: BODY, color: INK, fontSize: 14, lineHeight: 18, marginTop: 4 }")
R("tip: { fontFamily: 'Nunito', color: '#4a6a22', fontSize: 12, lineHeight: 17, marginTop: 4 }","tip: { fontFamily: BODY, color: '#4a6a22', fontSize: 13, lineHeight: 17, marginTop: 4 }")
R("tagline: { fontFamily: 'Nunito', color: SOFT, fontSize: 12 }","tagline: { fontFamily: BODY, color: SOFT, fontSize: 13 }"); R("headCount: { fontFamily: 'Nunito', fontSize: 11,","headCount: { fontFamily: BODY, fontSize: 13,")
R("stats: { marginTop: 6 }","stats: { marginTop: 4, flexDirection: 'row', flexWrap: 'wrap', columnGap: 16 }"); R("statRow: { flexDirection: 'row', justifyContent: 'space-between', borderTopWidth: 1, borderTopColor: '#e2d2b4', paddingVertical: 3 }","statRow: { flexDirection: 'row', justifyContent: 'space-between', width: '46%', paddingVertical: 1.5 }")
R("statKey: { fontFamily: 'Nunito', color: SOFT, fontSize: 12 }","statKey: { fontFamily: BODY, color: SOFT, fontSize: 12 }"); R("statVal: { fontFamily: HEAD, color: INK, fontSize: 11 }","statVal: { fontFamily: HEAD, color: INK, fontSize: 12 }")
R("heroGlow: { position: 'absolute', width: 84, height: 84, borderRadius: 42, backgroundColor: '#fbeab0', borderWidth: 3, borderColor: '#ecd48a' }","heroGlow: { position: 'absolute', width: 84, height: 84, borderRadius: 42, backgroundColor: '#f6e2a8' }"); R("heroGlowLocked: { backgroundColor: '#e6d6b0', borderColor: '#d2bd90' }","heroGlowLocked: { backgroundColor: '#efe0ba' }")
R("backgroundColor: '#2a1608'","backgroundColor: '#8a5530'")
open(f,'w').write(s)
