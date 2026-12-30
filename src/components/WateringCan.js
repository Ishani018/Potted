import React, { useEffect, useRef } from 'react';
import { Animated, Easing, Image, StyleSheet } from 'react-native';
import WaterStream from './WaterStream';
import { stagePan } from '../engine/stage';
import { CAN_IMAGES, SFX, GROUND_SHADOW } from '../engine/assets';
import { playSfx } from '../engine/audio';
import { CAN_INFO } from '../constants/gameData';
import { useGame } from '../context/GameContext';
import { useLayout } from '../context/LayoutContext';
import { projectSize } from '../engine/project';
import { isThirsty } from '../engine/gameEngine';

// ── Watering can size ────────────────────────────────────────────────────────
// BASE_CAN_SIZE: default size in base coords (1376×768). Used for all rooms
// unless overridden by the baseCanSize prop.
// Room 2 can override this by passing baseCanSize={150} (for example).
const BASE_CAN_SIZE = 118;  // ← CHANGE THIS to resize can globally
// ────────────────────────────────────────────────────────────────────────────
const WATER_RADIUS = 78;
const FOOT = { x: 0.56, y: 0.965 };      // where the middle of the can's foot is in its picture
const ROSE = { x: 0.08, y: 0.14 };       // the middle of the rose (the holes the water comes from)
const POUR = -38;                        // how far it tips when it pours, in degrees
const LIFTED = -13;                      // and while it is only being carried

