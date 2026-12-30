import React from 'react';
import { View } from 'react-native';

// Quiet dark edges beside the game on extra-wide phones (and above and below it on tablets). They also keep the buttons clear
// of the camera cut-out.
const BANDS = ['#24150c', '#24150c', '#24150c', '#24150c', '#24150c', '#24150c', '#24150c', '#160c06'];
export default function SideFrames({ w, h }) {
  if (w < 1 && h < 1) return null;
  const flat = w >= 1, n = flat ? w : h;
  const post = (end) => (
    <View key={end} pointerEvents="none" style={{ position: 'absolute', flexDirection: flat ? 'row' : 'column', ...(flat ? { top: 0, bottom: 0, width: n, [end ? 'right' : 'left']: 0 } : { left: 0, right: 0, height: n, [end ? 'bottom' : 'top']: 0 }) }}>
      {(end ? [...BANDS].reverse() : BANDS).map((c, i) => <View key={i} style={{ flex: end ? (i === 0 || i === 1 ? 0.35 : 1) : (i > 5 ? 0.35 : 1), backgroundColor: c }} />)}
    </View>
  );
  return <>{post(0)}{post(1)}</>;
}
