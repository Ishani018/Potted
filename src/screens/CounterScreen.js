import React, { useEffect, useRef, useState } from 'react';
import { useIsFocused } from '@react-navigation/native';
import CustomerBouquet, { canHold } from '../components/CustomerBouquet';
import PaintedButton from '../components/PaintedButton';
import { Text, Image, Animated, Easing, Pressable, Platform, StyleSheet } from 'react-native';
import { View } from '../components/Frame';
import { stagePan } from '../engine/stage';
import { useGame } from '../context/GameContext';
import { SET_UI, SEED_ICONS, COUNTER_BG, CUSTOMER_IMAGES, CUSTOMER_POSES, TRADE_IMAGES, SEED_IMAGES, UI_IMAGES, BOOK_STAMP, MAKE_IMAGES, ORDER_ART, BOW_IMAGES, BOX_IMAGES, SFX } from '../engine/assets';
import { CUSTOMERS, TRADE_FLOWERS, CUSTOMERS_PER_DAY, BOUQUET_PAPERS, RIBBON_NAMES } from '../constants/gameData';
import { FlowerCluster } from './BouquetScreen';
import { openOrders, customerLine, flowerName, many } from '../engine/customers';
import CoinHUD from '../components/CoinHUD';
import ScreenHud from '../components/ScreenHud';
import InventoryOverlay from '../components/InventoryOverlay';
import { PixelButton } from '../components/Pixel';
import { SPRITE_ASPECT } from '../components/CustomerSprite';
import Portrait from '../components/Portrait';
import TileFrame from '../components/TileFrame';
import ShopDressing, { CounterThing } from '../components/ShopDressing';
import { COUNTER_THINGS } from '../engine/counterArt';
import { MapTagButton } from '../components/MapTag';
import { useBack } from '../engine/back';
import { playSfx } from '../engine/audio';

// The florist counter, seen from behind the till (counter_bg.webp). Customers
// come in through the green door, hop across the shop floor and stop at the counter,
// where they ask for their order. Serve them (flowers right here, bouquets at the
// bouquet table), and they hop for joy, say thanks and head back out.
//
// All positions are in picture pixels. The customer is drawn clipped at the counter's
// top edge so their lower half is hidden behind the counter.
const W = 1678, H = 937;
const DOOR = { x: 940, feetY: 478, h: 340 };         // where they step in
const SPOT = { x: 740, feetY: 870, h: 720 };         // at the counter (feet are behind it)
const COUNTER_TOP = 646;                              // y of the counter's top edge
const HOPS = 5, HOP_MS = 300;                         // the walk in
const HAPPY_MS = 1500;                                // joy hops + thanks before they leave

const HEAD = Platform.select({ web: 'PottedSerif', default: 'PottedSerif' });
const BODY = Platform.select({ web: 'Nunito', default: 'Nunito' });

const BOW_COLOR = { ribbonRed: 'red', ribbonPink: 'pink', ribbonCream: 'cream', ribbonPinkFloral: 'pinkfloral', ribbonGreen: 'green', ribbonCreamFloral: 'creamfloral' };
const PAPER_ART = { plain: MAKE_IMAGES.paper, layered: MAKE_IMAGES.paperFancy, fancy: MAKE_IMAGES.paperFancy };

// A place the card already has: a picture in the middle, its name along the bottom.
function OrderTile({ source, label, fx, bad, cluster }) {
  return (
    <View style={{ flex: 1, alignItems: 'center', justifyContent: 'center' }}>
      <View style={{ flex: 1, width: '70%', marginTop: '9%', alignItems: 'center', justifyContent: 'center' }}>
        {cluster ? <FlowerCluster keys={cluster} size={fx(76)} /> : source ? <Image source={source} style={{ width: '100%', height: '100%' }} resizeMode="contain" /> : null}
      </View>
      <Text style={[styles.tileTxt, { marginBottom: '9%' }, bad && { color: '#b04a2a' }]} numberOfLines={1}>{label}</Text>
    </View>
  );
}

// One line of the order: a picture in a little frame, what it is, and (for flowers) how many you have.
const BUBBLE = require('../../assets/shop/counter/bubble_blank.webp');
const tally = (l) => l.reduce((n, k) => ({ ...n, [k]: (n[k] ?? 0) + 1 }), {});
const tidy = (combo) => Object.entries(tally(combo)).map(([k, n]) => `${n} ${n > 1 ? many(flowerName(k)) : flowerName(k)}`).join(', ');      // "2 Daisies, 1 Rose"
const gotOf = (combo, bag) => Object.entries(tally(combo)).reduce((a, [k, n]) => a + Math.min(n, bag?.[k] ?? 0), 0);
function TkRow({ source, label, right, bad, cluster, fx }) {
  return (
    <View style={styles.tkRow}>
      <View style={styles.tkIcon}>
        {cluster ? <FlowerCluster keys={cluster} size={fx(48)} /> : source ? <Image source={source} style={{ width: '100%', height: '100%' }} resizeMode="contain" /> : null}
      </View>
      <Text style={[styles.tkLabel, label.length > 26 && { fontSize: 13, lineHeight: 15 }]} numberOfLines={2}>{label}</Text>
      {right ? <Text style={[styles.tkRight2, bad && { color: '#b04a2a' }]}>{right}</Text> : null}
    </View>
  );
}

