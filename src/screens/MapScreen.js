import React, { useEffect, useRef, useState } from 'react';
import { View, Text, Image, Pressable, Animated, Easing, PanResponder, StyleSheet, Platform } from 'react-native';
import { useGame } from '../context/GameContext';
import { MAP_BG, UI_IMAGES, SFX } from '../engine/assets';
import { SPRIG as SPRIGS } from '../engine/flowers';
import { dayKey } from '../engine/petEffects';
import { wildToday } from '../engine/wild';
import { playSfx } from '../engine/audio';
import GrannyWalker from '../components/GrannyWalker';
import HerbalistMenu, { useHerbalistFlag } from '../components/HerbalistCorner';
import CoinHUD from '../components/CoinHUD';
import ScreenHud from '../components/ScreenHud';
import GoalsSheet, { GoalsButton } from '../components/GoalsSheet';
import Bubble from '../components/Bubble';
import { HEAD_FONT } from '../components/PaintedButton';

// High-res expanded town picture (2402×1351). Everything on it (clickable places, Granny, wildflowers, fountain)
// is placed in pixels of this 2402×1351 picture and multiplied by `k`, so zooming in or out keeps everything glued to the cobbles.
const TOWN_W = 2402, TOWN_H = 1351, BASE_SEEN = 1220;

// Direct building & plot hit areas in 2402×1351 town pixels — no permanent text boxes cluttering the map.
const PLACES = [
  { label: 'Home',       dest: 'Home',     x0: 210,  y0: 545, x1: 460,  y1: 815,  lx: 335,  ly: 560 },
  { label: 'Nursery',    dest: 'Nursery',  x0: 385,  y0: 280, x1: 635,  y1: 520,  lx: 510,  ly: 310 },
  { label: 'Adopt',      dest: 'PetShop',  x0: 635,  y0: 255, x1: 738,  y1: 435,  lx: 686,  ly: 270 },
  { label: 'Florist',    dest: 'Counter',  x0: 725,  y0: 195, x1: 860,  y1: 365,  lx: 792,  ly: 215 },
  { label: 'Market',     dest: 'Trade',    x0: 585,  y0: 350, x1: 980,  y1: 590,  lx: 765,  ly: 425 },
  { label: 'Market',     dest: 'Trade',    x0: 980,  y0: 195, x1: 1165, y1: 330,  lx: 1072, ly: 215, id: 'Market2' },
  { label: 'Apartments', dest: 'Building', x0: 875,  y0: 330, x1: 1320, y1: 745,  lx: 1095, ly: 390 },
  { label: 'Café',       dest: 'Gallery',  x0: 1320, y0: 165, x1: 1665, y1: 475,  lx: 1495, ly: 215 },
  { label: 'Post Office', dest: 'PostOffice', x0: 1690, y0: 0, x1: 1860, y1: 190, lx: 1775, ly: 20 },
  { label: 'My Plot',    dest: 'Plot',     x0: 1275, y0: 680, x1: 1935, y1: 1085, lx: 1605, ly: 830 },
];

// The stone wishing fountain in the plaza outside the Café: one wish a day.
const WELL = { x: 1682, y: 525, w: 116, h: 88 };
const WISHES = [
  { kind: 'coins', n: 20, text: 'Your wish came back with 20 coins.' },
  { kind: 'coins', n: 35, text: 'Something glitters in the fountain: 35 coins!' },
  { kind: 'seed', key: 'daisy', text: 'A daisy seed bag was resting on the fountain rim.' },
  { kind: 'seed', key: 'poppy', text: 'A poppy seed bag was resting on the fountain rim.' },
  { kind: 'balm', text: 'The fountain gives you a jar of Bug Balm.' },
];
let last = null;   // [mx, my, zoom] remembered across visits

function Wildflower({ f, k, onPick }) {
  const a = useRef(new Animated.Value(0)).current, up = useRef(new Animated.Value(0)).current;
  const [gone, setGone] = useState(false);
  useEffect(() => {
    const loop = Animated.loop(Animated.sequence([1, -1, 0].map((toValue) => Animated.timing(a, { toValue, duration: 1300, easing: Easing.inOut(Easing.sin), useNativeDriver: true }))));
    loop.start();
    return () => loop.stop();
  }, []);
  const h = 28 * k, w = h * 0.8;
  const pick = () => {
    if (gone) return;
    setGone(true); playSfx(SFX.pop, 0.9);
    Animated.timing(up, { toValue: 1, duration: 650, easing: Easing.out(Easing.quad), useNativeDriver: true }).start(() => onPick(f));
  };
  return (
    <Pressable accessibilityLabel={`Pick a wild ${f.flower}`} onPress={pick} hitSlop={10} style={{ position: 'absolute', left: f.x * k - w / 2, top: f.y * k - h, width: w, height: h, zIndex: 12 }}>
      <Animated.Image source={SPRIGS[f.flower]} resizeMode="contain" style={{ width: w, height: h, opacity: up.interpolate({ inputRange: [0, 0.6, 1], outputRange: [1, 1, 0] }), transform: [
        { translateY: up.interpolate({ inputRange: [0, 1], outputRange: [0, -24 * k] }) },
        { rotate: a.interpolate({ inputRange: [-1, 1], outputRange: ['-4deg', '4deg'] }) }] }} />
    </Pressable>
  );
}

