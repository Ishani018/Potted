import React from 'react';
import { View, Image } from 'react-native';
import { PPOT_META } from '../engine/assets';
import { shelfPlant } from '../engine/plants';
import LivePlant from './LivePlant';

const SHADOW = require('../../assets/ui/shadow.png');

// A shelf pot with its plant growing out of the soil. potW = the pot picture's width in screen pixels.
// stage 0 = bare pot with soil, 1-3 = growth. Every plant is drawn to the same scale as the pot, so it simply grows.
const PLANT_SCALE = 0.0044;            // screen pixels per picture pixel, for each pixel of the soil's width
const SINK = 3;                        // how far (in pot picture pixels) the feet stand below the soil's centre

export function pottedLayout(pot, plantKey, stage, potW, wilting) {
  const m = PPOT_META[pot] || PPOT_META[4];
  const s = potW / m.w, potH = Math.round(m.h * s);
  const pl = shelfPlant(plantKey, stage, wilting);
  let pw = 0, ph = 0, plLeft = 0, plTop = 0;
  if (pl) {
    const q = m.sw * s * PLANT_SCALE;
    pw = pl.w * q; ph = pl.h * q;
    plLeft = m.cx * s - pl.ax * q;
    plTop = (m.cy + SINK) * s - pl.ay * q;
  }
  // bounding box of pot + plant, so the whole thing can be tapped
  const left = Math.min(0, plLeft), top = Math.min(0, plTop);
  const right = Math.max(potW, plLeft + pw), bottom = potH;
  return { m, s, potH, pl, pw, ph, plLeft, plTop, boxLeft: left, boxTop: top, boxW: Math.round(right - left), boxH: Math.round(bottom - top), anchorX: m.cx * s - left, anchorBottom: bottom - top };
}

export default function PottedArt({ pot = 4, plantKey, stage = 0, potW, wilting, layout, seed = 0, watered, nudge, still, shadow = true }) {
  const L = layout || pottedLayout(pot, plantKey, stage, potW, wilting);
  const x = -L.boxLeft, y = -L.boxTop, h = Math.max(3, potW * 0.13);
  return (
    <View style={{ width: L.boxW, height: L.boxH }} pointerEvents="none">
      {shadow && (
        /* one soft shadow, darkest right under the foot, reaching a little to the right, away from the window light */
        <Image source={SHADOW} resizeMode="stretch" style={{ position: 'absolute', left: x - potW * 0.06, top: y + L.potH - h * 0.95, width: potW * 1.24, height: h * 1.7 }} />
      )}
      <Image source={L.m.src} style={{ position: 'absolute', left: x, top: y, width: potW, height: L.potH }} resizeMode="stretch" />
      {L.pl && <LivePlant pic={L.pl} left={L.plLeft + x} top={L.plTop + y} width={L.pw} height={L.ph} seed={seed} watered={watered} nudge={nudge} still={still} />}
    </View>
  );
}
