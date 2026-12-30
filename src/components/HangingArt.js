import React from 'react';
import { View, Image } from 'react-native';
import { HPOT_META } from '../engine/assets';
import { hangingPlant } from '../engine/plants';
import LivePlant from './LivePlant';

// A hanging pot with its plant on top. `h` = the whole pot picture's height in screen pixels.
// The pot's own S-hook is cropped off (it looked stuck on top of the rod); the pot hangs from a thin iron wire with a small clip on
// the rod instead, like the painted hooks. `wire` = the wire's length in px (0 when the pot hangs straight from a painted hook).
// The plant sits on the soil line and spills over the rim; it is drawn to the same scale as the pot, so it simply grows.
// stage: 0 = bare pot with soil, 1-3 = growth. plantKey: a hanging plant's key (or null for an empty pot).
const PLANT_SCALE = 0.0047;            // screen pixels per picture pixel, for each pixel of the soil's width

export function hangingBox(pot, h) {
  const m = HPOT_META[pot] || HPOT_META.macrame;
  const s = h / m.h;
  return { w: Math.round(m.w * s), h: Math.round((m.h - m.cut) * s), hookX: m.cx * s };
}

export default function HangingArt({ pot = 'macrame', plantKey, stage = 0, h, wilting, wire = 0, seed = 0, watered, nudge, still }) {
  const m = HPOT_META[pot] || HPOT_META.macrame;
  const s = h / m.h, w = Math.round(m.w * s), cut = m.cut * s, vis = Math.round(h - cut);
  const pl = hangingPlant(plantKey, stage, wilting);
  const back = pl && pl.back;      // the leaves that stand behind the ropes
  let pw = 0, ph = 0, left = 0, top = 0, q = 0;
  if (pl) {
    q = m.sw * s * PLANT_SCALE;
    pw = pl.w * q; ph = pl.h * q;
    left = m.cx * s - pl.ax * q;
    top = m.cy * s - pl.ay * q - cut;
  }
  const cx = m.cx * s;
  return (
    <View style={{ width: Math.max(w, pw + Math.max(0, left)), height: vis}} pointerEvents="none">
      {back && <LivePlant pic={back} left={m.cx * s - back.ax * q} top={m.cy * s - back.ay * q - cut} width={back.w * q} height={back.h * q} hanging seed={seed} nudge={nudge} still={still} />}
      <View style={{ position: 'absolute', left: 0, top: 0, width: w, height: vis, overflow: 'hidden' }}>
        <Image source={m.src} style={{ position: 'absolute', left: 0, top: -cut, width: w, height: h }} resizeMode="stretch" />
      </View>
      {wire > 0 && (
        <>
          <View style={{ position: 'absolute', left: cx - 1.5, top: -wire, width: 3, height: wire + 3, backgroundColor: '#2b2118', borderRadius: 1 }} />
          <View style={{ position: 'absolute', left: cx - 4, top: -wire - 3, width: 8, height: 7, backgroundColor: '#3a2d20', borderRadius: 2, borderWidth: 1, borderColor: '#1c140d' }} />
        </>
      )}
      {pl && <LivePlant pic={pl} left={left} top={top} width={pw} height={ph} hanging seed={seed} watered={watered} nudge={nudge} still={still} />}
    </View>
  );
}
