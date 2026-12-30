import React from 'react';
import { Image } from 'react-native';
import { View } from './Frame';
import { UI } from '../engine/ui';

// The row of supplies along the bottom of a garden room: the bag, then the pots you can drag out, then the remedies.
// Every tile is the same size on the same line (1376x768 base), the same round button as every other one.
const W = 1376, H = 768;
const ROW = { x0: 62, y: 708, size: 88, pitch: 98 };

export function supplySlot(i, sw, sh) {
  return { cx: ((ROW.x0 + i * ROW.pitch) / W) * sw, cy: (ROW.y / H) * sh, size: Math.min((ROW.size / W) * sw, (ROW.size / H) * sh) };
}

export default function SupplyTile({ slot, sw, sh, source, aspect = 1 }) {
  const t = supplySlot(slot, sw, sh);
  const pic = t.size * 0.56;
  return (
    <View pointerEvents="none" style={{ position: 'absolute', left: t.cx - t.size / 2, top: t.cy - t.size / 2, width: t.size, height: t.size * 1.033, zIndex: 29, alignItems: 'center' }}>
      <Image source={UI.i_blank.src} resizeMode="stretch" style={{ position: 'absolute', left: 0, top: 0, width: t.size, height: t.size * 1.033 }} />
      <View style={{ height: t.size, justifyContent: 'center' }}><Image source={source} resizeMode="contain" style={{ width: pic, height: pic * aspect }} /></View>
    </View>
  );
}
