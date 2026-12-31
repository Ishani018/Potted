import React, { useState, useEffect, useLayoutEffect, useRef } from 'react';
import PaintedButton from '../components/PaintedButton';
import { Text, Image, ScrollView, Animated, Easing, StyleSheet, Platform } from 'react-native';
import { View, TouchableOpacity } from '../components/Frame';
import { useBack } from '../engine/back';
import { stagePan } from '../engine/stage';
import { useGame } from '../context/GameContext';
import { playSfx } from '../engine/audio';
import { SFX, NURSERY_BG, SEED_ICONS, SEED_IMAGES, UI_IMAGES, PPOT_META, HPOT_META, CAN_IMAGES, SET_UI, SOFT_SHADOW, DAISY_BOX } from '../engine/assets';
import { POTTED_FLOWERS, HANGING_PLANTS, seedType, FLOWER_GROWTH, formatDuration, HPOT_INFO, PPOT_PRICE, PPOT_NAME, CAN_INFO } from '../constants/gameData';
import InventoryOverlay from '../components/InventoryOverlay';
import CoinHUD from '../components/CoinHUD';
import ScreenHud from '../components/ScreenHud';
import { useNotice } from '../components/PurchaseNotice';
import PottedArt, { pottedLayout } from '../components/PottedArt';
import { itemText } from '../constants/shopText';

// The nursery: an empty shop (the background) with everything for sale standing on its shelves as separate objects.
// Clay and wood, painted and glazed pots on the left, hanging pots on the rail, seed bags in the cubbies.
// Drag anything to the counter and it is packed into a box; drag the box off again to put it back, and tap the register to pay.
// A tap shows what a thing is.

// All buyable seeds keyed by flowerKey → { name, price }.
const SEED_INFO = {};
[...Object.values(POTTED_FLOWERS).filter((f) => !f.rare), ...Object.values(HANGING_PLANTS)].forEach((s) => {
  SEED_INFO[s.key] = { name: s.name, price: s.seedPrice ?? 10 };
});

// The shop picture is 1672x941; every position below is in its own pixels. A spot is where an item's feet rest.
const IMG_W = 1672;
const IMG_H = 941;
const SERIF = Platform.select({ web: 'PottedSerif', default: 'PottedSerif' });
const SEED_ORDER = ['daisy', 'snapdragon', 'poppy', 'marigold', 'peony', 'hydrenga', 'rose', 'stringofpearls', 'Philodendron', 'jasmine', 'petunia', 'Bougainvillea'];
// What stands where. Each row is a shelf: y is where feet rest, x0..x1 its inside width, h the tallest thing that fits.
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
const REGISTER = { x0: 1346, y0: 652, x1: 1578, y1: 878 };
const LCD = { x: 1462, y: 707 };
const MAX_BASKET = 12;   // 4 columns on the counter cloth × up to 3 boxes stacked high!
const CLOTH = { y: 890, top: 715 };
const COLS = [434, 638, 842, 1046];
const STACK_STEP = 44, MAX_STACK = 3;
const BOX = { w: 172, h: 172 * DAISY_BOX.closed.h / DAISY_BOX.closed.w, fixed: true };
// The counter is nearer to you than the shelves, so things grow as they come towards it. A box keeps its size.
const SHELF_SIZE = Object.fromEntries(STOCK.map(({ id, it }) => [id, { w: it.w, h: it.h }]));
const sized = (id) => { const d = describe(id); return { ...d, ...(SHELF_SIZE[id] || { w: d.w, h: d.h }) }; };
const nearness = (it) => (it.fixed ? 1 : Math.min(1.5, 190 / it.h));
const sizeAt = (it, feetY) => 1 + (nearness(it) - 1) * Math.max(0, Math.min(1, (feetY - 560) / 200));

function layoutStacks(list) {
  const byCol = [[], [], [], []];
  list.forEach((b) => { const c = Math.max(0, Math.min(3, b.col ?? 0)); byCol[c].push(b); });
  const out = [];
  byCol.forEach((stack, col) => {
    stack.sort((a, b) => (a.tier ?? 0) - (b.tier ?? 0));
    stack.forEach((b, tier) => {
      const dx = tier === 1 ? (col % 2 ? 5 : -5) : tier === 2 ? (col % 2 ? -4 : 4) : 0;
      out.push({ ...b, col, tier, x: COLS[col] + dx, y: CLOTH.y - tier * STACK_STEP });
    });
  });
  return out;
}

