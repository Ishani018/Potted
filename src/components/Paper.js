import React from 'react';
import { View, Image } from 'react-native';

// The one popup look: a cream sheet with a scalloped, pin-pricked edge and a soft shadow. No frame round it.
// Scallops are little tiles, as many as fit, so any size keeps round petals.
const T = require('../../assets/ui/scal_t.png'), B = require('../../assets/ui/scal_b.png');
const L = require('../../assets/ui/scal_l.png'), R = require('../../assets/ui/scal_r.png'), C = require('../../assets/ui/scal_c.png');
export const PAPER = '#fdf0d6';
export default function Paper({ w, h, size = 18, bleed = 0 }) {
  const r = size / 2, d = size * (12 / 18);               // how far a scallop reaches out, and a tile's depth
  const nx = Math.max(1, Math.round((w - size) / size)), ny = Math.max(1, Math.round((h - size) / size));
  const tw = (w - size) / nx, th = (h - size) / ny;
  const at = (left, top, width, height) => ({ position: 'absolute', left, top, width, height });
  return (
    <View pointerEvents="none" style={at(-bleed, -bleed, w, h)}>
      <View style={[at(3, 7, w - 6, h - 1), { backgroundColor: 'rgba(58,30,12,0.28)', borderRadius: size }]} />
      {[[0, 0], [w - size, 0], [0, h - size], [w - size, h - size]].map(([x, y], i) => <Image key={i} source={C} style={at(x, y, size, size)} resizeMode="stretch" />)}
      <View style={[at(r, r, w - size, h - size), { backgroundColor: PAPER }]} />
      {Array.from({ length: nx }, (_, i) => <React.Fragment key={'x' + i}><Image source={T} style={at(r + i * tw, 0, tw + 0.3, d)} resizeMode="stretch" /><Image source={B} style={at(r + i * tw, h - d, tw + 0.3, d)} resizeMode="stretch" /></React.Fragment>)}
      {Array.from({ length: ny }, (_, i) => <React.Fragment key={'y' + i}><Image source={L} style={at(0, r + i * th, d, th + 0.3)} resizeMode="stretch" /><Image source={R} style={at(w - d, r + i * th, d, th + 0.3)} resizeMode="stretch" /></React.Fragment>)}
    </View>
  );
}
