import React, { useState, useEffect, useRef } from 'react';
import PaintedButton from '../components/PaintedButton';
import { Text, Image, ScrollView, Animated, Easing, StyleSheet, Platform } from 'react-native';
import { View, TouchableOpacity } from '../components/Frame';
import { useBack } from '../engine/back';
import { stagePan } from '../engine/stage';
import { useGame } from '../context/GameContext';
import { playSfx } from '../engine/audio';
import { SFX, NURSERY_BG, SEED_ICONS, SEED_IMAGES, UI_IMAGES, PPOT_META, HPOT_META, CAN_IMAGES, SET_UI, SOFT_SHADOW } from '../engine/assets';
import { POTTED_FLOWERS, HANGING_PLANTS, seedType, FLOWER_GROWTH, formatDuration, HPOT_INFO, PPOT_PRICE, PPOT_NAME, CAN_INFO } from '../constants/gameData';
import InventoryOverlay from '../components/InventoryOverlay';
import CoinHUD from '../components/CoinHUD';
import ScreenHud from '../components/ScreenHud';
import { useNotice } from '../components/PurchaseNotice';
import PottedArt, { pottedLayout } from '../components/PottedArt';
import { itemText } from '../constants/shopText';

// The nursery: an empty shop (the background) with everything for sale standing on its shelves as separate objects.
// Clay and wood, painted and glazed pots on the left, hanging pots on the rail, seed bags in the cubbies.
// Drag anything to the counter to buy it, drag it off again to put it back, and tap the register to pay.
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
const MAX_BASKET = 10;
// The cloth on the counter, where the things you want stand in a row. Anything dropped below its top edge counts.
const CLOTH = { x0: 300, x1: 1196, y: 862, top: 700 };
const spotOn = (i) => [CLOTH.x0 + 48 + i * ((CLOTH.x1 - CLOTH.x0 - 96) / (MAX_BASKET - 1)), CLOTH.y];

// what an item id means: 's:daisy' seed, 'p:12' shelf pot, 'h:chain' hanging pot, 'c:red' can
function describe(id) {
  const [kind, key] = id.split(':');
  if (kind === 's') return { name: SEED_INFO[key].name, price: SEED_INFO[key].price, src: SEED_IMAGES[key], icon: SEED_ICONS[key], w: BAG.w, h: BAG.h };
  if (kind === 'p') { const m = PPOT_META[key]; return { name: PPOT_NAME[key], price: PPOT_PRICE[key], src: m.src, w: 80, h: 80 * m.h / m.w }; }
  if (kind === 'h') { const m = HPOT_META[key]; return { name: HPOT_INFO[key].name, price: HPOT_INFO[key].price, src: m.src, w: 60, h: 60 * m.h / m.w }; }
  return { name: 'The red watering can', price: CAN_INFO.red.price, src: CAN_IMAGES.red.up.src, w: 100, h: 78 };
}