// First 4 boxes line up across the 4 cloth spots; after 4 boxes, new ones stack cutely on top of those 4 boxes!
function putDown(boxes, box) {
  const rest = boxes.filter((b) => b.key !== box.key);
  const counts = [0, 0, 0, 0];
  rest.forEach((b) => { counts[b.col ?? 0] += 1; });
  const emptyCols = [0, 1, 2, 3].filter((c) => counts[c] === 0);
  // Fill all 4 base spots first before stacking vertically; if moving an existing box, let it stack onto the column nearest your finger
  const isMove = boxes.some((b) => b.key === box.key);
  const pool = !isMove && emptyCols.length > 0 ? emptyCols : [0, 1, 2, 3].filter((c) => counts[c] < MAX_STACK);
  const candidates = pool.length ? pool : [0, 1, 2, 3];
  const col = candidates.reduce((best, c) => (Math.abs(COLS[c] - box.x) < Math.abs(COLS[best] - box.x) ? c : best), candidates[0]);
  const tier = counts[col];
  return layoutStacks([...rest, { ...box, col, tier }]);
}

// what an item id means: 's:daisy' seed, 'p:12' shelf pot, 'h:chain' hanging pot, 'c:red' can
function describe(id) {
  const [kind, key] = id.split(':');
  if (kind === 's') return { name: SEED_INFO[key].name, price: SEED_INFO[key].price, src: SEED_IMAGES[key], icon: SEED_ICONS[key], w: BAG.w, h: BAG.h };
  if (kind === 'p') { const m = PPOT_META[key]; return { name: PPOT_NAME[key], price: PPOT_PRICE[key], src: m.src, w: 80, h: 80 * m.h / m.w }; }
  if (kind === 'h') { const m = HPOT_META[key]; return { name: HPOT_INFO[key].name, price: HPOT_INFO[key].price, src: m.src, w: 60, h: 60 * m.h / m.w }; }
  return { name: 'The red watering can', price: CAN_INFO.red.price, src: CAN_IMAGES.red.up.src, w: 100, h: 78 };
}

