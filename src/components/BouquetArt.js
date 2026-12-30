import React from 'react';
import { View, Image } from 'react-native';
import { TRADE_IMAGES } from '../engine/assets';
import { WRAPS } from '../engine/benchArt';
import { TRADE_FLOWERS } from '../constants/gameData';

// A wrapped bouquet, built in layers: the paper and greenery behind, the very flowers you picked, then the paper folded over in front.
// flowers: up to three flower keys (null = an empty place). paper: 'plain' | 'layered' | 'fancy'. size = the height; it is 600:630.
// Listed in draw order: the middle flower stands in front of the other two.
const FAN = [
  { i: 0, x: 0.285, y: 0.30, rot: '-14deg' },
  { i: 2, x: 0.715, y: 0.30, rot: '14deg' },
  { i: 1, x: 0.5, y: 0.255, rot: '0deg' },
];

export default function BouquetArt({ flowers = [], size = 120, paper = 'plain', fancy }) {
  const wrap = WRAPS[fancy ? 'fancy' : paper] || WRAPS.plain;
  const h = size, w = size * 600 / 630, d = w * 0.35;
  const layer = { position: 'absolute', left: 0, top: 0, width: w, height: h };
  return (
    <View style={{ width: w, height: h }} pointerEvents="none">
      <Image source={wrap.back} style={layer} resizeMode="stretch" />
      {FAN.map((q) => {
        const f = TRADE_FLOWERS[flowers[q.i]];
        return f ? <Image key={q.i} source={TRADE_IMAGES[f.img]} resizeMode="contain" style={{ position: 'absolute', left: w * q.x - d / 2, top: h * q.y - d / 2, width: d, height: d, transform: [{ rotate: q.rot }] }} /> : null;
      })}
      <Image source={wrap.front} style={layer} resizeMode="stretch" />
    </View>
  );
}
