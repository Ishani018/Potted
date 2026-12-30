import React from 'react';
import { View } from 'react-native';
import { PET_ART } from '../engine/petFrames';
import PetRig from './PetRig';

// A living pet inside a w x h box, standing on the bottom edge.
// asleep: keep it asleep. pose: keep it in one pose. size: how tall it is when it sits (otherwise it is fitted to the box). roam: how far it may stroll.
export function petHeight(petKey, w, h) {
  const p = PET_ART[petKey];
  if (!p) return h;
  const f = Object.values(p.poses)[0][0];
  return Math.min((w * 1.1) / (f.a * f.r), (h * 1.05) / f.r);
}

export default function PetSprite({ petKey, w, h, flip, children, asleep, pose, size, still, shadow, roam, muddy }) {
  return (
    <View style={{ width: w, height: h }}>
      <PetRig petKey={petKey} x={w / 2} y={h} height={size ?? petHeight(petKey, w, h)} flip={flip} pose={pose ?? (asleep ? 'sleep' : undefined)} still={still} shadow={shadow} roam={roam} muddy={muddy} />
      {children}
    </View>
  );
}
