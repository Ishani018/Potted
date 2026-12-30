import React, { useEffect, useRef, useState } from 'react';
import { View, Text, Image, Pressable, Animated, StyleSheet } from 'react-native';
import Paper from './Paper';
import { UI } from '../engine/ui';
import { useBack } from '../engine/back';

// The game's pop-up: one sheet of paper with a title, over a dimmed room. Tap outside it to close.
export const HEAD = 'PottedSerif', INK = '#4a2a10', SOFT = '#7a5030';
export const T = ({ size = 15, color = INK, style, children, lines, body }) => <Text numberOfLines={lines} style={[{ fontFamily: body ? 'Nunito' : HEAD, fontSize: size, lineHeight: Math.round(size * 1.28), color }, style]}>{children}</Text>;
export const Hearts = ({ n, size = 16, of = 5, gap = 2 }) => (
  <View accessibilityLabel={`${n} of ${of} hearts`} style={{ flexDirection: 'row', gap }}>
    {Array.from({ length: of }, (_, i) => <Image key={i} source={UI[i < n ? 'heart' : 'heart_off'].src} style={{ width: size, height: size * 0.88 }} resizeMode="contain" />)}
  </View>
);
export const Coins = ({ n, size = 15, color = '#8a5a10', style }) => (
  <View style={[{ flexDirection: 'row', alignItems: 'center', gap: 3 }, style]}><Image source={UI.coin.src} style={{ width: size * 1.1, height: size * 1.1 }} resizeMode="contain" /><T size={size} color={color}>{n}</T></View>
);
export default function Sheet({ title, right, width = 460, onClose, children, z = 300 }) {
  useBack(true, onClose);
  const [size, setSize] = useState(null), pop = useRef(new Animated.Value(0)).current;
  useEffect(() => { Animated.spring(pop, { toValue: 1, friction: 7, tension: 120, useNativeDriver: true }).start(); }, []);
  return (
    <Pressable accessibilityLabel="Close" style={[s.dim, { zIndex: z }]} onPress={onClose}>
      <Animated.View style={{ maxWidth: '95%', maxHeight: '96%', width, transform: [{ scale: pop.interpolate({ inputRange: [0, 1], outputRange: [0.92, 1] }) }] }}>
        <Pressable onPress={() => {}} style={{ padding: 22, paddingTop: 18, cursor: 'auto' }} onLayout={(e) => setSize({ w: e.nativeEvent.layout.width, h: e.nativeEvent.layout.height })}>
          {size && <Paper w={size.w} h={size.h} />}
          <View style={s.top}>
            <T size={22} lines={1} style={{ flexShrink: 1 }}>{title}</T>
            <View style={{ flex: 1 }} />
            {right}
            <Pressable accessibilityLabel="Close" hitSlop={10} onPress={onClose}><Image source={UI.i_close.src} style={{ width: 32, height: 33 }} resizeMode="contain" /></Pressable>
          </View>
          {children}
        </Pressable>
      </Animated.View>
    </Pressable>
  );
}
const s = StyleSheet.create({
  dim: { ...StyleSheet.absoluteFillObject, backgroundColor: 'rgba(40,20,8,0.5)', alignItems: 'center', justifyContent: 'center', cursor: 'auto' },
  top: { flexDirection: 'row', alignItems: 'center', gap: 10, marginBottom: 8 },
});
