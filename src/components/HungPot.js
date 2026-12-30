import React, { useRef, useState } from 'react';
import { View } from 'react-native';
import { stagePan } from '../engine/stage';
import { hangOn } from '../engine/snapPoints';
import HangingArt, { hangingBox } from './HangingArt';

// A pot hanging in a room, with or without a plant. Tap it for its menu; drag it up or down to change how low it hangs,
// or sideways to move it to another free hook. The wire always runs up to the hook.
// position: the place it hangs now (see hungPoint). hooks: every hook it may move to. onHang(slotId, hookId, drop)
export default function HungPot({ slot, position, hooks, h, onPress, onHang, children }) {
  const [held, setHeld] = useState(null);     // { id, x, y, wire, drop } while it is being dragged
  const [nudge, setNudge] = useState(0);      // goes up by one on every touch: the plant wiggles
  const live = useRef({});
  live.current = { slot, position, hooks, onPress, onHang };
  const target = (g) => { const { position: p, hooks: k } = live.current; return k ? hangOn(k, p.x + g.dx, p.y + g.dy) : null; };
  const pan = useRef(stagePan({
    onStartShouldSetPanResponder: () => true,
    onMoveShouldSetPanResponder: () => true,
    onPanResponderTerminationRequest: () => false,
    onPanResponderGrant: () => setNudge((n) => n + 1),
    onPanResponderMove: (_, g) => { if (Math.hypot(g.dx, g.dy) > 7) setHeld(target(g)); },
    onPanResponderRelease: (_, g) => {
      const l = live.current;
      setHeld(null);
      if (Math.hypot(g.dx, g.dy) <= 7) { l.onPress(l.slot, l.position); return; }
      const t = target(g);
      if (t && l.onHang) l.onHang(l.slot.slotId, t.id, t.drop);
    },
    onPanResponderTerminate: () => setHeld(null),
  })).current;
  const at = held || position, pot = slot.pot || 'macrame', bx = hangingBox(pot, h);
  return (
    <View {...pan.panHandlers} accessibilityRole="button" accessibilityLabel="Hanging pot"
      style={{ position: 'absolute', left: at.x - bx.hookX, top: at.y, width: bx.w, height: bx.h, zIndex: held ? 40 : 5 }}>
      <HangingArt pot={pot} plantKey={slot.flowerKey} stage={slot.stage} h={h} wilting={slot.wilting} wire={at.wire || 0}
        seed={position.x * 0.013 + (position.hookY || 0) * 0.02} watered={slot.lastWatered || 0} nudge={nudge} />
      {children}
    </View>
  );
}
