import React, { useEffect, useRef, useState } from 'react';
import { View, Text, Image, Pressable, Animated, Easing, PanResponder, StyleSheet } from 'react-native';
import { useGame } from '../context/GameContext';
import { MAP_BG, UI_IMAGES, SFX } from '../engine/assets';
import { SPRIG as SPRIGS } from '../engine/flowers';
import { dayKey } from '../engine/petEffects';
import { wildToday } from '../engine/wild';
import { playSfx } from '../engine/audio';
import GrannyWalker from '../components/GrannyWalker';
import HerbalistMenu, { useHerbalistFlag } from '../components/HerbalistCorner';
import { MapTagButton } from '../components/MapTag';
import Hint from '../components/Hint';
import CoinHUD from '../components/CoinHUD';
import ScreenHud from '../components/ScreenHud';
import GoalsSheet, { GoalsButton } from '../components/GoalsSheet';
import Bubble from '../components/Bubble';
import { HEAD_FONT } from '../components/PaintedButton';

// The town is a picture larger than the screen: drag to look around. Everything on it (signs, Granny, wildflowers, the barrel)
// is placed in pixels of that picture and moves along with it.
const TOWN_W = 1670, TOWN_H = 941, SEEN = 1270;           // SEEN: how much of the town's width fits on the screen
const SIGNS = [
  { label: 'MARKET', dest: 'Trade', x: 858, y: 520 },
  { label: 'NURSERY', dest: 'Nursery', x: 440, y: 402 },
  { label: 'HOME', dest: 'Home', x: 100, y: 655 },
  { label: 'ADOPT', dest: 'PetShop', x: 682, y: 318 },
  { label: 'APARTMENTS', dest: 'Building', x: 1330, y: 560 },     // straight up to the flats
  { label: 'LOBBY', dest: 'Lobby', x: 1424, y: 738, door: [1384, 762, 86, 122] },   // the front door: tap the sign or the door
  { label: 'FLORIST', dest: 'Counter', x: 900, y: 205 },
  { label: 'CAFÉ', dest: 'Gallery', x: 1080, y: 84 },
];
const WELL = { x: 1047, y: 308, w: 62, h: 78 };           // the rain barrel beside the florist
const WISHES = [
  { kind: 'coins', n: 20, text: 'Your wish came back with 20 coins.' },
  { kind: 'coins', n: 35, text: 'Something glitters in the barrel: 35 coins!' },
  { kind: 'seed', key: 'daisy', text: 'A daisy seed bag was floating in the barrel.' },
  { kind: 'seed', key: 'poppy', text: 'A poppy seed bag was floating in the barrel.' },
  { kind: 'balm', text: 'The barrel gives you a jar of Bug Balm.' },
];
const POINTERS = [{ label: 'Lobby', x: 1424, y: 738 }, { label: 'Home', x: 100, y: 655 }];
let last = null;                                            // where you were looking when you left (middle of the view, town pixels)

function EdgeSign({ q, pan, k, sw, sh, onPress }) {
  const see = () => { const x = pan.x.__getValue() + q.x * k, y = pan.y.__getValue() + q.y * k; return x > sw - 10 ? 1 : x < 10 ? -1 : y > sh - 6 || y < 6 ? (q.x * k + pan.x.__getValue() > sw / 2 ? 1 : -1) : 0; };
  const [side, setSide] = useState(0);
  useEffect(() => { const go = () => setSide(see()); go(); const id = pan.addListener(go); return () => pan.removeListener(id); }, [sw, sh, k]);
  if (!side) return null;
  const arrow = <View style={{ width: 0, height: 0, borderTopWidth: 6, borderBottomWidth: 6, borderTopColor: 'transparent', borderBottomColor: 'transparent', [side > 0 ? 'borderLeftWidth' : 'borderRightWidth']: 9, [side > 0 ? 'borderLeftColor' : 'borderRightColor']: '#8a5a2a' }} />;
  return (
    <Pressable accessibilityLabel={`Show me the ${q.label.toLowerCase()}`} hitSlop={8} onPress={onPress} style={[styles.edge, { bottom: sh * 0.07 }, side > 0 ? { right: 10 } : { left: 10 }]}>
      {side < 0 && arrow}<Text style={styles.edgeText}>{q.label}</Text>{side > 0 && arrow}
    </Pressable>
  );
}