// One thing you can pick up and drag (on a shelf or on the counter). at = feet position; k = screen px per picture px.
function DragItem({ it, at, k, onDrop, onTap, z }) {
  const [pos, setPos] = useState(null);
  const hop = useRef(new Animated.Value(0)).current;
  const jump = () => { hop.setValue(0); Animated.timing(hop, { toValue: 1, duration: 420, easing: Easing.out(Easing.quad), useNativeDriver: true }).start(); };
  const start = React.useRef([0, 0]);
  const live = React.useRef({ at, k, onDrop, onTap });
  live.current = { at, k, onDrop, onTap };
  const pan = React.useRef(stagePan({
    onStartShouldSetPanResponder: () => true,
    onMoveShouldSetPanResponder: () => true,
    onPanResponderTerminationRequest: () => false,
    onPanResponderGrant: () => { jump(); start.current = [live.current.at[0], live.current.at[1]]; },
    onPanResponderMove: (_, g) => setPos([start.current[0] + g.dx / live.current.k, start.current[1] + g.dy / live.current.k]),
    onPanResponderRelease: (_, g) => {
      const moved = Math.abs(g.dx) + Math.abs(g.dy) > 6;
      const p = [start.current[0] + g.dx / live.current.k, start.current[1] + g.dy / live.current.k];
      setPos(null);
      if (moved) live.current.onDrop(p); else live.current.onTap();
    },
    onPanResponderTerminate: () => setPos(null),
  })).current;
  const [x, y] = pos ?? at;
  const w = it.w * k, h = it.h * k;
  // a hanging pot hangs by its top, the rest stand on their feet
  const top = it.hanging && !pos ? y * k : y * k - h;
  return (
    <View {...pan.panHandlers} style={{ position: 'absolute', left: x * k - w / 2, top, width: w, height: h, zIndex: pos ? 500 : z }}>
      {!pos && <Image source={SOFT_SHADOW} pointerEvents="none" resizeMode="stretch" style={{ position: 'absolute', left: w * (it.hanging ? 0.04 : -0.06), top: it.hanging ? h * 0.46 : h * 0.06, width: w * 1.2, height: it.hanging ? h * 0.56 : h * 1.02, opacity: it.hanging ? 0.6 : 1 }} />}
      <Animated.View pointerEvents="none" style={{
        width: w, height: h, transformOrigin: it.hanging ? 'top' : 'bottom',
        transform: it.hanging
          ? [{ rotate: hop.interpolate({ inputRange: [0, 0.25, 0.55, 0.8, 1], outputRange: ['0deg', '7deg', '-5deg', '2deg', '0deg'] }) }]
          : [{ translateY: hop.interpolate({ inputRange: [0, 0.35, 0.7, 0.85, 1], outputRange: [0, -h * 0.12, 0, -h * 0.03, 0] }) }, { rotate: hop.interpolate({ inputRange: [0, 0.35, 0.7, 1], outputRange: ['0deg', '-4deg', '3deg', '0deg'] }) }, { scale: pos ? 1.12 : 1 }],
      }}>
        <Image source={it.src} style={{ width: w, height: h }} resizeMode="contain" />
      </Animated.View>
    </View>
  );
}

const PlateBtn = ({ tone, icon, label, onPress, w = 150, h = 40, style, fs = 14, disabled }) => <PaintedButton tone={tone || 'btnGreen'} icon={icon} label={label} disabled={disabled} onPress={() => { playSfx(SFX.tap, 0.8); onPress && onPress(); }} h={h} fontSize={fs} style={[{ width: w }, style]} />;