// One thing you can pick up and drag (on a shelf or on the counter). at = feet position (a hanging pot: its hook);
// k = screen px per picture px; from = where it was let go, so it settles from there instead of jumping.
function DragItem({ it, at, k, onDrop, onTap, z, from, children }) {
  const [pos, setPos] = useState(null);   // the middle of the thing while you hold it, so it stays under your finger
  const [left, setLeft] = useState(from || null);
  const hop = useRef(new Animated.Value(0)).current;
  const settle = useRef(new Animated.Value(from ? 0 : 1)).current;
  const jump = () => { hop.setValue(0); Animated.timing(hop, { toValue: 1, duration: 420, easing: Easing.out(Easing.quad), useNativeDriver: true }).start(); };
  const glide = (p) => { setLeft(p); settle.setValue(0); Animated.timing(settle, { toValue: 1, duration: 190, easing: Easing.out(Easing.quad), useNativeDriver: true }).start(); };
  // moved by its neighbours: slide over instead of jumping
  const was = useRef(null), dropped = useRef(false);
  useLayoutEffect(() => {
    if (!was.current) { if (from) glide(from); } else if (!dropped.current) glide(was.current);
    dropped.current = false; was.current = at;
  }, [at[0], at[1]]);
  const start = React.useRef([0, 0]);
  const live = React.useRef({});
  live.current = { at, k, onDrop, onTap, it };
  const middle = (g) => [start.current[0] + g.dx / live.current.k, start.current[1] + g.dy / live.current.k];
  // feet of a thing held by its middle
  const feet = ([x, y]) => { const h = live.current.it.h; let f = y + h / 2; for (let i = 0; i < 4; i++) f = y + h * sizeAt(live.current.it, f) / 2; return [x, f]; };
  const pan = React.useRef(stagePan({
    onStartShouldSetPanResponder: () => true,
    onMoveShouldSetPanResponder: () => true,
    onPanResponderTerminationRequest: () => false,
    onPanResponderGrant: () => {
      const { at: [x, y], it: i } = live.current;
      dropped.current = false; jump(); settle.setValue(1); start.current = [x, i.hanging ? y + i.h / 2 : y - i.h * sizeAt(i, y) / 2];
    },
    onPanResponderMove: (_, g) => setPos(middle(g)),
    onPanResponderRelease: (_, g) => {
      const p = feet(middle(g));
      setPos(null);
      if (Math.abs(g.dx) + Math.abs(g.dy) > 6) { dropped.current = true; glide(p); live.current.onDrop(p); } else live.current.onTap();
    },
    onPanResponderTerminate: () => setPos(null),
  })).current;
  const [x, y] = pos ? feet(pos) : at;
  const s = it.hanging && !pos ? 1 : sizeAt(it, y);
  const w = it.w * s * k, h = it.h * s * k;
  const slide = !pos && left ? [
    { translateX: settle.interpolate({ inputRange: [0, 1], outputRange: [(left[0] - x) * k, 0] }) },
    { translateY: settle.interpolate({ inputRange: [0, 1], outputRange: [(left[1] - (it.hanging ? y + it.h : y)) * k, 0] }) },
  ] : [];
  // a hanging pot hangs by its top, the rest stand on their feet
  const top = it.hanging && !pos ? y * k : y * k - h;
  return (
    <Animated.View {...pan.panHandlers} style={{ position: 'absolute', left: x * k - w / 2, top, width: w, height: h, zIndex: pos ? 500 : z, transform: slide }}>
      {!pos && <Image source={SOFT_SHADOW} pointerEvents="none" resizeMode="stretch" style={{ position: 'absolute', left: w * (it.hanging ? 0.04 : -0.06), top: it.hanging ? h * 0.46 : h * 0.06, width: w * 1.2, height: it.hanging ? h * 0.56 : h * 1.02, opacity: it.hanging ? 0.6 : 1 }} />}
      <Animated.View pointerEvents="none" style={{
        width: w, height: h, transformOrigin: it.hanging ? 'top' : 'bottom',
        transform: it.hanging
          ? [{ rotate: hop.interpolate({ inputRange: [0, 0.25, 0.55, 0.8, 1], outputRange: ['0deg', '7deg', '-5deg', '2deg', '0deg'] }) }]
          : [{ translateY: hop.interpolate({ inputRange: [0, 0.35, 0.7, 0.85, 1], outputRange: [0, -h * 0.12, 0, -h * 0.03, 0] }) }, { rotate: hop.interpolate({ inputRange: [0, 0.35, 0.7, 1], outputRange: ['0deg', '-4deg', '3deg', '0deg'] }) }, { scale: pos ? 1.05 : 1 }],
      }}>
        {children || <Image source={it.src} style={{ width: w, height: h }} resizeMode="contain" />}
      </Animated.View>
    </Animated.View>
  );
}

