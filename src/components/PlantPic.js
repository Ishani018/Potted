import React from 'react';
import { View } from 'react-native';
import PottedArt, { pottedLayout } from './PottedArt';
import HangingArt, { hangingBox } from './HangingArt';
import { HANGING_PLANT_ART, hangingPlant } from '../engine/plants';
import { HPOT_META } from '../engine/assets';

// A plant in its pot at one growth stage, scaled to fit a box. Used on the book's pages.
// Every stage of one plant keeps the same scale (measured on the biggest one), so you can see it grow.
export default function PlantPic({ plantKey, stage = 0, w, h, wilting, pot }) {
  if (HANGING_PLANT_ART[plantKey]) {
    const p = pot || 'terracotta', m = HPOT_META[p], full = hangingPlant(plantKey, 3);
    const q = m.sw * 0.0047, wide = Math.max(m.w, full.w * q), tall = Math.max(m.h - m.cut, m.cy - m.cut + (full.h - full.ay) * q);
    const k = Math.min(w / wide, h / tall), box = hangingBox(p, m.h * k);
    return <View style={{ width: w, height: h }}><View style={{ position: 'absolute', left: w / 2 - box.hookX, top: (h - tall * k) / 2 }}><HangingArt pot={p} plantKey={plantKey} stage={stage} h={m.h * k} wilting={wilting} still /></View></View>;
  }
  const p = pot || 4, big = pottedLayout(p, plantKey, 3, 100), k = Math.min(w / big.boxW, h / big.boxH);
  const potW = 100 * k, L = pottedLayout(p, plantKey, stage, potW, wilting);
  return <View style={{ width: w, height: h }}><View style={{ position: 'absolute', left: w / 2 - L.anchorX, top: h - L.boxH }}><PottedArt layout={L} potW={potW} still shadow={false} /></View></View>;
}