export default function NurseryScreen({ navigation }) {
  const { state, dispatch } = useGame();
  const { coins, ownedPPots = [4], ownedHPots = ['macrame'], ownedCans = ['blue'], favourites = [] } = state.player;

  const [notice, notify] = useNotice();
  const [invOpen, setInvOpen] = useState(false);
  const [box, setBox] = useState({ w: 0, h: 0 });
  const [basket, setBasket] = useState([]);                 // item ids in the cart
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

  // the painted pots stay where they are; you just cannot buy one you already own
  const owns = (id) => { const [kind, key] = id.split(':'); return kind === 'p' ? ownedPPots.includes(Number(key)) : kind === 'h' ? ownedHPots.includes(key) : kind === 'c' ? ownedCans.includes(key) : false; };

  const addToCart = (id) => {
    const d = describe(id);
    if (basket.includes(id) && !id.startsWith('s:')) return;
    if (owns(id)) { notify({ icon: d.src, title: d.name, subtitle: 'You already have this one.' }); return; }
    const seeds = basket.filter((b) => b.startsWith('s:')).length + (id.startsWith('s:') ? 1 : 0);
    if (seeds > free) { notify({ icon: UI_IMAGES.inventorybtn, title: 'Bag is full', subtitle: 'Plant some seeds to make room.' }); return; }
    if (basket.length >= MAX_BASKET) { notify({ title: 'The counter is full', subtitle: 'Pay for these first.' }); return; }
    setBasket((b) => [...b, id]);
    playSfx(SFX.add, 0.9);
  };

  const checkout = () => {
    if (basket.length === 0) { notify({ icon: UI_IMAGES.goldcoins, title: 'The counter is empty', subtitle: 'Drag a pot or a seed bag onto it.' }); return; }
    if (coins < total) { playSfx(SFX.nope, 0.8); notify({ icon: UI_IMAGES.goldcoins, title: 'Not enough coins', subtitle: `You need ${total - coins} more for these.` }); return; }
    basket.forEach((id) => {
      const [kind, key] = id.split(':');
      if (kind === 's') dispatch({ type: 'BUY_SEED', flowerKey: key, price: SEED_INFO[key].price });
      else if (kind === 'p') dispatch({ type: 'BUY_PPOT', pot: Number(key), price: PPOT_PRICE[key] });
      else if (kind === 'h') dispatch({ type: 'BUY_HPOT', pot: key, price: HPOT_INFO[key].price });
      else dispatch({ type: 'BUY_CAN', can: key, price: CAN_INFO[key].price });
    });
    const lines = [];
    basket.forEach((id) => {
      const d = describe(id), at = lines.find((l) => l.id === id);
      if (at) { at.qty += 1; } else lines.push({ id, src: d.icon || d.src, name: d.name, price: d.price, qty: 1 });
    });
    playSfx(SFX.register, 0.9); setTimeout(() => playSfx(SFX.coin, 0.7), 350);
    setReceipt({ lines, total, left: coins - total });
    setCartOpen(false);
    setBasket([]);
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
            <DragItem key={id} it={it} at={at} k={k} z={6} onDrop={(p) => { if (p[1] > CLOTH.top) addToCart(id); }} onTap={() => setDetail(id)} />
          ))}

          {showCan && (
            <DragItem it={describe('c:red')} at={CAN_SPOT} k={k} z={6}
              onDrop={(p) => { if (p[1] > CLOTH.top) addToCart('c:red'); }} onTap={() => setDetail('c:red')} />
          )}

          {/* the register: its screen shows the total; tap it to check out */}
          <TouchableOpacity activeOpacity={0.85} onPress={() => setCartOpen(true)}
            style={{ position: 'absolute', left: REGISTER.x0 * k, top: REGISTER.y0 * k, width: (REGISTER.x1 - REGISTER.x0) * k, height: (REGISTER.y1 - REGISTER.y0) * k, zIndex: 9 }} />
          <View pointerEvents="none" style={{ position: 'absolute', left: (LCD.x - 60) * k, top: LCD.y * k - 12 * k, width: 120 * k, alignItems: 'center', zIndex: 10 }}>
            <Text style={{ fontFamily: SERIF, fontSize: 19.5 * k, color: '#ffe7a8' }}>{total}</Text>
          </View>

          {/* what you want stands on the counter cloth; drag a thing off the counter to put it back */}
          {basket.map((id, i) => {
            const d = describe(id), fit = Math.min(88 / d.w, 112 / d.h);
            return (
              <DragItem key={id + i} it={{ ...d, w: d.w * fit, h: d.h * fit }} at={spotOn(i)} k={k} z={20}
                onDrop={(p) => { if (p[1] < CLOTH.top) { playSfx(SFX.pop, 0.8); setBasket((q) => q.filter((_, j) => j !== i)); } }} onTap={() => setDetail(id)} />
            );
          })}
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
                      <TouchableOpacity onPress={() => setBasket((b) => { const i = b.indexOf(l.id); return b.filter((_, j) => j !== i); })} style={styles.recX}><Text style={styles.recXTxt}>x</Text></TouchableOpacity>
                    )}
                  </View>
                ))}
              </ScrollView>
              <View style={styles.recRule} />
              <View style={styles.recRow}><Text style={[styles.recName, { fontWeight: 'bold' }]}>Total</Text><Text style={[styles.recPrice, { fontWeight: 'bold' }]}>{sum}</Text></View>
              <View style={styles.recRow}><Text style={styles.recName}>{paid ? 'Coins left' : 'Your coins'}</Text><Text style={styles.recPrice}>{paid ? receipt.left : coins}</Text></View>
              {paid ? (
                <Text style={styles.panelHint}>Tap anywhere to close.</Text>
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