// What happens to a thing you drop: it sinks into the tissue of an open daisy box, the flaps fold in, the lid shuts,
// and a picture on the lid says what is inside.
function PackedBox({ item, k, tier = 0, col = 0 }) {
  const [step, setStep] = useState('open');
  const sink = useRef(new Animated.Value(0)).current;
  const pop = useRef(new Animated.Value(0)).current;
  useEffect(() => {
    Animated.timing(sink, { toValue: 1, duration: 380, easing: Easing.inOut(Easing.quad), useNativeDriver: true }).start();
    const t1 = setTimeout(() => setStep('closing'), 420);
    const t2 = setTimeout(() => { setStep('closed'); playSfx(SFX.add, 0.9); Animated.timing(pop, { toValue: 1, duration: 260, easing: Easing.out(Easing.quad), useNativeDriver: true }).start(); }, 560);
    return () => { clearTimeout(t1); clearTimeout(t2); };
  }, []);
  const W = BOX.w * k, H = BOX.h * k, art = DAISY_BOX[step], u = W * (DAISY_BOX.closed.front / DAISY_BOX.closed.w) / art.front;
  const near = nearness(item), iw = item.w * near * k, ih = item.h * near * k, small = Math.min(0.72, 86 * k / ih, 104 * k / iw);
  const lw = 74 * k, lh = 58 * k;
  const tilt = tier === 1 ? (col % 2 ? '1.8deg' : '-1.8deg') : tier >= 2 ? (col % 2 ? '-1.4deg' : '1.4deg') : '0deg';
  return (
    <Animated.View style={{ width: W, height: H, transformOrigin: 'bottom', transform: [{ rotate: tilt }, { scaleY: pop.interpolate({ inputRange: [0, 0.35, 0.7, 1], outputRange: [1, 0.92, 1.04, 1] }) }] }}>
      <Image source={art.src} style={{ position: 'absolute', left: (W - art.w * u) / 2, bottom: 0, width: art.w * u, height: art.h * u }} resizeMode="stretch" />
      {step === 'open' && (
        <Animated.View style={{ position: 'absolute', left: (W - iw) / 2, bottom: 0, width: iw, height: ih, transformOrigin: 'bottom', transform: [
          { translateY: sink.interpolate({ inputRange: [0, 0.35, 1], outputRange: [0, -46 * k, -30 * k] }) },
          { scale: sink.interpolate({ inputRange: [0, 0.35, 1], outputRange: [1, 0.95, small] }) },
        ] }}>
          <Image source={item.src} style={{ width: iw, height: ih }} resizeMode="contain" />
        </Animated.View>
      )}
      {step === 'closed' && (
        <View style={{ position: 'absolute', left: (W - lw) / 2, top: 7 * k, width: lw, height: lh, borderRadius: 7 * k, backgroundColor: '#fff4dc', borderWidth: Math.max(1, 1.6 * k), borderColor: '#9a6236', alignItems: 'center', justifyContent: 'center', overflow: 'hidden' }}>
          {item.h > item.w * 1.4   // a hanging pot: show the pot, not its long ropes
            ? <Image source={item.src} style={{ position: 'absolute', bottom: (item.h > item.w * 2.7 ? -26 : 2) * k, left: (lw - 3 * k - 46 * k) / 2, width: 46 * k, height: 46 * k * item.h / item.w }} resizeMode="contain" />
            : <Image source={item.icon || item.src} style={{ width: lw * 0.88, height: lh * 0.88 }} resizeMode="contain" />}
        </View>
      )}
    </Animated.View>
  );
}

const PlateBtn = ({ tone, icon, label, onPress, w = 150, h = 40, style, fs = 14, disabled }) => <PaintedButton tone={tone || 'btnGreen'} icon={icon} label={label} disabled={disabled} onPress={() => { playSfx(SFX.tap, 0.8); onPress && onPress(); }} h={h} fontSize={fs} style={[{ width: w }, style]} />;

