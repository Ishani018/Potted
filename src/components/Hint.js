import React, { useEffect, useRef, useState } from 'react';
import { View, Animated, Easing, StyleSheet } from 'react-native';
import { useGame } from '../context/GameContext';
import { nextHint } from '../engine/hints';
import { formatDuration } from '../constants/gameData';
import { T } from './Sheet';

// What to do next, in one line, with a soft ring of light on the thing to touch.
const SAY = {
  garden: { pot: 'Drag this pot up onto the bench', seed: 'Tap the pot to plant a seed', sow: null, water: 'Drag the can over your plant and hold it there', pick: 'In full bloom! Tap it', deliver: null },
};
export function Ring({ x, y, r }) {
  const a = useRef(new Animated.Value(0)).current;
  useEffect(() => {
    const go = (v) => Animated.timing(a, { toValue: v, duration: 1400, easing: Easing.inOut(Easing.sin), useNativeDriver: true });
    const loop = Animated.loop(Animated.sequence([go(1), go(0)])); loop.start(); return () => loop.stop();
  }, []);
  return <Animated.View pointerEvents="none" style={{ position: 'absolute', left: x - r, top: y - r, width: r * 2, height: r * 2, borderRadius: r, borderWidth: 2, borderColor: 'rgba(255,232,160,0.75)', zIndex: 118, opacity: a.interpolate({ inputRange: [0, 1], outputRange: [0.25, 0.7] }), transform: [{ scale: a.interpolate({ inputRange: [0, 1], outputRange: [0.96, 1.04] }) }] }} />;
}
// spots: for each step, where the ring goes, { x, y, r } (or a function of the plant's slot). ring / line: which of the two to draw, when they live in different layers.
export default function Hint({ screen, spots = {}, ring = true, line = true, top = 52, bottom }) {
  const { state } = useGame();
  const [, beat] = useState(0);
  const h = nextHint(state), on = !!h;
  useEffect(() => { if (!on) return undefined; const t = setInterval(() => beat((n) => n + 1), 1000); return () => clearInterval(t); }, [on]);
  if (!h || state.notices?.[0]?.kind) return null;          // a notice with buttons comes first
  const at = typeof spots[h.id] === 'function' ? spots[h.id](h.slot) : spots[h.id];
  const text = h.id === 'wait' ? (screen === 'garden' ? `It’s growing! Thirsty again in ${formatDuration(h.ms)}` : null) : SAY[screen]?.[h.id];
  return (
    <>
      {ring && at && <Ring {...at} />}
      {line && !!text && (at || h.id === 'wait') && <View pointerEvents="none" style={[s.wrap, bottom != null ? { bottom } : { top }]}><View style={s.note}><T size={15}>{text}</T></View></View>}
    </>
  );
}
const s = StyleSheet.create({
  wrap: { position: 'absolute', left: 0, right: 0, alignItems: 'center', zIndex: 119 },
  note: { backgroundColor: '#fdf0d6', borderRadius: 16, paddingHorizontal: 14, paddingVertical: 6 },
});