const PlateBtn = ({ label, onPress, w, h, fs, disabled }) => <PaintedButton label={label} onPress={onPress} disabled={disabled} tone={disabled ? 'cream' : 'green'} h={h} fontSize={fs} style={{ width: w }} />;

// Place something on the card by its position in the card picture (900 x 593).
const slot = (x0, y0, x1, y1) => ({
  position: 'absolute', left: `${(x0 / 900) * 100}%`, top: `${(y0 / 593) * 100}%`,
  width: `${((x1 - x0) / 900) * 100}%`, height: `${((y1 - y0) / 593) * 100}%`,
});

const BOX_SPOT = { x: 870, y: 800, w: 330 };            // the empty place on the counter where the box / bouquet goes (picture px)

// A flower you can pick up from the tray and drop into the box. The drop point is worked out
// in picture pixels from where the tray slot sits, so no screen measuring is needed.
function TrayFlower({ flowerKey, count, x, y, size, fx, fy, onDrop }) {
  const drag = useRef(new Animated.ValueXY()).current;
  const [lifted, setLifted] = useState(false);
  const cfg = useRef({}); cfg.current = { x, y, onDrop, fx, fy };
  const pan = useRef(stagePan({
    onStartShouldSetPanResponder: () => true,
    onMoveShouldSetPanResponder: () => true,
    onPanResponderGrant: () => setLifted(true),
    onPanResponderMove: (_, g) => drag.setValue({ x: g.dx, y: g.dy }),
    onPanResponderRelease: (_, g) => {
      setLifted(false);
      const px = cfg.current.x + g.dx / (cfg.current.fx(1)) , py = cfg.current.y + g.dy / (cfg.current.fy(1));
      cfg.current.onDrop(flowerKey, px, py, Math.hypot(g.dx, g.dy));
      Animated.spring(drag, { toValue: { x: 0, y: 0 }, friction: 7, useNativeDriver: false }).start();
    },
    onPanResponderTerminate: () => { setLifted(false); Animated.spring(drag, { toValue: { x: 0, y: 0 }, useNativeDriver: false }).start(); },
  })).current;
  const d = fx(size);
  return (
    <Animated.View {...pan.panHandlers} style={{ position: 'absolute', left: fx(x) - d / 2, top: fy(y) - d / 2, width: d, height: d, zIndex: lifted ? 60 : 30, opacity: count > 0 ? 1 : 0.35, transform: drag.getTranslateTransform() }}>
      <Image source={TRADE_IMAGES[TRADE_FLOWERS[flowerKey].img]} style={{ width: d * (lifted ? 1.25 : 1), height: d * (lifted ? 1.25 : 1) }} resizeMode="contain" pointerEvents="none" />
      <View style={styles.trayCount} pointerEvents="none"><Text style={styles.trayCountTxt}>{count}</Text></View>
    </Animated.View>
  );
}

// The customer has something to ask: a little cloud with a flower in it, bobbing over their head.
function CallBubble({ w, flower, n, each }) {
  const a = useRef(new Animated.Value(0)).current;
  useEffect(() => {
    const step = (toValue) => Animated.timing(a, { toValue, duration: 850, easing: Easing.inOut(Easing.sin), useNativeDriver: true });
    const loop = Animated.loop(Animated.sequence([step(1), step(0)]));
    loop.start();
    return () => loop.stop();
  }, []);
  const b = COUNTER_THINGS.bubble;
  return (
    <Animated.View style={{ position: 'absolute', left: '34%', top: 0, width: w, height: w * b.h / b.w, transform: [{ translateY: a.interpolate({ inputRange: [0, 1], outputRange: [0, -w * 0.07] }) }] }}>
      <Image source={BUBBLE} resizeMode="contain" style={{ position: 'absolute', left: 0, top: 0, width: w, height: w * b.h / b.w }} />
      {each ? each.map((src, i) => <Image key={i} source={src} resizeMode="contain" style={{ position: 'absolute', left: w * [0.07, 0.31, 0.55][i], top: w * [0.19, 0.1, 0.19][i], width: w * 0.36, height: w * 0.36 }} />)
        : <Image source={flower} resizeMode="contain" style={{ position: 'absolute', left: w * (n > 1 ? 0.12 : 0.24), top: w * 0.1, width: w * 0.48, height: w * 0.48 }} />}
      {!each && n > 1 && <Text style={{ position: 'absolute', left: w * 0.6, top: w * 0.21, fontFamily: 'PottedSerif', fontSize: w * 0.24, lineHeight: w * 0.3, color: '#4a2a10' }}>{`×${n}`}</Text>}
    </Animated.View>
  );
}

