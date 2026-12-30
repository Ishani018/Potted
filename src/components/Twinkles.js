import React, { useEffect, useRef } from 'react';
import { Animated, Easing, View } from 'react-native';

// Little lights that wink over a plant in full bloom: it is ready to pick.
const AT = [[0.22, 0.24, 1, 0], [0.8, 0.16, 0.85, 0.3], [0.56, 0.46, 0.75, 0.6]];
// a four-pointed star: long thin points, drawn from triangles, with a warm edge so it shows on white petals too
const point = (d, c, k) => ({ position: 'absolute', left: d / 2 - d * 0.13 * k, top: d / 2 - d * 0.5 * k, width: 0, height: 0, borderLeftWidth: d * 0.13 * k, borderRightWidth: d * 0.13 * k, borderBottomWidth: d * 0.5 * k, borderLeftColor: 'transparent', borderRightColor: 'transparent', borderBottomColor: c });
const Star4 = ({ d }) => [['#e09a1c', 1], ['#fff8d2', 0.68]].map(([c, k]) => (
  <View key={c} style={{ position: 'absolute', width: d, height: d }}>
    {[0, 90, 180, 270].map((r) => <View key={r} style={{ position: 'absolute', width: d, height: d, transform: [{ rotate: `${r}deg` }] }}><View style={point(d, c, k)} /></View>)}
    <View style={{ position: 'absolute', left: d / 2 - d * 0.13 * k, top: d / 2 - d * 0.13 * k, width: d * 0.26 * k, height: d * 0.26 * k, backgroundColor: c, transform: [{ rotate: '45deg' }] }} />
  </View>
));

export default function Twinkles({ x = 0, y = 0, w, h, size, seed = 0 }) {
  const a = useRef(new Animated.Value(0)).current;
  useEffect(() => { const l = Animated.loop(Animated.timing(a, { toValue: 1, duration: 3400 + (Math.abs(seed * 997) % 900), easing: Easing.linear, useNativeDriver: true })); l.start(); return () => l.stop(); }, []);
  return (
    <View pointerEvents="none" style={{ position: 'absolute', left: x, top: y, width: w, height: h, zIndex: 9 }}>
      {AT.map(([px, py, k, t], i) => {
        const d = size * k, ray = <Star4 d={d} />, show = { inputRange: [0, t + 0.001, t + 0.12, t + 0.24, t + 0.39, 1], outputRange: [0, 0, 1, 1, 0, 0] };
        return (
          <Animated.View key={i} style={{ position: 'absolute', left: px * w - d / 2, top: py * h - d / 2, width: d, height: d, opacity: a.interpolate(show), transform: [{ scale: a.interpolate({ ...show, outputRange: [0.4, 0.4, 1.1, 1, 0.5, 0.4] }) }] }}>
            <View style={{ position: 'absolute', left: d * 0.2, top: d * 0.2, width: d * 0.6, height: d * 0.6, borderRadius: d, backgroundColor: '#ffd35c', opacity: 0.45 }} />
            {ray}
          </Animated.View>
        );
      })}
    </View>
  );
}
