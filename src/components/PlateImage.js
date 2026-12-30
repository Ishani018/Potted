import React from 'react';
import { UI } from '../engine/ui';
import { View, Image } from 'react-native';

// The plump button, any width: its ends keep their shape and only the middle stretches.
export const TONES = { green: 'btn_green', cream: 'btn_cream', rose: 'btn_rose', wood: 'btn_wood' };
export const inkFor = (tone) => (tone === 'cream' ? '#4f3324' : '#fff6e6');
export default function PlateImage({ w, h, tone = 'cream', style }) {
  const a = UI[TONES[tone]], k = h / a.h, end = Math.min(Math.round(46 * k), w / 2), o = end / k;   // o: the end's width in picture units
  const mid = w - 2 * end + 2, mk = mid / Math.max(1, a.w - 2 * o);   // the middle runs 1px under both ends, so no joins show
  const part = (left, width, kx, from) => (
    <View key={from} style={{ position: 'absolute', left, top: 0, width, height: h, overflow: 'hidden' }}>
      <Image source={a.src} resizeMode="stretch" style={{ position: 'absolute', left: -from * kx, top: 0, width: a.w * kx, height: h }} />
    </View>
  );
  return (
    <View pointerEvents="none" style={[{ position: 'absolute', left: 0, top: 0, width: w, height: h }, style]}>
      {part(end - 1, mid, mk, o)}
      {part(0, end, k, 0)}
      {part(w - end, end, k, a.w - o)}
    </View>
  );
}
