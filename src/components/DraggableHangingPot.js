import React, { useRef, useState } from 'react';
import { View } from 'react-native';
import { stagePan } from '../engine/stage';
import { hangOn } from '../engine/snapPoints';
import HangingArt, { hangingBox } from './HangingArt';

// Take a new hanging pot from its button and hang it up. While you drag, every free hook shows where a pot can hang; the nearest
// one shows it at the height of your finger, on its wire, and that is exactly where it stays. A tap calls onTap.
const REACH = 90;
export default function DraggableHangingPot({ startX, startY, potW, potH, h, pot, targets, onPlace, onTap }) {
  const [at, setAt] = useState(null);
  const live = useRef({});
  live.current = { startX, startY, targets, onPlace, onTap, h };
  // the pot is held by its middle; near the bottom row it is still in the hand, not on a hook
  const spot = (g) => { const l = live.current; return g.dy > -l.h * 0.4 ? null : hangOn(l.targets, l.startX + g.dx, l.startY + g.dy - l.h * 0.25, REACH); };
  const pan = useRef(stagePan({
    onStartShouldSetPanResponder: () => true,
    onMoveShouldSetPanResponder: () => true,
    onPanResponderTerminationRequest: () => false,
    onPanResponderMove: (_, g) => { const l = live.current; if (Math.hypot(g.dx, g.dy) > 7) setAt({ x: l.startX + g.dx, y: l.startY + g.dy - l.h * 0.25, spot: spot(g) }); },
    onPanResponderRelease: (_, g) => {
      const l = live.current;
      setAt(null);
      if (Math.hypot(g.dx, g.dy) <= 7) { l.onTap && l.onTap(); return; }
      const s = spot(g);
      if (s) l.onPlace(s);
    },
    onPanResponderTerminate: () => setAt(null),
  })).current;
  const bx = hangingBox(pot, h);
  const show = (p, key, opacity, z) => (
    <View key={key} pointerEvents="none" style={{ position: 'absolute', left: p.x - bx.hookX, top: p.y, width: bx.w, height: bx.h, opacity, zIndex: z }}>
      <HangingArt pot={pot} h={h} wire={p.wire || 0} still />
    </View>
  );
  return (
    <>
      {at && targets.filter((t) => t.id !== at.spot?.id).map((t) => show(t, t.id, 0.35, 4))}
      {at && (at.spot ? show(at.spot, 'spot', 1, 600) : show(at, 'held', 1, 600))}
      <View {...pan.panHandlers} accessibilityRole="button" accessibilityLabel="New hanging pot: drag it onto a hook, or tap to choose the style"
        style={{ position: 'absolute', left: startX - potW / 2, top: startY, width: potW, height: potH, zIndex: 600 }} />
    </>
  );
}