export default function CounterScreen({ navigation, route }) {
  const { state, dispatch } = useGame();
  const [box, setBox] = useState({ w: 0, h: 0 });
  const [invOpen, setInvOpen] = useState(false);
  const sw = box.w, sh = box.h;
  const fx = (v) => (v / W) * sw;
  const fy = (v) => (v / H) * sh;

  const live = openOrders(state.player)[0] ?? null;
  const list = state.player.customers?.list ?? [];

  // The customer at the counter: { order, line }. phase: 'in' | 'ask' | 'happy' | 'out'.
  const [cur, setCur] = useState(null);
  const [phase, setPhase] = useState('in');
  const t = useRef(new Animated.Value(0)).current;       // 0 = at the door, 1 = at the counter
  const hop = useRef(new Animated.Value(0)).current;     // 0..-1 of a hop
  const gone = useRef(new Animated.Value(1)).current;    // opacity
  const stub = useRef(new Animated.Value(0)).current;    // 0 = order stub up, 1 = taken down (going to the workstation)
  const [taking, setTaking] = useState(false);
  const [opened, setOpened] = useState(false);           // the order is only read once you tap the customer
  const [mode, setMode] = useState('card');                 // 'card' (reading the order) | 'pack' (putting flowers in the box)
  const [packed, setPacked] = useState([]);                  // flowers dropped in the box so far
  const [boxState, setBoxState] = useState('open');          // 'open' | 'closing' | 'closed'
  const [placing, setPlacing] = useState(null);              // a bouquet from the table being set on the counter
  const drop = useRef(new Animated.Value(0)).current;        // the bouquet settling onto the counter
  const timers = useRef([]);
  useEffect(() => () => timers.current.forEach(clearTimeout), []);
  useBack(opened && phase === 'ask' && mode === 'card', () => setOpened(false));
  const later = (fn, ms) => { timers.current.push(setTimeout(fn, ms)); };
  const takeDown = (toBox) => {
    if (taking) return;
    setTaking(true);
    Animated.timing(stub, { toValue: 1, duration: 520, easing: Easing.in(Easing.cubic), useNativeDriver: false }).start(() => {
      navigation.navigate('Bouquet', toBox ? { pack: order.id } : { takeOrder: order.id });
      later(() => { setTaking(false); stub.setValue(0); }, 400);
    });
  };
  // a closed box packed at the workstation arrives: set it on the counter, then the customer reacts
  const deliverBox = route?.params?.deliverBox;
  useEffect(() => {
    if (!deliverBox) return;
    navigation.setParams({ deliverBox: undefined });
    setMode('pack'); setPlacing({ pic: BOX_IMAGES.iso }); drop.setValue(0);
    Animated.timing(drop, { toValue: 1, duration: 520, easing: Easing.out(Easing.bounce), useNativeDriver: false }).start();
    later(() => { dispatch({ type: 'DELIVER_FLOWERS', id: deliverBox.orderId, given: deliverBox.given }); playSfx(SFX.coin, 1); }, 900);
  }, [deliverBox]);
  const dropInBox = (flowerKey) => {
    if (!order || order.type !== 'flowers' || boxState !== 'open') return;
    if (packed.length >= order.qty) return;
    if ((harvested[flowerKey] ?? 0) - packed.filter((k) => k === flowerKey).length <= 0) return;
    const next = [...packed, flowerKey];
    setPacked(next);
    if (next.length >= order.qty) {
      setBoxState('closing');
      later(() => setBoxState('closed'), 380);
      later(() => dispatch({ type: 'DELIVER_FLOWERS', id: order.id, given: next }), 950);
    }
  };
  const running = useRef(null);

  const hopLoop = (n, ms) => {
    const steps = [];
    for (let i = 0; i < n; i++) {
      steps.push(Animated.timing(hop, { toValue: -1, duration: ms / 2, easing: Easing.out(Easing.quad), useNativeDriver: false }));
      steps.push(Animated.timing(hop, { toValue: 0, duration: ms / 2, easing: Easing.in(Easing.quad), useNativeDriver: false }));
    }
    return Animated.sequence(steps);
  };

  // A waiting order and nobody at the counter: the next customer comes in.
  useEffect(() => {
    if (cur || !live) return undefined;
    setCur({ order: live, line: null });
    setPhase('in'); setMode('card'); setOpened(false); setPacked([]); setBoxState('open'); setPlacing(null);
    t.setValue(0); hop.setValue(0); gone.setValue(1);
    const anim = Animated.parallel([
      Animated.timing(t, { toValue: 1, duration: HOPS * HOP_MS, easing: Easing.linear, useNativeDriver: false }),
      hopLoop(HOPS, HOP_MS),
    ]);
    running.current = anim;
    anim.start(({ finished }) => { if (finished) setPhase('ask'); });
    return undefined;
  }, [live?.id, cur === null]);

  // Whoever stood here is no longer on today's list (a new day came while the game was closed): the counter is free again.
  useEffect(() => { if (cur && phase !== 'happy' && phase !== 'out' && !list.some((o) => o.id === cur.order.id)) { running.current && running.current.stop(); setCur(null); } }, [list, cur, phase]);

  // The one at the counter has been served: joy hops, thanks, then out the door.
  const here = useIsFocused();
  const served = cur && list.find((o) => o.id === cur.order.id)?.done;
  useEffect(() => {
    if (!served || !here || phase !== 'ask') return undefined;   // they wait for you to come back from the table before they say thank you
    setPhase('happy');
    setTimeout(() => setPhase('out'), HAPPY_MS);
    setCur((c) => ({ ...c, line: list.find((o) => o.id === c.order.id)?.upset ? 'Hmph. That is not what I asked for.' : (CUSTOMERS[c.order.customer]?.thanks ?? '') }));
    const anim = Animated.sequence([
      hopLoop(2, 320),
      Animated.delay(HAPPY_MS - 640),
      Animated.parallel([
        Animated.timing(t, { toValue: 0, duration: 900, easing: Easing.in(Easing.quad), useNativeDriver: false }),
        Animated.timing(gone, { toValue: 0, duration: 900, useNativeDriver: false }),
        hopLoop(3, 300),
      ]),
    ]);
    running.current = anim;
    anim.start(({ finished }) => { if (finished) { setCur(null); setPhase('in'); } });
    return undefined;
  }, [served, here, phase]);

  // (the effects above start animations that must outlive their own re-render, so
  // they are stopped only when the screen goes away)
  useEffect(() => () => running.current && running.current.stop(), []);

  // "Later": the customer goes to the end of the queue and the next one comes in. If nobody else is waiting, the slip just closes.
  const askLater = () => {
    setOpened(false);
    if (openOrders(state.player).length < 2) return;
    dispatch({ type: 'LATER_CUSTOMER', id: cur.order.id });
    setPhase('out');
    const anim = Animated.parallel([
      Animated.timing(t, { toValue: 0, duration: 900, easing: Easing.in(Easing.quad), useNativeDriver: false }),
      Animated.timing(gone, { toValue: 0, duration: 900, useNativeDriver: false }),
      hopLoop(3, 300),
    ]);
    running.current = anim;
    anim.start(({ finished }) => { if (finished) { setCur(null); setPhase('in'); } });
  };
  const order = cur?.order;
  const upset = !!(cur && list.find((o) => o.id === cur.order.id)?.upset);
  const made = cur && list.find((o) => o.id === cur.order.id)?.made;   // the bouquet they were given
  const fullW = (SPOT.h * SPRITE_ASPECT * sh) / H;                       // how wide they are drawn at the counter
  const c = order ? CUSTOMERS[order.customer] : null;
  const harvested = state.player.harvestedFlowers ?? {};
  const have = order ? (harvested[order.flowerKey] ?? 0) : 0;
  const anyHave = Object.values(harvested).reduce((n, v) => n + v, 0);
  const canGive = order?.type === 'flowers' && anyHave >= order.qty;   // any flowers can go in the box, even the wrong ones
  const done = list.filter((o) => o.done).length;
  const art = order ? TRADE_IMAGES[TRADE_FLOWERS[order.flowerKey]?.img] : null;

  // The customer's rectangle, in picture pixels, as t goes 0 -> 1.
  const feetY = t.interpolate({ inputRange: [0, 1], outputRange: [DOOR.feetY, SPOT.feetY] });
  const height = t.interpolate({ inputRange: [0, 1], outputRange: [DOOR.h, SPOT.h] });
  const bump = (hpx) => hop.interpolate({ inputRange: [-1, 0], outputRange: [-hpx, 0] });

  return (
    <View style={styles.root} onLayout={(e) => setBox({ w: e.nativeEvent.layout.width, h: e.nativeEvent.layout.height })}>
      <Image source={COUNTER_BG} style={styles.bg} resizeMode="stretch" />
      {sw > 0 && <ShopDressing sw={sw} sh={sh} />}

      {sw > 0 && cur && (
        // everything below the counter's top edge is cut off, so they stand behind it
        <View style={{ position: 'absolute', left: 0, top: 0, width: sw, height: fy(COUNTER_TOP), overflow: 'hidden', zIndex: 5 }} pointerEvents="none">
          <Animated.View
            style={{
              position: 'absolute', opacity: phase === 'ask' && mode === 'card' && opened ? 0 : gone,
              left: fx(DOOR.x),
              width: Animated.multiply(height, SPRITE_ASPECT * sh / H),
              height: Animated.multiply(height, sh / H),
              top: Animated.subtract(Animated.multiply(feetY, sh / H), Animated.multiply(height, sh / H)),
              transform: [
                { translateX: Animated.add(Animated.multiply(t, fx(SPOT.x - DOOR.x)), Animated.multiply(Animated.multiply(height, SPRITE_ASPECT * sh / H), -0.5)) },
                { translateY: bump(fy(26)) },
              ],
            }}
          >
            {phase !== 'in' && phase !== 'ask' && !upset && canHold(order.customer, made) ? (
              <Animated.View style={{ position: 'absolute', width: fullW, height: fullW * 1.5, left: Animated.multiply(Animated.subtract(Animated.multiply(height, SPRITE_ASPECT * sh / H), fullW), 0.5), top: Animated.multiply(Animated.subtract(Animated.multiply(height, sh / H), fullW * 1.5), 0.5), transform: [{ scale: Animated.divide(height, SPOT.h) }] }}>
                <CustomerBouquet customer={order.customer} made={made} w={fullW} />
              </Animated.View>
            ) : <Image source={(CUSTOMER_POSES[order.customer] || {})[phase === 'in' ? 'wave' : phase === 'ask' ? 'think' : (upset ? 'angry' : (order.type === 'flowers' ? 'box' : 'hold'))] || CUSTOMER_IMAGES[order.customer]} style={{ width: '100%', height: '100%' }} resizeMode="contain" />}
          </Animated.View>
        </View>
      )}

      {/* the things on the counter stand in front of the customer */}
      {sw > 0 && ['till', 'cup', 'ribbons', 'scissors'].map((n) => <CounterThing key={n} name={n} sw={sw} sh={sh} style={{ zIndex: 7 }} />)}

      {sw > 0 && cur && phase === 'ask' && mode === 'card' && !opened && (
        <Pressable onPress={() => setOpened(true)} style={{ position: 'absolute', left: fx(SPOT.x - 190), top: fy(110), width: fx(380), height: fy(540), zIndex: 12 }}>
          <CallBubble w={fx(170)} flower={TRADE_IMAGES[TRADE_FLOWERS[order.flowerKey]?.img] || art} n={order.type === 'flowers' ? order.qty : 1} each={order.type !== 'flowers' && order.combo?.length === 3 ? order.combo.map((k) => TRADE_IMAGES[TRADE_FLOWERS[k]?.img] || art) : null} />
        </Pressable>
      )}

      {sw > 0 && cur && phase === 'ask' && mode === 'card' && opened && (
        <>
        {/* the shop goes hazy while you read the order */}
        <View style={styles.haze} />
        {/* the customer's head peeks in at the bottom left */}
        <View pointerEvents="none" style={{ position: 'absolute', left: fx(-20), bottom: 0, width: fx(640), height: fx(600), overflow: 'hidden', zIndex: 25 }}>
          <Image source={(CUSTOMER_POSES[order.customer] || {})[phase === 'happy' ? (upset ? 'angry' : 'hold') : 'think'] || CUSTOMER_IMAGES[order.customer]}
            style={{ position: 'absolute', left: 0, top: fx(20), width: fx(640), height: fx(960) }} resizeMode="contain" />
        </View>
        <Animated.View style={[styles.bubbleWrap, { left: (sw - fx(860)) / 2, top: (sh - fx(860) * 593 / 900) / 2 - fy(8), width: fx(860), opacity: stub.interpolate({ inputRange: [0, 0.8, 1], outputRange: [1, 1, 0] }), transform: [{ translateY: stub.interpolate({ inputRange: [0, 1], outputRange: [0, sh * 0.55] }) }, { scale: stub.interpolate({ inputRange: [0, 1], outputRange: [1.28, 0.55] }) }, { rotate: stub.interpolate({ inputRange: [0, 1], outputRange: ['0deg', '-8deg'] }) }] }]}>
          <View style={[styles.bubble, { width: fx(860), height: fx(860) * 593 / 900 }]}>
            <View style={styles.plainCard} />
            {phase === 'happy' ? (
              <View style={[slot(120, 120, 780, 330), styles.doneRow]}>
                <Image source={BOOK_STAMP} style={styles.stamp} resizeMode="contain" />
                <Text style={[styles.say, { flex: 1 }]}>{cur.line}</Text>
              </View>
            ) : (
              <>
                <View style={styles.ticket}>
                  <View style={styles.tkLeft}>
                    <Text style={[styles.name, { fontSize: 19, lineHeight: 22, textAlign: 'center' }]} numberOfLines={2}>{c.name.replace('Gardener ', '')}</Text>
                    <Text style={[styles.tkCount, { fontSize: 11 }]}>Customer {Math.min(done + 1, CUSTOMERS_PER_DAY)} of {CUSTOMERS_PER_DAY}</Text>
                  </View>
                  <View style={styles.tkRight}>
                    <View style={styles.tkSay}><Text style={styles.say} numberOfLines={3}>{customerLine(order, 'short')}</Text></View>
                    <View style={styles.tkHeadRow}>
                      <Text style={styles.tkHead}>{order.type === 'flowers' ? 'They would like' : 'Make them a bouquet'}</Text>
                  <View style={styles.tkReward}>
                    <Image source={UI_IMAGES.goldcoins} style={styles.coin} resizeMode="contain" />
                    <Text style={styles.pay}>{order.type === 'flowers' ? `${order.coins} coins` : `Tip up to ${Math.round(order.tip * 1.5)}`}</Text>
                    {order.type === 'flowers' && order.seed && SEED_ICONS[order.seed] ? <Image source={SEED_ICONS[order.seed]} style={styles.seed} resizeMode="contain" /> : null}
                  </View>
                    </View>
                    {order.type === 'flowers' ? (
                      <TkRow fx={fx} source={art} label={flowerName(order.flowerKey)} right={`${Math.min(have, order.qty)} / ${order.qty}`} bad={have < order.qty} />
                    ) : null}
                    {order.type === 'flowers' ? (have < order.qty && <Text style={styles.tkMore}>{canGive ? 'You can grow what they asked for, or give them something else for less.' : 'Grow some more in your garden, then come back.'}</Text>
                    ) : (
                      <>
                        <TkRow fx={fx} source={art} cluster={order.combo} label={order.combo ? tidy(order.combo) : flowerName(order.flowerKey)} right={order.combo ? `${gotOf(order.combo, state.player.harvestedFlowers)} / ${order.combo.length}` : undefined} bad={!!order.combo && gotOf(order.combo, state.player.harvestedFlowers) < order.combo.length} />
                        <TkRow fx={fx} source={PAPER_ART[order.paper] || MAKE_IMAGES.paper} label={`${BOUQUET_PAPERS[order.paper]?.name} paper`} />
                        <TkRow fx={fx} source={(BOW_IMAGES[BOW_COLOR[order.ribbon]] || [])[0] || MAKE_IMAGES[order.ribbon]} label={((r) => `${r[0].toUpperCase()}${r.slice(1)} ribbon`)(RIBBON_NAMES[order.ribbon] ?? 'red')} />
                      </>
                    )}
                  </View>
                </View>
                <View style={styles.tkFoot}>
                  <PaintedButton label="Later" tone="cream" onPress={askLater} h={fx(62)} fontSize={Math.max(13, fx(21))} style={{ width: Math.max(74, fx(140)) }} />
                  <PlateBtn
                    label={order.type === 'flowers' ? (have >= order.qty ? 'Pack the flowers' : canGive ? 'Pack others' : 'Not enough yet') : 'To the table'}
                    w={Math.max(138, fx(262))} h={fx(62)} fs={Math.max(13, fx(21))} disabled={order.type === 'flowers' && !canGive}
                    onPress={() => takeDown(order.type === 'flowers')}
                  />
                </View>
              </>
            )}
          </View>
        </Animated.View>
      </>
      )}

      {/* the counter: the open box to put flowers in, or the bouquet you just made, set on the empty place */}
      {sw > 0 && cur && mode === 'pack' && (phase === 'ask' || placing) && (
        <>
          {placing ? (
            <Animated.Image source={placing.pic} resizeMode="contain" style={{
              position: 'absolute', left: fx(BOX_SPOT.x - BOX_SPOT.w * 0.45), width: fx(BOX_SPOT.w * 0.9), height: fx(BOX_SPOT.w * 0.9), zIndex: 28,
              top: drop.interpolate({ inputRange: [0, 1], outputRange: [fy(BOX_SPOT.y - 420), fy(BOX_SPOT.y - 250)] }),
              opacity: drop.interpolate({ inputRange: [0, 0.2, 1], outputRange: [0, 1, 1] }),
            }} />
          ) : (
            <View pointerEvents="none" style={{ position: 'absolute', left: fx(BOX_SPOT.x - BOX_SPOT.w / 2), top: fy(BOX_SPOT.y - BOX_SPOT.w * 0.36), width: fx(BOX_SPOT.w), height: fx(BOX_SPOT.w) * 0.72, zIndex: 28 }}>
              <Image source={boxState === 'open' ? BOX_IMAGES.open : boxState === 'closing' ? BOX_IMAGES.closing : BOX_IMAGES.top} style={boxState === 'closed' ? { position: 'absolute', left: '14%', top: '30%', width: '72%', height: '68%' } : { position: 'absolute', width: '100%', height: '100%' }} resizeMode="contain" />
              {boxState === 'open' && packed.map((k, i) => (
                <Image key={i} source={TRADE_IMAGES[TRADE_FLOWERS[k].img]} resizeMode="contain" style={{ position: 'absolute', left: `${17 + i * 18}%`, top: '36%', width: '30%', height: '40%' }} />
              ))}
            </View>
          )}
        </>
      )}

      {/* the customer's reaction once you have handed it over */}
      {sw > 0 && cur && phase === 'happy' && cur.line ? (
        <View pointerEvents="none" frame="tag" style={{ position: 'absolute', left: (sw - fx(680)) / 2, top: fy(40), width: fx(680), paddingVertical: 10, zIndex: 40, alignItems: 'center', justifyContent: 'center' }}>
          <Text style={[styles.say, { color: upset ? '#8a2a1a' : '#4a2a10', fontSize: 16, textAlign: 'center', paddingHorizontal: fx(50) }]} numberOfLines={2}>{cur.line}</Text>
        </View>
      ) : null}
      {/* the ribbon rack: over to the bouquet table, whoever is waiting */}
      {sw > 0 && !(phase === 'ask' && opened) && mode === 'card' && cur && (
        <MapTagButton label="Bouquets" x={940} y={262} box={{ w: sw, h: sh }} z={13} onPress={() => navigation.navigate('Bouquet')} />
      )}
      {sw > 0 && !cur && done < CUSTOMERS_PER_DAY && <PaintedButton label="Make a bouquet" tone="green" h={fx(80)} fontSize={Math.max(14, fx(26))} onPress={() => navigation.navigate('Bouquet')} style={{ position: 'absolute', left: (sw - fx(330)) / 2, top: fy(600), width: fx(330), zIndex: 45 }} />}

      {sw > 0 && !cur && (
        done >= CUSTOMERS_PER_DAY ? (
          <>
          <View pointerEvents="none" style={styles.haze} />
          <View frame="panel" style={[styles.dayCard, { left: (sw - fx(900)) / 2, top: fy(150), width: fx(900) }]}>
            <Text style={styles.dayTitle}>Day complete</Text>
            <View style={styles.dayFaces}>
              {list.filter((o) => o.done && CUSTOMERS[o.customer]).slice(0, CUSTOMERS_PER_DAY).map((o) => (
                <View key={o.id} style={{ alignItems: 'center', gap: 3 }}>
                  <Portrait customerKey={o.customer} size={fx(150)} />
                  <Text style={styles.dayName}>{CUSTOMERS[o.customer].name.replace('Gardener ', '')}</Text>
                </View>
              ))}
            </View>
            <Text style={styles.dayTxt}>Everyone has been served. New customers come tomorrow.</Text>
            <PaintedButton label="Make a bouquet" tone="green" h={fx(80)} fontSize={Math.max(14, fx(26))} onPress={() => navigation.navigate('Bouquet')} style={{ width: fx(330), alignSelf: 'center' }} />
          </View>
          </>
        ) : (
          <View pointerEvents="none" frame="tag" style={{ position: 'absolute', left: (sw - fx(700)) / 2, top: fy(300), width: fx(700), paddingVertical: 14, zIndex: 40, alignItems: 'center', justifyContent: 'center' }}>
            <Text style={styles.quietTxt} numberOfLines={2}>The shop is quiet right now.</Text>
          </View>
        )
      )}


      <CoinHUD />
      <ScreenHud
        sw={sw} sh={sh}
        onMap={() => navigation.navigate('Map')}
        onInventory={() => setInvOpen(true)}
      />
      {invOpen && <InventoryOverlay onClose={() => setInvOpen(false)} onPick={() => setInvOpen(false)} />}
    </View>
  );
}