export default function NurseryScreen({ navigation }) {
  const { state, dispatch } = useGame();
  const { coins, ownedPPots = [4], ownedHPots = ['macrame'], ownedCans = ['blue'], favourites = [] } = state.player;

  const [box, setBox] = useState({ w: 0, h: 0 });
  const [notice, notify] = useNotice(2600, Math.round(box.h * 0.3));   // above the counter, so it never hides what is on it
  const [invOpen, setInvOpen] = useState(false);
  const [placed, setPlaced] = useState([]);   // what stands on the counter: { id, key, x, y (feet), from }
  const nextKey = useRef(0);
  const basket = placed.map((b) => b.id);
  const [detail, setDetail] = useState(null);   // the item whose card is open
  const [receipt, setReceipt] = useState(null);   // the order summary shown after paying
  const bounce = useRef(new Animated.Value(0)).current;
  useEffect(() => {
    const loop = Animated.loop(Animated.sequence([
      Animated.timing(bounce, { toValue: 1, duration: 450, useNativeDriver: false }),
      Animated.timing(bounce, { toValue: 0, duration: 450, useNativeDriver: false }),
    ]));
    loop.start();
    return () => loop.stop();
  }, [bounce]);
  const [cartOpen, setCartOpen] = useState(false);  // the cart (same card, with a Pay button)
  useBack(!!detail, () => setDetail(null));
  useBack(cartOpen || !!receipt, () => { setCartOpen(false); setReceipt(null); });
  const sw = box.w;
  // the picture covers the screen at one scale and rests on its bottom edge, so the counter and register always show;
  // everything painted in it is laid over it in the same frame
  const k = Math.max(sw / IMG_W, box.h / IMG_H);
  const scene = { position: 'absolute', left: (sw - IMG_W * k) / 2, top: box.h - IMG_H * k, width: IMG_W * k, height: IMG_H * k };

  const INVENTORY_CAP = 35;
  const free = INVENTORY_CAP - (state.inventory?.length ?? 0);
  const total = basket.reduce((n, id) => n + describe(id).price, 0);

  // the painted pots stay where they are; you just cannot buy one you already own (or already have waiting in a box in your Bag)
  const inBagBox = (id) => (state.inventory ?? []).some((i) => i.packed && i.boxId === id);
  const owns = (id) => {
    if (!id.startsWith('s:') && inBagBox(id)) return true;
    const [kind, key] = id.split(':');
    return kind === 'p' ? ownedPPots.includes(Number(key)) : kind === 'h' ? ownedHPots.includes(key) : kind === 'c' ? ownedCans.includes(key) : false;
  };

  const addToCart = (id, p) => {
    const d = describe(id);
    if (basket.includes(id) && !id.startsWith('s:')) return;
    if (owns(id)) { notify({ icon: d.src, title: d.name, subtitle: inBagBox(id) ? 'Already in a box in your Bag!' : 'You already have this one.' }); return; }
    if (basket.length + 1 > free) { notify({ icon: UI_IMAGES.inventorybtn, title: 'Bag is full', subtitle: 'Unpack or plant some items to make room.' }); return; }
    if (basket.length >= MAX_BASKET) { notify({ title: 'The counter is full', subtitle: 'Pay for these stacks first.' }); return; }
    const key = nextKey.current++;
    setPlaced((b) => putDown(b, { id, key, x: p[0], y: p[1], from: p }));
    playSfx(SFX.pop, 0.7);
  };

  const checkout = () => {
    if (basket.length === 0) { notify({ icon: UI_IMAGES.goldcoins, title: 'The counter is empty', subtitle: 'Drag a pot or a seed bag onto it.' }); return; }
    if (coins < total) { playSfx(SFX.nope, 0.8); notify({ icon: UI_IMAGES.goldcoins, title: 'Not enough coins', subtitle: `You need ${total - coins} more for these.` }); return; }
    basket.forEach((id) => {
      dispatch({ type: 'BUY_BOX', boxId: id, price: describe(id).price });
    });
    const lines = [];
    basket.forEach((id) => {
      const d = describe(id), at = lines.find((l) => l.id === id);
      if (at) { at.qty += 1; } else lines.push({ id, src: d.icon || d.src, name: d.name, price: d.price, qty: 1 });
    });
    playSfx(SFX.register, 0.9); setTimeout(() => playSfx(SFX.coin, 0.7), 350);
    setReceipt({ lines, total, left: coins - total });
    setCartOpen(false);
    setPlaced([]);
  };

  // a pot you own or have in your cart has left the shelf; seed bags are always restocked
  const onShelf = STOCK.filter(({ id }) => id.startsWith('s:') || !(owns(id) || basket.includes(id)));
  const showCan = !(ownedCans.includes('red') || basket.includes('c:red'));

  return (
    <View style={styles.root} onLayout={(e) => setBox({ w: e.nativeEvent.layout.width, h: e.nativeEvent.layout.height })}>
      {sw > 0 && (
        <View style={scene}>
          <Image source={NURSERY_BG} style={{ position: 'absolute', left: 0, top: 0, width: '100%', height: '100%' }} resizeMode="stretch" />
          {onShelf.map(({ id, at, it }) => (
            <DragItem key={id} it={it} at={at} k={k} z={6} onDrop={(p) => { if (p[1] > CLOTH.top) addToCart(id, p); }} onTap={() => setDetail(id)} />
          ))}

          {showCan && (
            <DragItem it={describe('c:red')} at={CAN_SPOT} k={k} z={6}
              onDrop={(p) => { if (p[1] > CLOTH.top) addToCart('c:red', p); }} onTap={() => setDetail('c:red')} />
          )}

          {/* the register: its screen shows the total; tap it to check out */}
          <TouchableOpacity activeOpacity={0.85} onPress={() => setCartOpen(true)}
            style={{ position: 'absolute', left: REGISTER.x0 * k, top: REGISTER.y0 * k, width: (REGISTER.x1 - REGISTER.x0) * k, height: (REGISTER.y1 - REGISTER.y0) * k, zIndex: 9 }} />
          <View pointerEvents="none" style={{ position: 'absolute', left: (LCD.x - 60) * k, top: LCD.y * k - 12 * k, width: 120 * k, alignItems: 'center', zIndex: 10 }}>
            <Text style={{ fontFamily: SERIF, fontSize: 19.5 * k, color: '#ffe7a8' }}>{total}</Text>
          </View>

          {/* what you want stands on the counter in up to 4 neat stacks; drag a box off the counter to put the thing back */}
          {placed.map(({ id, key, x, y, col = 0, tier = 0, from }) => (
            <DragItem key={key} it={BOX} at={[x, y]} from={from} k={k} z={20 + tier * 15 + col}
              onDrop={(p) => {
                if (p[1] < CLOTH.top) { playSfx(SFX.pop, 0.8); setPlaced((q) => layoutStacks(q.filter((b) => b.key !== key))); return; }
                setPlaced((q) => putDown(q, { ...q.find((b) => b.key === key), x: p[0], y: p[1] }));
              }} onTap={() => setDetail(id)}>
              <PackedBox item={sized(id)} k={k} tier={tier} col={col} />
            </DragItem>
          ))}
          {basket.length > 0 && (
            <Animated.View style={{ position: 'absolute', left: (LCD.x - 90) * k, width: 180 * k, top: (REGISTER.y0 - 62) * k, alignItems: 'center', zIndex: 60, transform: [{ translateY: bounce.interpolate({ inputRange: [0, 1], outputRange: [0, -5 * k] }) }] }}>
              <PlateBtn tone="btnGreen" label={`Pay ${total}`} w={Math.max(92, 170 * k)} h={Math.max(34, 56 * k)} onPress={() => setCartOpen(true)} />
            </Animated.View>
          )}
        </View>
      )}

      <ScreenHud
        sw={sw} sh={box.h}
        onMap={() => navigation.navigate('Map')}
        onInventory={() => setInvOpen(true)}
      />

      {detail && (() => {
        const d = describe(detail);
        const have = owns(detail), inCart = basket.includes(detail), fav = favourites.includes(detail);
        const { desc, lines } = itemText(detail);
        const AW = 170, AH = AW * 330 / 955, CW = 160, CH = CW * 345 / 927;
        return (
          <TouchableOpacity activeOpacity={1} style={styles.panelWrap} onPress={() => setDetail(null)}>
            <TouchableOpacity activeOpacity={1} style={[styles.panel, { width: '60%' }]}>
              <TouchableOpacity activeOpacity={0.8} onPress={() => dispatch({ type: 'TOGGLE_FAV', id: detail })} style={styles.favBtn}>
                <Image source={(fav ? SET_UI.heart : SET_UI.heartOff).src} resizeMode="contain" style={{ width: 34, height: 30 }} />
              </TouchableOpacity>
              <View style={{ flexDirection: 'row', gap: 14, alignItems: 'center' }}>
                <View style={styles.detailPic}>
                  <Image source={d.icon || d.src} resizeMode="contain" style={{ width: 120, height: 110 }} />
                </View>
                <View style={{ flex: 1 }}>
                  <Text style={[styles.panelTitle, { textAlign: 'left', marginBottom: 2 }]}>{d.name}</Text>
                  <View style={styles.priceRow}>
                    <Image source={UI_IMAGES.goldcoins} resizeMode="contain" style={{ width: 26, height: 26 }} />
                    <Text style={styles.priceTxt}>{d.price === 0 ? 'Free' : d.price}</Text>
                    {have && <Text style={styles.statusTag}>Owned</Text>}
                    {!have && inCart && <Text style={styles.statusTag}>On the counter</Text>}
                  </View>
                  <Text style={styles.descTxt}>{desc}</Text>
                  {lines.map(([k, v]) => (
                    <View key={k} style={styles.detailRow}><Text style={styles.detailKey}>{k}</Text><Text style={styles.detailVal}>{v}</Text></View>
                  ))}
                </View>
              </View>
              <Text style={[styles.panelHint, { fontSize: 13.5, marginTop: 10 }]}>{have ? 'You already have this one.' : inCart && !detail.startsWith('s:') ? 'It is on the counter.' : 'Drag it to the counter to buy it.'}</Text>
            </TouchableOpacity>
          </TouchableOpacity>
        );
      })()}

      {(cartOpen || receipt) && (() => {
        const paid = !!receipt;
        const lines = paid ? receipt.lines : basket.map((id) => { const d = describe(id); return { id, src: d.icon || d.src, name: d.name, price: d.price, qty: 1 }; });
        const sum = paid ? receipt.total : total;
        const close = () => { setCartOpen(false); setReceipt(null); };
        return (
          <TouchableOpacity activeOpacity={1} style={styles.panelWrap} onPress={close}>
            <TouchableOpacity activeOpacity={1} style={[styles.panel, { width: '46%' }]}>
              <Text style={styles.panelTitle}>{paid ? 'Thank you!' : 'Order summary'}</Text>
              <ScrollView style={{ maxHeight: 220 }} showsVerticalScrollIndicator={false}>
                {lines.length === 0 && <Text style={styles.panelHint}>Nothing on the counter yet. Drag a pot or a seed bag onto it.</Text>}
                {lines.map((l, n) => (
                  <View key={l.id + n} style={styles.recRow}>
                    <Image source={l.src} resizeMode="contain" style={{ width: 38, height: 38 }} />
                    <Text style={styles.recName} numberOfLines={1}>{l.name}{l.qty > 1 ? ` x${l.qty}` : ''}</Text>
                    <Text style={styles.recPrice}>{l.price * l.qty}</Text>
                    {!paid && (
                      <TouchableOpacity onPress={() => setPlaced((b) => { const i = b.map((q) => q.id).lastIndexOf(l.id); return b.filter((_, j) => j !== i); })} style={styles.recX}><Text style={styles.recXTxt}>x</Text></TouchableOpacity>
                    )}
                  </View>
                ))}
              </ScrollView>
              <View style={styles.recRule} />
              <View style={styles.recRow}><Text style={[styles.recName, { fontWeight: 'bold' }]}>Total</Text><Text style={[styles.recPrice, { fontWeight: 'bold' }]}>{sum}</Text></View>
              <View style={styles.recRow}><Text style={styles.recName}>{paid ? 'Coins left' : 'Your coins'}</Text><Text style={styles.recPrice}>{paid ? receipt.left : coins}</Text></View>
              {paid ? (
                <View style={{ alignItems: 'center', marginTop: 6, gap: 6 }}>
                  <Text style={styles.panelHint}>Your gift boxes are in your Bag — tap each box to unpack it!</Text>
                  <PlateBtn tone="btnGreen" label="Open Bag" onPress={() => { close(); setInvOpen(true); }} w={140} h={38} />
                </View>
              ) : (
                <View style={styles.cartBtns}>
                  <PlateBtn tone="cream" label="Keep shopping" onPress={close} w={160} h={42} />
                  <PlateBtn tone={lines.length ? 'btnGreen' : 'btnCream'} label={coins < sum ? `${sum - coins} more to go` : `Pay ${sum}`} disabled={!lines.length || coins < sum} onPress={checkout} w={140} h={42} color={lines.length ? '#4a2a10' : '#8a7a60'} />
                </View>
              )}
            </TouchableOpacity>
          </TouchableOpacity>
        );
      })()}

      <CoinHUD />

      {notice}
      {invOpen && <InventoryOverlay onClose={() => setInvOpen(false)} onPick={() => setInvOpen(false)} />}
    </View>
  );
}

