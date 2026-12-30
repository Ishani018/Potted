import React, { useEffect, useRef, useState } from 'react';
import { View, Image, ScrollView, Pressable, Animated, Easing, StyleSheet } from 'react-native';
import { stagePan } from '../engine/stage';
import { COLOURS } from '../engine/decor';
import { UI } from '../engine/ui';
import PottedArt from './PottedArt';
import HangingArt from './HangingArt';
import { T, Coins } from './Sheet';

// The strip along the bottom while you decorate: your tools, then everything you have to put out. Whatever is lit up is in your hand.
export const BAR = 74;
const TOOL = { hand: require('../../assets/ui/t_hammer.webp'), brush: require('../../assets/ui/t_brush.webp'), roll: require('../../assets/ui/t_roller.webp') };
export const TOOL_PIC = TOOL;
const SIZE = 54;

export function PiecePic({ def, h = 46 }) {
  if (def.plant) return <PottedArt pot={4} plantKey={def.plantKey} stage={3} potW={h * 0.4} still />;
  if (def.hang) return <HangingArt pot="macrame" plantKey={def.plantKey} stage={3} h={h * 0.95} still />;
  return <Image source={def.views ? def.views[def.kind === 'wall' ? 0 : 1 % def.views.length][0] : def.img} resizeMode="contain" style={{ width: h * 1.18, height: h }} />;
}

// Tap a slot to hold the thing, or pull it straight up into the room.
export function Slot({ loose, on, label, onHold, onPull, onPullMove, onPullEnd, children, count, style }) {
  const live = useRef({}); live.current = { onHold, onPull, onPullMove, onPullEnd, loose };
  const pulled = useRef(false), [down, setDown] = useState(false);
  // The slot takes the finger at once, so even a quick flick picks the thing up. A sideways drag is left to the strip while there is more to scroll to (loose = there is not).
  const pan = useRef(stagePan({
    onStartShouldSetPanResponder: () => true,
    onPanResponderTerminationRequest: () => !pulled.current && !live.current.loose,
    onPanResponderGrant: () => { pulled.current = false; setDown(true); },
    onPanResponderMove: (_, g) => {
      const l = live.current;
      if (!pulled.current && l.onPull && ((g.dy < -6 && -g.dy > Math.abs(g.dx) * 0.35) || g.dy < -26 || (l.loose && Math.hypot(g.dx, g.dy) > 10))) { pulled.current = true; setDown(false); l.onPull(); }
      if (pulled.current) live.current.onPullMove(g.moveX, g.moveY);
    },
    onPanResponderRelease: (_, g) => {
      setDown(false);
      if (pulled.current) live.current.onPullEnd(g.moveX, g.moveY);
      else if (Math.hypot(g.dx, g.dy) < 9) live.current.onHold();
      pulled.current = false;
    },
    onPanResponderTerminate: () => { setDown(false); if (pulled.current) live.current.onPullEnd(null); pulled.current = false; },
  })).current;
  return (
    <View {...pan.panHandlers} accessible accessibilityRole="button" accessibilityLabel={label} onAccessibilityTap={onHold} style={[s.slot, on && s.on, { cursor: 'grab', transform: [{ scale: down ? 0.93 : 1 }] }, style]}>
      {children}
      {count > 1 && <View style={s.count}><T size={11.5} color="#fff6e0">{count}</T></View>}
    </View>
  );
}