export default function WateringCan({ position, plantedSnapPoints = [], onWater, onDragStart, onDragEnd, baseCanSize }) {
  const { width: sw, height: sh } = useLayout();
  const { state } = useGame();
  const canKey = CAN_IMAGES[state.player.can] ? state.player.can : 'blue';
  const HOLD_MS = CAN_INFO[canKey].holdMs;   // the red can pours twice as fast
  const size = projectSize(baseCanSize ?? BASE_CAN_SIZE, sw, sh);
  const art = CAN_IMAGES[canKey].up, k = size / 540, w = art.w * k, h = art.h * k;
  const left = position.x - w * FOOT.x, top = position.y - h * FOOT.y;      // the foot stands exactly on its place
  // the rose after the can has tipped about its middle
  const a = (POUR * Math.PI) / 180, rx = (ROSE.x - 0.5) * w, ry = (ROSE.y - 0.5) * h;
  const rose = { x: w / 2 + rx * Math.cos(a) - ry * Math.sin(a), y: h / 2 + rx * Math.sin(a) + ry * Math.cos(a) };
  const reach = size * 0.3;

  const move = useRef(new Animated.ValueXY({ x: 0, y: 0 })).current;
  const tilt = useRef(new Animated.Value(0)).current;      // degrees
  const sway = useRef(new Animated.Value(0)).current;
  const holdTimer = useRef(null);
  const currentSlotId = useRef(null);
  const [target, setTarget] = React.useState(null);        // where the water lands on the plant under it, or null
  const [isDragging, setIsDragging] = React.useState(false);
  const pouring = target != null;

  const clearHold = () => { if (holdTimer.current) { clearTimeout(holdTimer.current); holdTimer.current = null; } };

  // which plant is under the water when the can has been carried this far
  const checkHover = (dx, dy) => {
    const x = left + dx + rose.x - reach * 0.9, y = top + dy + rose.y;
    let found = null, best = WATER_RADIUS;
    for (const pt of plantedSnapPoints) {
      const d = Math.hypot(x - pt.x, Math.max(0, Math.abs(y + size * 0.3 - pt.y) - size * 0.25));
      if (d < best) { found = pt; best = d; }
    }
    // the water is aimed at the plant: how far left of the rose it lands, and how far below (small hand movements keep the same path)
    const step = (v) => Math.round(v / 5) * 5;
    const aim = found ? { reach: step(Math.max(size * 0.14, Math.min(size * 0.62, left + dx + rose.x - found.x))), fall: step(Math.max(size * 0.3, Math.min(size * 0.9, found.y - y))) } : null;
    setTarget((was) => (was && aim && was.reach === aim.reach && was.fall === aim.fall ? was : aim));
    if ((found?.id ?? null) !== currentSlotId.current) {
      clearHold();
      currentSlotId.current = found?.id ?? null;
      // one pour also reaches the thirsty pots standing right beside it
      if (found) holdTimer.current = setTimeout(() => {
        const slots = live.current.slots, near = projectSize(230, sw, sh), now = Date.now();
        onWater(found.id);
        plantedSnapPoints.filter((q) => q.id !== found.id && Math.hypot(q.x - found.x, (q.y - found.y) * 1.6) < near && slots[q.id] && !slots[q.id].pest && isThirsty(slots[q.id], now))
          .forEach((q) => onWater(q.id));
      }, HOLD_MS);
    }
  };

  const handleEnd = () => {
    setTarget(null);
    clearHold();
    currentSlotId.current = null;
    Animated.spring(move, { toValue: { x: 0, y: 0 }, friction: 7, useNativeDriver: false }).start();
  };
  useEffect(() => clearHold, []);

  // it tips over smoothly, and rocks a very little while the water runs
  useEffect(() => {
    Animated.spring(tilt, { toValue: pouring ? POUR : isDragging ? LIFTED : 0, friction: 6, tension: 70, useNativeDriver: false }).start();
  }, [pouring, isDragging]);
  useEffect(() => {
    if (!pouring) { sway.setValue(0); return undefined; }
    const loop = Animated.loop(Animated.sequence([
      Animated.timing(sway, { toValue: 1.6, duration: 420, easing: Easing.inOut(Easing.sin), useNativeDriver: false }),
      Animated.timing(sway, { toValue: -1.2, duration: 460, easing: Easing.inOut(Easing.sin), useNativeDriver: false }),
    ]));
    loop.start();
    playSfx(SFX.water, 0.8);
    const t = setInterval(() => playSfx(SFX.water, 0.8), 850);
    return () => { loop.stop(); clearInterval(t); };
  }, [pouring]);

  const live = useRef({});
  live.current = { checkHover, handleEnd, onDragStart, onDragEnd, slots: state.slots };
  const pan = useRef(stagePan({
    onStartShouldSetPanResponder: () => true,
    onMoveShouldSetPanResponder: () => true,
    onPanResponderTerminationRequest: () => false,
    onPanResponderGrant: () => { move.stopAnimation(); setIsDragging(true); live.current.onDragStart?.(); },
    onPanResponderMove: (_, g) => { move.setValue({ x: g.dx, y: g.dy }); live.current.checkHover(g.dx, g.dy); },
    onPanResponderRelease: () => { setIsDragging(false); live.current.onDragEnd?.(); live.current.handleEnd(); },
    onPanResponderTerminate: () => { setIsDragging(false); live.current.onDragEnd?.(); live.current.handleEnd(); },
  })).current;
  const rotate = Animated.add(tilt, sway).interpolate({ inputRange: [-90, 90], outputRange: ['-90deg', '90deg'] });

  return (
    <Animated.View {...pan.panHandlers} accessibilityLabel="Watering can"
      style={[styles.container, { left, top, width: w, height: h, zIndex: isDragging ? 60 : 10 }, { transform: move.getTranslateTransform() }]}>
      {/* standing on its stool: a small tight shadow right under the foot */}
      {!isDragging && <Image source={GROUND_SHADOW} resizeMode="stretch" style={{ position: 'absolute', left: w * 0.345, width: w * 0.46, top: h * 0.895, height: h * 0.15 }} />}
      {pouring && <WaterStream left={rose.x} top={rose.y} reach={target.reach} fall={target.fall} u={Math.max(3, size * 0.055)} />}
      <Animated.View style={{ width: w, height: h, transform: [{ rotate }] }}>
        <Image source={art.src} style={{ width: w, height: h }} resizeMode="contain" />
      </Animated.View>
    </Animated.View>
  );
}

const styles = StyleSheet.create({
  container: { position: 'absolute' },
});