const styles = StyleSheet.create({
  root: { flex: 1, backgroundColor: '#2a1608' },
  bg: { position: 'absolute', top: 0, left: 0, right: 0, bottom: 0, width: '100%', height: '100%' },
  bubbleWrap: { position: 'absolute', zIndex: 20 },
  tray: { position: 'absolute', backgroundColor: 'rgba(250,236,200,0.9)', borderRadius: 18, borderWidth: 3, borderColor: '#b8793a', zIndex: 20, alignItems: 'center', paddingTop: 6 },
  trayHint: { fontFamily: 'Nunito', fontSize: 13, color: '#5a3410' },
  trayCount: { position: 'absolute', right: -4, bottom: -4, backgroundColor: '#5a3410', borderRadius: 9, minWidth: 18, height: 18, alignItems: 'center', justifyContent: 'center', paddingHorizontal: 4 },
  trayCountTxt: { fontFamily: 'Nunito', fontSize: 10.5, color: '#fff3d6' },
  callBubble: { position: 'absolute', top: 0, alignSelf: 'center', left: '38%', width: 54, height: 54, borderRadius: 27, backgroundColor: '#fbf0cf', borderWidth: 3, borderColor: '#b8793a', alignItems: 'center', justifyContent: 'center' },
  callTxt: { fontFamily: HEAD, fontSize: 28, color: '#b04a2a' },
  haze: { position: 'absolute', left: 0, top: 0, right: 0, bottom: 0, zIndex: 15, backgroundColor: 'rgba(48,30,14,0.5)', ...(Platform.OS === 'web' ? { backdropFilter: 'blur(5px)', WebkitBackdropFilter: 'blur(5px)' } : {}) },
  bubble: { alignItems: 'stretch' },
  plainCard: { position: 'absolute', left: 0, top: 0, right: 0, bottom: 0, backgroundColor: '#f3e0b6', borderWidth: 4, borderColor: '#8a5a2a', borderRadius: 20 },
  ticket: { position: 'absolute', left: '5%', right: '5%', top: '7%', height: '60%', flexDirection: 'row', gap: 16 },
  tkLeft: { width: '25%', alignItems: 'center', justifyContent: 'flex-start', paddingTop: 10 },
  tkPortrait: { width: '70%', aspectRatio: 1, borderRadius: 14, backgroundColor: '#efe2ca', borderWidth: 2, borderColor: '#cbb08a', alignItems: 'center', justifyContent: 'center', marginBottom: 4 },
  tkCount: { fontFamily: BODY, fontSize: 11, color: '#8a6a40' },
  tkRight: { flex: 1, justifyContent: 'flex-start' },
  tkSay: { paddingHorizontal: 2, paddingBottom: 6, marginBottom: 5, borderBottomWidth: 2, borderBottomColor: '#e2d2b4' },
  tkHead: { fontFamily: 'Nunito', fontSize: 10.5, color: '#7a5030', marginBottom: 2 },
  tkHeadRow: { flexDirection: 'row', alignItems: 'center', justifyContent: 'space-between', marginBottom: 1 },
  tkMore: { fontFamily: 'Nunito', fontSize: 13, lineHeight: 18, color: '#7a5030', marginTop: 8 },
  tkRow: { flexDirection: 'row', alignItems: 'center', gap: 10, paddingHorizontal: 2, paddingVertical: 2, borderBottomWidth: 1, borderBottomColor: '#e2d2b4' },
  tkIcon: { width: 38, height: 38, alignItems: 'center', justifyContent: 'center' },
  tkLabel: { flex: 1, fontFamily: HEAD, fontSize: 14, color: '#4a2a10' },
  tkRight2: { fontFamily: HEAD, fontSize: 13, color: '#3f7a2e' },
  tkFoot: { position: 'absolute', left: '31%', right: '6%', bottom: '5.5%', flexDirection: 'row', alignItems: 'center', justifyContent: 'flex-end', gap: 10 },
  tkReward: { flexDirection: 'row', alignItems: 'center', gap: 5, paddingHorizontal: 2 },
  tileBox: { backgroundColor: '#efe2ca', borderWidth: 2, borderColor: '#cbb08a', borderRadius: 14 },
  rewardBar: { backgroundColor: '#ecd9a6', borderRadius: 12, borderWidth: 2, borderColor: '#e2d2b4' },
  inner: { position: 'absolute', left: '14%', right: '15%', top: '17%', bottom: '13%', justifyContent: 'space-between' },
  fillImg: { position: 'absolute', left: 0, top: 0, width: '100%', height: '100%' },
  go: { justifyContent: 'center', alignItems: 'center', paddingTop: '2.5%' },
  goTxt: { fontFamily: 'Nunito', fontSize: 14.5, color: '#fbf3da', textShadowColor: 'rgba(40,24,6,0.85)', textShadowOffset: { width: 0, height: 1 }, textShadowRadius: 2 },
  slip: { position: 'absolute', left: 0, top: 0, width: '100%', height: '100%' },
  tail: { position: 'absolute', left: -14, top: 120, width: 0, height: 0, borderTopWidth: 12, borderBottomWidth: 12, borderRightWidth: 18, borderTopColor: 'transparent', borderBottomColor: 'transparent', borderRightColor: '#7a3e1a' },
  who: { flexDirection: 'row', alignItems: 'center', gap: 8, marginBottom: 2 },
  name: { fontFamily: HEAD, fontSize: 17, color: '#4a2a10' },
  count: { fontFamily: BODY, fontSize: 11, color: '#8a6a40' },
  say: { fontFamily: BODY, fontSize: 12.5, color: '#4a2a10', lineHeight: 16 },
  photo: { width: 58, height: 58, alignItems: 'center', justifyContent: 'center' },
  tiles: { flexDirection: 'row', justifyContent: 'center', gap: 14, marginTop: 4 },
  tileTxt: { fontFamily: 'Nunito', fontSize: 11, color: '#6a4a28' },
  reward: { flexDirection: 'row', alignItems: 'center', justifyContent: 'center', gap: 10 },
  orderRow: { flexDirection: 'row', alignItems: 'center', gap: 6, marginTop: 4 },
  flower: { width: 30, height: 32 },
  want: { fontFamily: 'Nunito', fontSize: 14.5, color: '#3f7a2e' },
  ribbon: { width: 70, height: 6.5 },
  coin: { width: 18, height: 18 },
  pay: { fontFamily: 'Nunito', fontSize: 14, color: '#a8700a' },
  xp: { fontFamily: BODY, fontSize: 11.5, color: '#8a6a40', marginLeft: 1 },
  seed: { width: 22, height: 22, marginLeft: 6 },
  doneRow: { flexDirection: 'row', alignItems: 'center', gap: 8 },
  stamp: { width: 40, height: 39 },
  quiet: { position: 'absolute', alignItems: 'center', zIndex: 10 },
  dayCard: { position: 'absolute', zIndex: 40, alignItems: 'center', gap: 8, paddingVertical: 8, paddingHorizontal: 20 },
  dayTitle: { fontFamily: HEAD, fontSize: 26, color: '#4a2a10' },
  dayFaces: { flexDirection: 'row', gap: 18 },
  dayName: { fontFamily: HEAD, fontSize: 14, color: '#4a2a10' },
  dayTxt: { fontFamily: BODY, fontSize: 13, color: '#6a4524', textAlign: 'center' },
  quietTxt: { fontFamily: HEAD, fontSize: 20.5, color: '#4a2a10', textAlign: 'center' },
  bottom: { position: 'absolute', right: 16, bottom: 12, zIndex: 30 },
});