function Wildflower({ f, k, onPick }) {
  const a = useRef(new Animated.Value(0)).current, up = useRef(new Animated.Value(0)).current;
  const [gone, setGone] = useState(false);
  useEffect(() => {
    const loop = Animated.loop(Animated.sequence([1, -1, 0].map((toValue) => Animated.timing(a, { toValue, duration: 1300, easing: Easing.inOut(Easing.sin), useNativeDriver: true }))));
    loop.start();
    return () => loop.stop();
  }, []);
  const h = 58 * k, w = h * 0.8;
  const pick = () => {
    if (gone) return;
    setGone(true); playSfx(SFX.pop, 0.9);
    Animated.timing(up, { toValue: 1, duration: 650, easing: Easing.out(Easing.quad), useNativeDriver: true }).start(() => onPick(f));
  };
  return (
    <Pressable accessibilityLabel={`Pick a wild ${f.flower}`} onPress={pick} hitSlop={10} style={{ position: 'absolute', left: f.x * k - w / 2, top: f.y * k - h, width: w, height: h, zIndex: 7 }}>
      <Animated.Image source={SPRIGS[f.flower]} resizeMode="contain" style={{ width: w, height: h, opacity: up.interpolate({ inputRange: [0, 0.6, 1], outputRange: [1, 1, 0] }), transform: [
        { translateY: up.interpolate({ inputRange: [0, 1], outputRange: [0, -46 * k] }) },
        { rotate: a.interpolate({ inputRange: [-1, 1], outputRange: ['-4deg', '4deg'] }) }] }} />
    </Pressable>
  );
}