export default function BuildBar({ tool, setTool, have, pull, onShop, coins, brushC, rollQ }) {
  const [wide, setWide] = useState([0, 0]), loose = wide[1] <= wide[0] + 2;
  return (
    <View style={s.bar}>
      <Slot label="Move things" on={tool.t === 'hand'} onHold={() => setTool({ t: 'hand' })}><Image source={TOOL.hand} style={s.tool} resizeMode="contain" /></Slot>
      <Slot label="Paint brush" on={tool.t === 'brush'} onHold={() => setTool({ t: 'brush', c: brushC })}>
        <Image source={TOOL.brush} style={s.tool} resizeMode="contain" /><View style={[s.blob, { backgroundColor: COLOURS.find((c) => c.id === (tool.c ?? brushC))?.dot }]} />
      </Slot>
      <Slot label="Wallpaper roller" on={tool.t === 'roll'} onHold={() => setTool({ t: 'roll', q: rollQ })}><Image source={TOOL.roll} style={s.tool} resizeMode="contain" /></Slot>
      <View style={s.gap} />
      <ScrollView horizontal showsHorizontalScrollIndicator={false} onLayout={(e) => { const w = e.nativeEvent.layout.width; setWide((q) => [w, q[1]]); }} onContentSizeChange={(w) => setWide((q) => [q[0], w])} style={{ flex: 1 }} contentContainerStyle={{ gap: 6, alignItems: 'center', paddingRight: 8 }}>
        {have.map(({ def, n }) => (
          <Slot key={def.key} loose={loose} label={def.key} count={n} on={tool.t === 'put' && tool.key === def.key} onHold={() => setTool({ t: 'put', key: def.key })} {...pull(def.key)}><PiecePic def={def} h={40} /></Slot>
        ))}
        {have.length === 0 && <T size={14} color="#7a5030" style={{ marginLeft: 6 }}>Things you put away wait here. The shop has more.</T>}
      </ScrollView>
      <View style={s.gap} />
      <Pressable accessibilityLabel="Furniture shop" onPress={onShop} style={({ pressed }) => [s.shop, { transform: [{ scale: pressed ? 0.94 : 1 }] }]}>
        <Image source={UI.i_cart.src} style={{ width: 32, height: 34 }} resizeMode="contain" /><View><T size={15}>Shop</T><Coins n={coins} size={13} /></View>
      </Pressable>
    </View>
  );
}

// A little dust when something lands.
export function Puff({ x, y, w }) {
  const a = useRef(new Animated.Value(0)).current;
  useEffect(() => { Animated.timing(a, { toValue: 1, duration: 520, easing: Easing.out(Easing.quad), useNativeDriver: true }).start(); }, []);
  return [-1, -0.55, 0.5, 1].map((k, i) => {
    const d = i % 2 ? 13 : 18;
    return <Animated.View key={k} pointerEvents="none" style={{ position: 'absolute', left: x + k * w * 0.5 - d / 2, top: y - d / 2, width: d, height: d, borderRadius: d / 2, backgroundColor: '#fff3da', zIndex: 129,
      opacity: a.interpolate({ inputRange: [0, 0.25, 1], outputRange: [0.85, 0.7, 0] }), transform: [{ translateX: a.interpolate({ inputRange: [0, 1], outputRange: [0, k * 20] }) }, { translateY: a.interpolate({ inputRange: [0, 1], outputRange: [0, -9] }) }, { scale: a.interpolate({ inputRange: [0, 1], outputRange: [0.4, 1.3] }) }] }} />;
  });
}

const s = StyleSheet.create({
  bar: { position: 'absolute', left: 0, right: 0, bottom: 0, height: BAR, flexDirection: 'row', alignItems: 'center', gap: 6, paddingHorizontal: 12, backgroundColor: '#fdf0d6', borderTopLeftRadius: 20, borderTopRightRadius: 20, zIndex: 42, shadowColor: '#3a1e0c', shadowOpacity: 0.35, shadowRadius: 10, shadowOffset: { width: 0, height: -2 }, elevation: 12 },
  slot: { width: SIZE, height: SIZE, borderRadius: 14, backgroundColor: '#f3deb6', borderWidth: 2.5, borderColor: 'transparent', alignItems: 'center', justifyContent: 'center' },
  on: { backgroundColor: '#fffaf0', borderColor: '#7f9f6b' },
  tool: { width: 38, height: 40 },
  blob: { position: 'absolute', right: 5, bottom: 5, width: 14, height: 14, borderRadius: 7, borderWidth: 1.5, borderColor: '#4a2a10' },
  count: { position: 'absolute', right: -3, bottom: -3, minWidth: 18, height: 18, borderRadius: 9, backgroundColor: '#6e4a2c', alignItems: 'center', justifyContent: 'center', paddingHorizontal: 4 },
  gap: { width: 2, height: 40, borderRadius: 1, backgroundColor: '#ead2a4', marginHorizontal: 3 },
  shop: { flexDirection: 'row', alignItems: 'center', gap: 6, height: SIZE, paddingHorizontal: 8 },
});
