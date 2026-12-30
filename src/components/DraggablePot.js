import React, { useState, useCallback, useRef } from 'react';
import { Image, View } from 'react-native';
import { stagePan } from '../engine/stage';
import { POTTED_PLANT_IMAGES } from '../engine/assets';

// Drag an empty shelf pot from its source spot onto a free snap point. Shows
// ghost pots at every free spot while dragging; snaps to the nearest within
// SNAP_R and calls onPlace(point). Used by the Greenhouse and the Sunroom.
export default function DraggablePot({ startX, startY, potW, potH, targets, onPlace, source, dragSource, ghostSource, onTap }) {
  const [at, setAt] = useState(null);   // where the dragged pot is; null while it rests at its source
  const [isDragging, setIsDragging] = useState(false);

  const trySnap = useCallback((x, y) => {
    const SNAP_R = 60;
    let best = null, bestDist = SNAP_R + 1;
    for (const pt of targets) {
      const dist = Math.sqrt((x - pt.x) ** 2 + (y - pt.y) ** 2);
      if (dist < bestDist) { bestDist = dist; best = pt; }
    }
    if (best) onPlace(best);
    setAt(null);
    setIsDragging(false);
  }, [targets, onPlace, startX, startY]);

  const live = useRef({});
  live.current = { startX, startY, trySnap, onTap };
  const pan = useRef(stagePan({
    onStartShouldSetPanResponder: () => true,
    onMoveShouldSetPanResponder: () => true,
    onPanResponderTerminationRequest: () => false,
    onPanResponderMove: (_, g) => { if (Math.hypot(g.dx, g.dy) <= 7) return; setIsDragging(true); setAt({ x: live.current.startX + g.dx, y: live.current.startY + g.dy }); },
    onPanResponderRelease: (_, g) => (Math.hypot(g.dx, g.dy) <= 7) ? (setIsDragging(false), live.current.onTap && live.current.onTap()) : live.current.trySnap(live.current.startX + g.dx, live.current.startY + g.dy),
    onPanResponderTerminate: () => { setAt(null); setIsDragging(false); },
  })).current;

  const box = { position: 'absolute', left: (at ? at.x : startX) - potW / 2, top: (at ? at.y : startY) - potH, width: potW, height: potH, zIndex: 600 };

  return (
    <>
      {isDragging && targets.map((pt) => {
        const gSrc = ghostSource ?? POTTED_PLANT_IMAGES._seed;
        const gH = Math.round(potW * (344 / 347));
        return (
          <Image
            key={pt.id}
            source={gSrc}
            style={{ position: 'absolute', left: pt.x - potW / 2, top: pt.y - gH, width: potW, height: gH, opacity: 0.4, zIndex: 4 }}
            resizeMode="contain"
          />
        );
      })}
      <View {...pan.panHandlers} style={box}>
          {isDragging && (
            <Image
              source={dragSource ?? source ?? POTTED_PLANT_IMAGES._seed}
              style={{ width: potW, height: potH }}
              resizeMode="contain"
            />
          )}
      </View>
    </>
  );
}