export default function MapScreen({ navigation }) {
  const { state, dispatch } = useGame();
  const [box, setBox] = useState({ w: 0, h: 0 });
  const [granny, setGranny] = useState(false), [goals, setGoals] = useState(false);
  const [well, setWell] = useState(null);
  const flag = useHerbalistFlag();
  const sw = box.w, sh = box.h, k = Math.max(sw / SEEN, sh / TOWN_H);
  const today = dayKey(Date.now());
  const picked = state.player.wild?.day === today ? state.player.wild.got : [];
  const canWish = state.player.wishDay !== today;

  // ── looking around ──
  const pan = useRef(new Animated.ValueXY({ x: 0, y: 0 })).current;
  const v = useRef({ x: 0, y: 0, sx: 0, sy: 0, minX: 0, minY: 0 }).current;
  const lim = (x, y) => [Math.min(0, Math.max(v.minX, x)), Math.min(0, Math.max(v.minY, y))];
  const put = (x, y) => { [v.x, v.y] = lim(x, y); pan.setValue({ x: v.x, y: v.y }); };
  useEffect(() => {
    if (!sw) return undefined;
    v.minX = sw - TOWN_W * k; v.minY = sh - TOWN_H * k;
    const [mx, my] = last ?? [635, 372];
    put(sw / 2 - mx * k, sh / 2 - my * k);
    const id = pan.addListener((p) => { v.x = p.x; v.y = p.y; last = [(v.w2 - p.x) / v.k, (v.h2 - p.y) / v.k]; });
    v.w2 = sw / 2; v.h2 = sh / 2; v.k = k;
    return () => pan.removeListener(id);
  }, [sw, sh]);
  const drag = useRef(PanResponder.create({
    onMoveShouldSetPanResponderCapture: (_, g) => Math.hypot(g.dx, g.dy) > 7,     // a small movement is still a tap on a sign
    onPanResponderTerminationRequest: () => false,
    onPanResponderGrant: () => { pan.stopAnimation(); v.sx = v.x; v.sy = v.y; },
    onPanResponderMove: (_, g) => put(v.sx + g.dx, v.sy + g.dy),
    onPanResponderRelease: (_, g) => {                                            // let go: it glides on a little
      const [x, y] = lim(v.x + g.vx * 190, v.y + g.vy * 190);
      if (Math.hypot(x - v.x, y - v.y) > 3) Animated.timing(pan, { toValue: { x, y }, duration: 520, easing: Easing.out(Easing.cubic), useNativeDriver: false }).start();
    },
  })).current;

  const wish = () => {
    if (!canWish) { setWell('You have made your wish today. Come back tomorrow!'); return; }
    const gift = WISHES[Math.floor(Math.random() * WISHES.length)];
    playSfx(SFX.coin, 1);
    dispatch({ type: 'WISH', gift }); setWell(gift.text);
  };
  useEffect(() => { if (!well) return undefined; const t = setTimeout(() => setWell(null), 4200); return () => clearTimeout(t); }, [well]);
  const wild = wildToday(Date.now()).filter((f) => !picked.includes(f.spot));
  const got = picked.length;
  const bw = Math.max(210, 270 * k);

  return (
    <View style={styles.root} onLayout={(e) => setBox({ w: e.nativeEvent.layout.width, h: e.nativeEvent.layout.height })}>
      {sw > 0 && (
        <Animated.View {...drag.panHandlers} style={{ position: 'absolute', left: 0, top: 0, width: TOWN_W * k, height: TOWN_H * k, transform: pan.getTranslateTransform() }}>
          <Image source={MAP_BG} style={{ width: TOWN_W * k, height: TOWN_H * k }} resizeMode="stretch" draggable={false} />

          {wild.map((f) => <Wildflower key={f.spot} f={f} k={k} onPick={(q) => dispatch({ type: 'PICK_WILD', spot: q.spot, flower: q.flower })} />)}

          {/* the rain barrel by the florist: one wish a day */}
          <Pressable accessibilityLabel="Wishing barrel" onPress={wish} style={{ position: 'absolute', left: (WELL.x - WELL.w / 2) * k, top: (WELL.y - WELL.h) * k, width: WELL.w * k, height: WELL.h * k, zIndex: 6 }} />
          {canWish && !well && <Image pointerEvents="none" source={UI_IMAGES.goldcoins} resizeMode="contain" style={{ position: 'absolute', left: (WELL.x - 15) * k, top: (WELL.y - 112) * k, width: 30 * k, height: 30 * k, zIndex: 6 }} />}
          {well && <Bubble width={bw} text={well} style={{ left: WELL.x * k - bw * 0.78, top: (WELL.y - 84) * k - bw * 0.414, zIndex: 40 }} />}

          <Hint screen="map" line={false} spots={Object.fromEntries(['pot', 'seed', 'water', 'pick', 'deliver'].map((id) => { const b = SIGNS.find((q) => q.dest === (id === 'deliver' ? 'Counter' : 'Home')); return [id, { x: b.x * k, y: b.y * k, r: 58 }]; }))} />
          <GrannyWalker k={k} flag={flag} onOpen={() => setGranny(true)} />
          {SIGNS.filter((b) => b.door).map((b) => <Pressable key={'d' + b.label} accessibilityLabel={`${b.label} door`} onPress={() => navigation.navigate(b.dest)} style={{ position: 'absolute', left: b.door[0] * k, top: b.door[1] * k, width: b.door[2] * k, height: b.door[3] * k, zIndex: 9 }} />)}
          {SIGNS.map((b, i) => (
            <MapTagButton key={b.label} label={b.label} x={b.x} y={b.y} box={{ w: 1376 * k, h: 768 * k }} z={10 + i} delay={i * 180} onPress={() => navigation.navigate(b.dest)} />
          ))}
        </Animated.View>
      )}

      {/* a place you cannot see from here: its sign waits at the edge and walks you over */}
      {sw > 0 && POINTERS.map((q) => <EdgeSign key={q.label} q={q} pan={pan} k={k} sw={sw} sh={sh} onPress={() => { const [x, y] = lim(sw / 2 - q.x * k, sh / 2 - q.y * k); playSfx(SFX.tap, 0.6); Animated.timing(pan, { toValue: { x, y }, duration: 750, easing: Easing.inOut(Easing.cubic), useNativeDriver: false }).start(); }} />)}

      {got > 0 && wild.length > 0 && <Text pointerEvents="none" style={styles.count}>{`${wild.length} wildflower${wild.length > 1 ? 's' : ''} left to find today`}</Text>}
      <HerbalistMenu sw={sw} sh={sh} open={granny} setOpen={setGranny} />
      <Hint screen="map" ring={false} spots={{ pot: 1, seed: 1, water: 1, pick: 1, deliver: 1 }} />
      <CoinHUD beside />
      <ScreenHud sw={sw} sh={sh} onSettings={() => navigation.navigate('Settings')} onBook={() => navigation.navigate('FlowerBook')} />
      {sw > 0 && <GoalsButton onPress={() => setGoals(true)} style={{ position: 'absolute', right: (26 / 1376) * sw, top: (114 / 768) * sh, width: (88 / 1376) * sw, height: (88 / 768) * sh, zIndex: 30 }} />}
      {goals && <GoalsSheet onClose={() => setGoals(false)} />}
    </View>
  );
}

const styles = StyleSheet.create({
  root: { flex: 1, backgroundColor: '#2a2420', overflow: 'hidden' },
  edge: { position: 'absolute', zIndex: 29, flexDirection: 'row', alignItems: 'center', gap: 7, backgroundColor: '#f3e0b6', borderColor: '#8a5a2a', borderWidth: 2, borderRadius: 10, paddingHorizontal: 11, paddingVertical: 4 },
  edgeText: { fontFamily: HEAD_FONT, fontSize: 17, color: '#4a2a10' },
  count: { position: 'absolute', bottom: 12, alignSelf: 'center', fontFamily: HEAD_FONT, fontSize: 15, color: '#fff6e0', textShadowColor: 'rgba(40,22,10,0.85)', textShadowRadius: 5, textShadowOffset: { width: 0, height: 1 } },
});
