import React, { useRef, useState } from 'react';
import { Animated, Easing, Image, Pressable, View } from 'react-native';
import { COUNTER_THINGS } from '../engine/counterArt';
import PottedArt, { pottedLayout } from './PottedArt';
import HangingArt, { hangingBox } from './HangingArt';

// Everything loose in the florist shop: the plants for sale behind the counter and the things lying on it.
// Each is its own picture standing in the room, so each one can be touched. Places are in the 1376x768 picture.
const W = 1376, H = 768;
// where the pot's foot stands, which pot and plant, and the pot's width (smaller further back)
const PLANTS = [
  { x: 246, y: 283, pot: 4, plant: 'daisy', stage: 3, w: 46 },
  { x: 338, y: 283, pot: 6, plant: 'peony', stage: 3, w: 46 },
  { x: 430, y: 283, pot: 2, plant: 'snapdragon', stage: 3, w: 46 },
  { x: 520, y: 283, pot: 5, plant: 'marigold', stage: 3, w: 46 },
  { x: 1117, y: 281, pot: 3, plant: 'marigold', stage: 2, w: 42 },
  { x: 1192, y: 281, pot: 1, plant: 'hydrenga', stage: 2, w: 42 },
  { x: 1117, y: 171, pot: 5, plant: 'poppy', stage: 2, w: 42 },
  { x: 1192, y: 171, pot: 4, plant: 'rose', stage: 2, w: 42 },
];
const HANGING = [{ x: 152, y: 22, plant: 'jasmine', pot: 'macrame', h: 150 }];

export function Plant({ p, i, sw, sh }) {
  const [nudge, setNudge] = useState(0);
  const L = pottedLayout(p.pot, p.plant, p.stage, (p.w / W) * sw);
  return (
    <Pressable onPress={() => setNudge((n) => n + 1)} style={{ position: 'absolute', left: (p.x / W) * sw - L.anchorX, top: (p.y / H) * sh - L.anchorBottom, width: L.boxW, height: L.boxH }}>
      <PottedArt pot={p.pot} layout={L} potW={(p.w / W) * sw} seed={i * 1.7} nudge={nudge} />
    </Pressable>
  );
}

export function Hanging({ p, i, sw, sh }) {
  const [nudge, setNudge] = useState(0);
  const h = (p.h / H) * sh, b = hangingBox(p.pot, h);
  return (
    <Pressable onPress={() => setNudge((n) => n + 1)} style={{ position: 'absolute', left: (p.x / W) * sw - b.hookX, top: (p.y / H) * sh, width: b.w, height: b.h }}>
      <HangingArt pot={p.pot} plantKey={p.plant} stage={3} h={h} wire={(p.y / H) * sh} seed={i * 2.1 + 1} nudge={nudge} />
    </Pressable>
  );
}

// A thing on the counter: a tap makes it hop and rock on its foot.
export function CounterThing({ name, sw, sh, onPress, style }) {
  const t = COUNTER_THINGS[name];
  const a = useRef(new Animated.Value(0)).current;
  const poke = () => {
    a.setValue(0);
    Animated.timing(a, { toValue: 1, duration: 460, easing: Easing.out(Easing.quad), useNativeDriver: true }).start();
    if (onPress) onPress();
  };
  const h = (t.h / H) * sh;
  return (
    <Pressable onPress={poke} accessibilityLabel={name} style={[{ position: 'absolute', left: (t.x / W) * sw, top: (t.y / H) * sh, width: (t.w / W) * sw, height: h }, style]}>
      <Animated.Image source={t.src} resizeMode="stretch" style={{ width: '100%', height: '100%', transform: [
        { translateY: a.interpolate({ inputRange: [0, 0.3, 0.6, 0.8, 1], outputRange: [0, -h * 0.035, 0, -h * 0.01, 0] }) },
        { rotate: a.interpolate({ inputRange: [0, 0.2, 0.45, 0.7, 1], outputRange: ['0deg', '-1.6deg', '1.3deg', '-0.6deg', '0deg'] }) },
      ] }} />
    </Pressable>
  );
}

export default function ShopDressing({ sw, sh }) {
  return (
    <View style={{ position: 'absolute', left: 0, top: 0, width: sw, height: sh }} pointerEvents="box-none">
      {HANGING.map((p, i) => <Hanging key={i} p={p} i={i} sw={sw} sh={sh} />)}
      {PLANTS.map((p, i) => <Plant key={i} p={p} i={i} sw={sw} sh={sh} />)}
    </View>
  );
}