export default function MapScreen({ navigation }) {
  const { state, dispatch } = useGame();
  const [box, setBox] = useState({ w: 0, h: 0 });
  const [zoom, setZoom] = useState(() => last?.[2] ?? 1);
  const [hovered, setHovered] = useState(null);
  const [granny, setGranny] = useState(false), [goals, setGoals] = useState(false);
  const [well, setWell] = useState(null);
  const rootRef = useRef(null);
  const flag = useHerbalistFlag();

  const sw = box.w, sh = box.h;
  const minK = sw > 0 ? Math.max(sw / TOWN_W, sh / TOWN_H) : 1;
  const baseK = sw > 0 ? Math.max(sw / BASE_SEEN, sh / TOWN_H) : 1;
  const maxK = baseK * 1.65;
  const k = Math.max(minK, Math.min(maxK, baseK * zoom));

  const today = dayKey(Date.now());
  const picked = state.player.wild?.day === today ? state.player.wild.got : [];
  const canWish = state.player.wishDay !== today;

  // ── looking around & zooming ──
  const pan = useRef(new Animated.ValueXY({ x: 0, y: 0 })).current;
  const v = useRef({ x: 0, y: 0, sx: 0, sy: 0, minX: 0, minY: 0, k: 1, sw: 0, sh: 0, zoom: 1 }).current;
  v.k = k; v.sw = sw; v.sh = sh; v.zoom = zoom;
  v.minX = sw - TOWN_W * k; v.minY = sh - TOWN_H * k;

  const lim = (x, y, minX = v.minX, minY = v.minY) => [Math.min(0, Math.max(minX, x)), Math.min(0, Math.max(minY, y))];
  const put = (x, y) => {
    [v.x, v.y] = lim(x, y);
    pan.setValue({ x: v.x, y: v.y });
    if (v.sw > 0) last = [(v.sw / 2 - v.x) / v.k, (v.sh / 2 - v.y) / v.k, v.zoom];
  };

  // Keep the town focal point steady whenever screen size or zoom changes
  const inited = useRef(false);
  useEffect(() => {
    if (!sw) return undefined;
    const [mx, my] = last ?? [1050, 560];
    put(sw / 2 - mx * k, sh / 2 - my * k);
    inited.current = true;
    const id = pan.addListener((p) => {
      v.x = p.x; v.y = p.y;
      if (v.sw > 0) last = [(v.sw / 2 - p.x) / v.k, (v.sh / 2 - p.y) / v.k, v.zoom];
    });
    return () => pan.removeListener(id);
  }, [sw, sh, k]);

  // Smooth wheel / trackpad pinch zoom on web, keeping the town point under the cursor anchored
  useEffect(() => {
    if (Platform.OS !== 'web' || !rootRef.current) return undefined;
    const el = rootRef.current;
    const onWheel = (e) => {
      e.preventDefault();
      pan.stopAnimation();
      const factor = Math.exp(-e.deltaY * 0.0014);
      const nextZoom = Math.max(minK / baseK, Math.min(1.65, v.zoom * factor));
      const nextK = Math.max(minK, Math.min(maxK, baseK * nextZoom));
      if (Math.abs(nextK - v.k) < 1e-4) return;
      const rect = el.getBoundingClientRect();
      const cx = rect.width ? ((e.clientX - rect.left) / rect.width) * v.sw : v.sw / 2;
      const cy = rect.height ? ((e.clientY - rect.top) / rect.height) * v.sh : v.sh / 2;
      const tx = (cx - v.x) / v.k, ty = (cy - v.y) / v.k;
      const nMinX = v.sw - TOWN_W * nextK, nMinY = v.sh - TOWN_H * nextK;
      const [nx, ny] = lim(cx - tx * nextK, cy - ty * nextK, nMinX, nMinY);
      last = [(v.sw / 2 - nx) / nextK, (v.sh / 2 - ny) / nextK, nextZoom];
      setZoom(nextZoom);
    };
    el.addEventListener('wheel', onWheel, { passive: false });
    return () => el.removeEventListener('wheel', onWheel);
  }, [sw, sh, minK, baseK, maxK]);

  const pinchDist = useRef(null);
  const drag = useRef(PanResponder.create({
    onMoveShouldSetPanResponderCapture: (evt, g) => (evt.nativeEvent.touches?.length ?? 0) > 1 || Math.hypot(g.dx, g.dy) > 7,
    onPanResponderTerminationRequest: () => false,
    onPanResponderGrant: () => { pan.stopAnimation(); v.sx = v.x; v.sy = v.y; pinchDist.current = null; },
    onPanResponderMove: (evt, g) => {
      const touches = evt.nativeEvent.touches;
      if (touches && touches.length >= 2) {
        const d = Math.hypot(touches[0].pageX - touches[1].pageX, touches[0].pageY - touches[1].pageY);
        if (pinchDist.current && d > 8) {
          const nextZoom = Math.max(0.45, Math.min(1.65, v.zoom * (d / pinchDist.current)));
          setZoom(nextZoom);
        }
        pinchDist.current = d;
        return;
      }
      put(v.sx + g.dx, v.sy + g.dy);
    },
    onPanResponderRelease: (_, g) => {
      pinchDist.current = null;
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
  const bw = Math.max(195, 220 * k);

  return (
    <View ref={rootRef} style={styles.root} onLayout={(e) => setBox({ w: e.nativeEvent.layout.width, h: e.nativeEvent.layout.height })}>
      {sw > 0 && (
        <Animated.View {...drag.panHandlers} style={{ position: 'absolute', left: 0, top: 0, width: TOWN_W * k, height: TOWN_H * k, transform: pan.getTranslateTransform() }}>
          <Image source={MAP_BG} style={{ width: TOWN_W * k, height: TOWN_H * k }} resizeMode="stretch" draggable={false} />

          {wild.map((f) => <Wildflower key={f.spot} f={f} k={k} onPick={(q) => dispatch({ type: 'PICK_WILD', spot: q.spot, flower: q.flower })} />)}

          {/* the stone wishing fountain in the plaza: one wish a day */}
          <Pressable accessibilityLabel="Wishing fountain" onPress={wish} style={{ position: 'absolute', left: (WELL.x - WELL.w / 2) * k, top: (WELL.y - WELL.h) * k, width: WELL.w * k, height: WELL.h * k, zIndex: 11 }} />
          {canWish && !well && <Image pointerEvents="none" source={UI_IMAGES.goldcoins} resizeMode="contain" style={{ position: 'absolute', left: (WELL.x - 11) * k, top: (WELL.y - 76) * k, width: 22 * k, height: 22 * k, zIndex: 11 }} />}
          {well && <Bubble width={bw} text={well} style={{ left: WELL.x * k - bw * 0.78, top: (WELL.y - 60) * k - bw * 0.414, zIndex: 40 }} />}

          <GrannyWalker k={k} flag={flag} onOpen={() => setGranny(true)} />

          {/* Clickable buildings & buildable plot — clean, box-free art; whisper name appears only on hover */}
          {PLACES.map((p) => {
            const id = p.id || p.label;
            const on = hovered === id;
            return (
              <React.Fragment key={id}>
                <Pressable
                  accessibilityLabel={p.label}
                  onHoverIn={() => setHovered(id)}
                  onHoverOut={() => setHovered((h) => (h === id ? null : h))}
                  onPress={() => { playSfx(SFX.tap, 0.7); navigation.navigate(p.dest); }}
                  style={{ position: 'absolute', left: p.x0 * k, top: p.y0 * k, width: (p.x1 - p.x0) * k, height: (p.y1 - p.y0) * k, zIndex: 9 }}
                />
                {on && (
                  <View pointerEvents="none" style={{ position: 'absolute', left: (p.lx - 120) * k, top: (p.ly - 18) * k, width: 240 * k, alignItems: 'center', zIndex: 45 }}>
                    <Text style={[styles.whisper, { fontSize: Math.max(13, Math.round(18 * k)) }]}>{p.label}</Text>
                  </View>
                )}
              </React.Fragment>
            );
          })}
        </Animated.View>
      )}

      {got > 0 && wild.length > 0 && <Text pointerEvents="none" style={styles.count}>{`${wild.length} wildflower${wild.length > 1 ? 's' : ''} left to find today`}</Text>}
      <HerbalistMenu sw={sw} sh={sh} open={granny} setOpen={setGranny} />
      <CoinHUD beside />
      <ScreenHud sw={sw} sh={sh} onSettings={() => navigation.navigate('Settings')} onBook={() => navigation.navigate('FlowerBook')} />
      {sw > 0 && <GoalsButton onPress={() => setGoals(true)} style={{ position: 'absolute', right: (26 / 1376) * sw, top: (114 / 768) * sh, width: (88 / 1376) * sw, height: (88 / 768) * sh, zIndex: 30 }} />}
      {goals && <GoalsSheet onClose={() => setGoals(false)} />}
    </View>
  );
}

const styles = StyleSheet.create({
  root: { flex: 1, backgroundColor: '#2a2420', overflow: 'hidden' },
  whisper: { fontFamily: HEAD_FONT, color: '#fff6dc', textShadowColor: 'rgba(28,14,6,0.95)', textShadowRadius: 7, textShadowOffset: { width: 0, height: 2 }, letterSpacing: 0.5 },
  count: { position: 'absolute', bottom: 12, alignSelf: 'center', fontFamily: HEAD_FONT, fontSize: 15, color: '#fff6e0', textShadowColor: 'rgba(40,22,10,0.85)', textShadowRadius: 5, textShadowOffset: { width: 0, height: 1 } },
});