const styles = StyleSheet.create({
  root: { flex: 1, backgroundColor: '#1a0f00', overflow: 'hidden', userSelect: 'none' },
  coinBox: {
    position: 'absolute', top: 14, left: 0, right: 0, alignSelf: 'center', zIndex: 50,
    flexDirection: 'row', alignItems: 'center', justifyContent: 'center', gap: 6,
    backgroundColor: '#f3e0b6', borderWidth: 3, borderColor: '#8a5a2a', borderRadius: 14,
    paddingHorizontal: 12, paddingVertical: 3, width: 96, marginLeft: 'auto', marginRight: 'auto',
  },
  coinIcon: { width: 22, height: 22 },
  coinText: { fontFamily: SERIF, fontSize: 17, color: '#4a2a10' },
  priceChip: { backgroundColor: 'rgba(243,224,182,0.95)', borderWidth: 1.5, borderColor: '#8a5a2a', borderRadius: 8, paddingHorizontal: 4, paddingVertical: 0 },
  priceText: { userSelect: 'none', fontFamily: SERIF, fontSize: 11.5, color: '#4a2a10' },
  pageChip: { position: 'absolute', alignItems: 'center', backgroundColor: 'rgba(243,224,182,0.95)', borderWidth: 2, borderColor: '#8a5a2a', borderRadius: 9, zIndex: 12 },
  layoutTxt: { fontFamily: SERIF, fontSize: 13, color: '#fff3d0' },
  potsBtn: { position: 'absolute', left: 14, bottom: 64, zIndex: 60, backgroundColor: '#8a5a2a', borderRadius: 12, paddingHorizontal: 12, paddingVertical: 4 },
  panelWrap: { ...StyleSheet.absoluteFillObject, zIndex: 300, backgroundColor: 'rgba(0,0,0,0.55)', alignItems: 'center', justifyContent: 'center' },
  panel: { width: '78%', maxHeight: '82%', backgroundColor: '#f3e0b6', borderWidth: 4, borderColor: '#8a5a2a', borderRadius: 18, padding: 12 },
  panelTitle: { fontFamily: SERIF, fontSize: 20.5, color: '#4a2a10', textAlign: 'center', marginBottom: 6 },
  panelGrid: { flexDirection: 'row', flexWrap: 'wrap', gap: 6, justifyContent: 'center' },
  tile: { width: 66, alignItems: 'center', backgroundColor: '#efe2ca', borderWidth: 2, borderColor: '#cbb08a', borderRadius: 10, paddingVertical: 4 },
  tileTxt: { fontFamily: SERIF, fontSize: 11.5, color: '#4a2a10' },
  cartCount: { fontFamily: SERIF, color: '#fff3d0', textShadowColor: '#4a2a10', textShadowRadius: 3, textShadowOffset: { width: 0, height: 1 } },
  cartBtn: { position: 'absolute', right: 14, bottom: 10, zIndex: 60, backgroundColor: '#8a5a2a', borderRadius: 12, paddingHorizontal: 14, paddingVertical: 5 },
  favBtn: { position: 'absolute', right: 12, top: 10, zIndex: 5 },
  detailPic: { width: 140, height: 130, borderRadius: 14, backgroundColor: '#efe2ca', borderWidth: 2, borderColor: '#cbb08a', alignItems: 'center', justifyContent: 'center' },
  priceRow: { flexDirection: 'row', alignItems: 'center', gap: 6, marginBottom: 4 },
  priceTxt: { fontFamily: SERIF, fontSize: 22, color: '#4a2a10' },
  statusTag: { fontFamily: 'Nunito', fontSize: 11, color: '#fff3d0', backgroundColor: '#8a5a2a', borderRadius: 8, paddingHorizontal: 8, paddingVertical: 1, overflow: 'hidden' },
  descTxt: { fontFamily: 'Nunito', fontSize: 13, color: '#6a4524', marginBottom: 4 },
  detailRow: { flexDirection: 'row', justifyContent: 'space-between', borderTopWidth: 1, borderTopColor: '#e2d2b4', paddingVertical: 2 },
  detailKey: { fontFamily: 'Nunito', fontSize: 12, color: '#7a5030' },
  detailVal: { fontFamily: SERIF, fontSize: 13, color: '#4a2a10' },
  cartBtns: { flexDirection: 'row', gap: 10, marginTop: 8, justifyContent: 'center' },
  cartAct: { borderRadius: 12, paddingHorizontal: 14, paddingVertical: 6 },
  recX: { width: 24, height: 24, borderRadius: 12, backgroundColor: '#cbb08a', alignItems: 'center', justifyContent: 'center' },
  recXTxt: { fontFamily: SERIF, fontSize: 15, color: '#fff', lineHeight: 18 },
  recRow: { flexDirection: 'row', alignItems: 'center', gap: 8, paddingVertical: 2 },
  recName: { flex: 1, fontFamily: 'Nunito', fontSize: 14, color: '#4a2a10' },
  recPrice: { fontFamily: 'Nunito', fontSize: 14, color: '#4a2a10', minWidth: 40, textAlign: 'right' },
  recRule: { height: 2, backgroundColor: '#cbb08a', marginVertical: 4 },
  panelHint: { fontFamily: 'Nunito', fontSize: 11, color: '#7a5030', textAlign: 'center', marginTop: 6 },
  hintChip: { backgroundColor: '#f3e0b6', borderWidth: 3, borderColor: '#8a5a2a', borderRadius: 12, paddingHorizontal: 10, paddingVertical: 2 },
  hintText: { fontFamily: 'Nunito', fontSize: 11, color: '#4a2a10' },
});
