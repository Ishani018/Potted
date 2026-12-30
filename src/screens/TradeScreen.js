import React, { useRef, useState } from 'react';
import { Animated, Easing, View, Image, Pressable, StyleSheet } from 'react-native';
import { MapTagButton } from '../components/MapTag';
import { TRADE_BG } from '../engine/assets';
import { SCALE_PARTS, SCALE_PIVOT, SCALE_HOOKS } from '../engine/tradeArt';
import { Plant, Hanging } from '../components/ShopDressing';
import ScreenHud from '../components/ScreenHud';

// The flower market stall. The coins weigh against your flowers: the empty pan opens the trading page.
// The stall is a picture; the plants and the scales stand in it as their own pictures, so each can be touched.
const W = 1366, H = 768;

// Plants for sale (places in the 1376x768 space Plant and Hanging use).
const SHELF_PLANTS = [
  { x: 372, y: 288, pot: 4, plant: 'daisy', stage: 3, w: 46 },
  { x: 604, y: 288, pot: 5, plant: 'poppy', stage: 3, w: 44 },
  { x: 776, y: 288, pot: 3, plant: 'peony', stage: 2, w: 44 },
  { x: 1006, y: 288, pot: 1, plant: 'hydrenga', stage: 3, w: 46 },
  { x: 346, y: 389, pot: 5, plant: 'peony', stage: 1, w: 42 },
  { x: 596, y: 389, pot: 4, plant: 'rose', stage: 2, w: 44 },
  { x: 786, y: 389, pot: 2, plant: 'daisy', stage: 2, w: 44 },
  { x: 1034, y: 389, pot: 4, plant: 'marigold', stage: 1, w: 42 },
];
const COUNTER_PLANTS = [
  { x: 262, y: 520, pot: 1, plant: 'hydrenga', stage: 3, w: 84 },
  { x: 1118, y: 520, pot: 4, plant: 'snapdragon', stage: 3, w: 84 },
  { x: 128, y: 618, pot: 6, plant: 'rose', stage: 3, w: 108 },
  { x: 1250, y: 618, pot: 2, plant: 'peony', stage: 3, w: 108 },
  { x: 292, y: 690, pot: 4, plant: 'daisy', stage: 3, w: 104 },
  { x: 1084, y: 690, pot: 5, plant: 'marigold', stage: 3, w: 104 },
];
const HANGING = [
  { x: 222, y: 92, plant: 'petunia', pot: 'basket', h: 190 },
  { x: 1154, y: 92, plant: 'petunia', pot: 'basket', h: 190 },
];
const TIP = 5; // degrees the beam leans at most

function Scales({ sw, sh, onOpen }) {
  const lean = useRef(new Animated.Value(0)).current;
  const k = sw / W, ky = sh / H;
  const [px, py] = [SCALE_PIVOT[0] * k, SCALE_PIVOT[1] * ky];
  // the coins drop, then the beam rocks until it is level again
  const rock = () => {
    lean.setValue(0);
    const to = (v, d) => Animated.timing(lean, { toValue: v, duration: d, easing: Easing.inOut(Easing.sin), useNativeDriver: true });
    Animated.sequence([to(1, 260), to(-0.6, 380), to(0.32, 360), to(-0.14, 320), to(0, 280)]).start();
  };
  const box = (n) => { const [x, y, w, h] = SCALE_PARTS[n].at; return { position: 'absolute', left: x * k, top: y * ky, width: w * k, height: h * ky }; };
  const deg = lean.interpolate({ inputRange: [-1, 1], outputRange: [`${TIP}deg`, `-${TIP}deg`] });
  const reach = (SCALE_HOOKS[1][0] - SCALE_PIVOT[0]) * k * Math.sin((TIP * Math.PI) / 180);
  const b = box('beam');
  const bx = px - (b.left + b.width / 2), by = py - (b.top + b.height / 2); // the pin, seen from the beam's middle
  const pan = (n, sg) => (
    <Pressable key={n} accessibilityLabel={n === 'left' ? 'Coins' : 'Trade flowers'} onPress={n === 'left' ? rock : onOpen} style={box(n)}>
      <Animated.Image source={SCALE_PARTS[n].src} resizeMode="stretch" style={{ width: '100%', height: '100%', transform: [{ translateY: Animated.multiply(lean, sg * reach) }] }} />
    </Pressable>
  );
  return (
    <>
      <Image source={SCALE_PARTS.stand.src} resizeMode="stretch" style={box('stand')} />
      <Animated.Image source={SCALE_PARTS.beam.src} resizeMode="stretch" style={[b, { transform: [{ translateX: bx }, { translateY: by }, { rotate: deg }, { translateX: -bx }, { translateY: -by }] }]} />
      {pan('left', 1)}
      {pan('right', -1)}
      <Pressable accessibilityLabel="Scales" onPress={rock} style={box('stand')} />
    </>
  );
}

export default function TradeScreen({ navigation }) {
  const [box, setBox] = useState({ w: 0, h: 0 });
  const sw = box.w, sh = box.h;
  const open = () => navigation.navigate('Trading');

  return (
    <View
      style={styles.root}
      onLayout={(e) => setBox({ w: e.nativeEvent.layout.width, h: e.nativeEvent.layout.height })}
    >
      <Image source={TRADE_BG} style={styles.bg} resizeMode="stretch" />
      {sw > 0 && (
        <>
          {HANGING.map((p, i) => <Hanging key={'h' + i} p={p} i={i} sw={sw} sh={sh} />)}
          {SHELF_PLANTS.map((p, i) => <Plant key={'s' + i} p={p} i={i} sw={sw} sh={sh} />)}
          {COUNTER_PLANTS.map((p, i) => <Plant key={'c' + i} p={p} i={i + 7} sw={sw} sh={sh} />)}
          <Scales sw={sw} sh={sh} onOpen={open} />
        </>
      )}

      <MapTagButton label="TRADE" x={919} y={398} box={box} onPress={open} />

      {/* Standard HUD: settings (left) and map (right) */}
      <ScreenHud
        sw={sw} sh={sh}
        onMap={() => navigation.navigate('Map')}
      />
    </View>
  );
}

const styles = StyleSheet.create({
  root: { flex: 1, backgroundColor: '#0a0800' },
  bg: { position: 'absolute', top: 0, left: 0, right: 0, bottom: 0, width: '100%', height: '100%' },
});
