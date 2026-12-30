import React, { useEffect, useMemo, useRef } from 'react';
import { Animated, Easing, StyleSheet, View } from 'react-native';

// Water leaving the rose of a watering can: thin jets that arc to the left and fall, breaking into drops, each landing with a tiny splash and a ring.
// Placed with its top left corner at the rose. `reach` = how far left the water travels, `fall` = how far down, `u` = one drop's width.
// Everything runs off one clock that goes round and round, each drop a little behind the one before, so they can never bunch up.
const JETS = 5, PER_JET = 5, TIME = 640;
const N = 14, E = 0.0005;

// a value that follows f(s), s = 0 to 1, starting `late` of the way round the clock
function follow(clock, late, f) {
  const at = new Set([0, 1, late, Math.max(0, late - E)]);
  for (let i = 1; i < N; i++) at.add((i / N + late) % 1);
  const xs = [...at].sort((a, b) => a - b).filter((x, i, l) => i === 0 || x - l[i - 1] > E / 4);
  const s = (x) => (x >= late ? x - late : x - late + 1);
  return clock.interpolate({ inputRange: xs, outputRange: xs.map((x) => f(x === 1 && late === 0 ? 1 : s(x))) });
}
const fade = (s, a, b, top = 1) => Math.max(0, Math.min(1, s / a, (1 - s) / b)) * top;

function Drop({ clock, jet, n, reach, fall, u }) {
  const size = u * (0.8 + ((jet * 3 + n) % 4) * 0.13);
  const style = useMemo(() => {
    const late = (n / PER_JET + jet * 0.137) % 1;
    const far = reach * (0.72 + jet * 0.14), y0 = (jet - 2) * u * 0.75;            // the upper jets carry further
    return {
      opacity: follow(clock, late, (s) => fade(s, 0.05, 0.05, 0.95)),
      transform: [
        { translateX: follow(clock, late, (s) => -far * s) },
        { translateY: follow(clock, late, (s) => y0 + fall * (0.14 * s + 0.86 * s * s)) },   // thrown sideways, pulled down faster and faster
        { rotate: follow(clock, late, (s) => `${((Math.atan2(fall * (0.14 + 1.72 * s), -far) * 180) / Math.PI - 90).toFixed(2)}deg`) },
        { scaleY: follow(clock, late, (s) => 0.7 + s * 0.7) },
      ],
    };
  }, [clock, jet, n, reach, fall, u]);
  return (
    <Animated.View style={[{ position: 'absolute', left: -size / 2, top: -size, width: size, height: size * 2, borderRadius: size * 0.55, backgroundColor: '#a4daef', borderWidth: Math.max(0.8, u * 0.16), borderColor: '#3f84a6' }, style]}>
      <View style={{ position: 'absolute', left: size * 0.12, top: size * 0.45, width: size * 0.24, height: size * 0.75, borderRadius: size, backgroundColor: '#ffffff', opacity: 0.9 }} />
    </Animated.View>
  );
}

// where a jet lands: a ring that opens and fades, and two beads that hop up from it
function Splash({ clock, jet, reach, fall, u }) {
  const x = -reach * (0.72 + jet * 0.14), y = fall + (jet - 2) * u * 0.75, r = u * 1.9;
  const st = useMemo(() => {
    const late = (jet * 0.31) % 1, shown = follow(clock, late, (s) => fade(s, 0.04, 0.5, 0.9));
    const hop = (dir, h) => ({ opacity: shown, transform: [{ translateX: follow(clock, late, (s) => dir * u * 2.6 * s) }, { translateY: follow(clock, late, (s) => -h * 4 * s * (1 - s)) }] });
    return { ring: { opacity: shown, transform: [{ scale: follow(clock, late, (s) => 0.25 + s) }] }, a: hop(-1, u * 2.2), b: hop(1, u * 1.7) };
  }, [clock, jet, reach, fall, u]);
  const bead = { position: 'absolute', left: x - u * 0.32, top: y - u * 0.32, width: u * 0.64, height: u * 0.64, borderRadius: u, backgroundColor: '#c6eaf6', borderWidth: Math.max(0.7, u * 0.12), borderColor: '#3f84a6' };
  return (
    <>
      <Animated.View style={[{ position: 'absolute', left: x - r, top: y - r * 0.32, width: r * 2, height: r * 0.64, borderRadius: r, borderWidth: Math.max(1, u * 0.18), borderColor: '#d3f0f9' }, st.ring]} />
      <Animated.View style={[bead, st.a]} /><Animated.View style={[bead, st.b]} />
    </>
  );
}

export default function WaterStream({ left, top, reach, fall, u }) {
  const clock = useRef(new Animated.Value(0)).current;
  const show = useRef(new Animated.Value(0)).current;
  useEffect(() => {
    const loop = Animated.loop(Animated.timing(clock, { toValue: 1, duration: TIME, easing: Easing.linear, useNativeDriver: true }));
    loop.start();
    Animated.timing(show, { toValue: 1, duration: 160, delay: 110, useNativeDriver: true }).start();   // the can tips first, then it runs
    return () => loop.stop();
  }, []);
  const jets = Array.from({ length: JETS }, (_, i) => i);
  return (
    <Animated.View pointerEvents="none" style={[styles.at, { left, top, opacity: show }]}>
      {jets.map((j) => <Splash key={'s' + j} clock={clock} jet={j} reach={reach} fall={fall} u={u} />)}
      {jets.map((j) => Array.from({ length: PER_JET }, (_, n) => <Drop key={`${j}_${n}`} clock={clock} jet={j} n={n} reach={reach} fall={fall} u={u} />))}
    </Animated.View>
  );
}
const styles = StyleSheet.create({ at: { position: 'absolute', width: 1, height: 1, overflow: 'visible' } });
