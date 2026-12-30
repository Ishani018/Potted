import React, { useRef, useState } from 'react';
import { Animated, TouchableOpacity, View } from 'react-native';
import { stagePan } from '../engine/stage';
import { scalePoint } from '../engine/snapPoints';
import { projectSize } from '../engine/project';
import { PPOT_META } from '../engine/assets';
import PottedArt from './PottedArt';

// The open cupboard under the greenhouse bench. Every pot standing in it is a real one the player owns:
// tap it to use that pot from now on, or drag it straight onto a free place.
const PLACES = [[545, 592], [640, 592], [736, 592], [831, 592]];

function CupboardPot({ pot, x, y, small, big, selected, targets, onPick, onPlace }) {
  const [at, setAt] = useState(null);
  const hop = useRef(new Animated.Value(0)).current;
  const live = useRef({});
  live.current = { x, y, targets, onPick, onPlace, pot, big };
  const pan = useRef(stagePan({
    onStartShouldSetPanResponder: () => true,
    onMoveShouldSetPanResponder: () => true,
    onPanResponderTerminationRequest: () => false,
    onPanResponderMove: (_, g) => { if (Math.hypot(g.dx, g.dy) > 6) setAt({ x: live.current.x + g.dx, y: live.current.y + g.dy }); },
    onPanResponderRelease: (_, g) => {
      const l = live.current;
      if (Math.hypot(g.dx, g.dy) <= 6) {
        l.onPick(l.pot);
        const free = [...l.targets].sort((a, b) => Math.hypot(l.x - a.x, l.y - a.y) - Math.hypot(l.x - b.x, l.y - b.y))[0]; if (free) l.onPlace(free, l.pot);      // a tap sets it on the nearest free place
        hop.setValue(0);
        Animated.sequence([
          Animated.timing(hop, { toValue: 1, duration: 130, useNativeDriver: true }),
          Animated.spring(hop, { toValue: 0, friction: 4, tension: 160, useNativeDriver: true }),
        ]).start();
      } else {
        const px = l.x + g.dx, py = l.y + g.dy;
        const near = l.targets.map((t) => ({ t, d: Math.hypot(px - t.x, py - t.y) })).sort((a, b) => a.d - b.d)[0];
        if (near && near.d < 60) l.onPlace(near.t, l.pot);
      }
      setAt(null);
    },
    onPanResponderTerminate: () => setAt(null),
  })).current;
  const m = PPOT_META[pot];
  const h = small * (m.h / m.w), bh = big * (m.h / m.w), pad = 5;
  return (
    <>
      {at && targets.map((t) => (
        <View key={t.id} pointerEvents="none" style={{ position: 'absolute', left: t.x - big / 2, top: t.y - bh, opacity: 0.4, zIndex: 4 }}>
          <PottedArt pot={pot} potW={big} shadow={false} />
        </View>
      ))}
      <View
        {...pan.panHandlers}
        accessibilityRole="button"
        accessibilityLabel={selected ? 'Pot, in use' : 'Pot, tap to set it out'}
        style={{ position: 'absolute', left: x - small / 2 - pad, top: y - h - pad, width: small + pad * 2, height: h + pad * 2, zIndex: 3 }}
      >
        {!at && (
          <Animated.View style={{ position: 'absolute', left: pad, top: pad, transform: [{ translateY: hop.interpolate({ inputRange: [0, 1], outputRange: [0, -6] }) }] }}>
            <PottedArt pot={pot} potW={small} />
          </Animated.View>
        )}
      </View>
      {at && (
        <View pointerEvents="none" style={{ position: 'absolute', left: at.x - big / 2, top: at.y - bh, zIndex: 600 }}>
          <PottedArt pot={pot} potW={big} shadow={false} />
        </View>
      )}
    </>
  );
}

export default function CupboardPots({ sw, sh, owned, selected, potW, targets, onPick, onPlace }) {
  const pots = owned.filter((p) => PPOT_META[p]);
  const pages = Math.max(1, Math.ceil(pots.length / PLACES.length));
  const [page, setPage] = useState(() => Math.max(0, Math.floor(pots.indexOf(selected) / PLACES.length)));
  const at = Math.min(page, pages - 1);
  const more = scalePoint(890, 545, sw, sh), r = projectSize(27, sw, sh);
  return (
    <>
      {pots.slice(at * PLACES.length, (at + 1) * PLACES.length).map((pot, i) => {
        const pt = scalePoint(PLACES[i][0], PLACES[i][1], sw, sh);
        return <CupboardPot key={pot} pot={pot} x={pt.x} y={pt.y} small={potW * 0.94} big={potW} selected={pot === selected} targets={targets} onPick={onPick} onPlace={onPlace} />;
      })}
      {pages > 1 && (
        <TouchableOpacity
          onPress={() => setPage((at + 1) % pages)}
          hitSlop={8}
          accessibilityRole="button"
          accessibilityLabel="More pots"
          style={{ position: 'absolute', left: more.x - r, top: more.y - r, width: r * 2, height: r * 2, borderRadius: r, backgroundColor: '#fff3da', borderWidth: 1.5, borderColor: '#4a2b1a', alignItems: 'center', justifyContent: 'center', zIndex: 6 }}
        >
          <View style={{ width: r * 0.62, height: r * 0.62, borderTopWidth: 2.5, borderRightWidth: 2.5, borderColor: '#4a2b1a', transform: [{ translateX: -r * 0.12 }, { rotate: '45deg' }] }} />
        </TouchableOpacity>
      )}
    </>
  );
}
