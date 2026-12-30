import React, { useEffect, useRef } from 'react';
import { Animated, Easing, View } from 'react-native';

// A plant that is alive: it breathes in the air all the time, perks up with a hop and a splash when it is watered or grows,
// slumps softly when it gets too thirsty, and wiggles when it is tapped. It always moves from the soil, never from its middle.
// pic = { src, w, h, ax, ay }; left/top/width/height = where it is drawn; originX/originY = the soil point inside the picture.

// One slow clock for the whole garden, so a full room costs a single animation.
const breeze = new Animated.Value(0);
let running = false;
function startBreeze() {
  if (running) return;
  running = true;
  Animated.loop(Animated.timing(breeze, { toValue: 1, duration: 9000, easing: Easing.linear, useNativeDriver: true })).start();
}
// Eight sample points of a slow sway; every plant starts at a different place in it.
const STEPS = 16;
const RANGE = Array.from({ length: STEPS + 1 }, (_, i) => i / STEPS);
function swayFor(seed, amount) {
  return breeze.interpolate({
    inputRange: RANGE,
    outputRange: RANGE.map((t) => {
      const a = 2 * Math.PI * (t * 2) + seed, b = 2 * Math.PI * (t * 5) + seed * 1.7;
      return `${(amount * (0.8 * Math.sin(a) + 0.2 * Math.sin(b))).toFixed(3)}deg`;
    }),
  });
}

const DROPS = [[-0.42, -0.34], [-0.2, -0.52], [0.04, -0.6], [0.26, -0.48], [0.46, -0.3]];

export default function LivePlant({ pic, left, top, width, height, seed = 0, hanging, watered = 0, nudge = 0, still }) {
  const stretch = useRef(new Animated.Value(0)).current;   // -1 squashed, 1 stretched
  const tilt = useRef(new Animated.Value(0)).current;
  const splash = useRef(new Animated.Value(0)).current;
  const seen = useRef({ watered, src: pic.src, nudge });

  useEffect(() => { if (!still) startBreeze(); }, [still]);

  useEffect(() => {
    const was = seen.current;
    const drank = watered !== was.watered, changed = pic.src !== was.src, poked = nudge !== was.nudge;
    seen.current = { watered, src: pic.src, nudge };
    const step = (toValue, duration) => Animated.timing(stretch, { toValue, duration, easing: Easing.inOut(Easing.quad), useNativeDriver: true });
    if (drank) {
      splash.setValue(0);
      Animated.timing(splash, { toValue: 1, duration: 750, easing: Easing.out(Easing.quad), useNativeDriver: true }).start();
    }
    if (drank || changed) Animated.sequence([step(-1, 130), step(1, 190), step(-0.35, 150), Animated.spring(stretch, { toValue: 0, friction: 4, tension: 60, useNativeDriver: true })]).start();
    else if (poked) {
      tilt.setValue(0);
      const t = (toValue) => Animated.timing(tilt, { toValue, duration: 95, easing: Easing.inOut(Easing.quad), useNativeDriver: true });
      Animated.sequence([t(1), t(-0.8), t(0.5), t(-0.25), t(0)]).start();
    }
  }, [watered, pic.src, nudge]);

  const ox = (pic.ax / pic.w) * width, oy = (pic.ay / pic.h) * height;
  const size = Math.max(4, width * 0.05);
  return (
    <View style={{ position: 'absolute', left, top, width, height }} pointerEvents="none">
      <Animated.Image
        source={pic.src}
        resizeMode="stretch"
        style={{
          width, height, transformOrigin: `${ox}px ${oy}px`,
          transform: [
            { rotate: still ? '0deg' : swayFor(seed, hanging ? 1.5 : 1.1) },
            { rotate: tilt.interpolate({ inputRange: [-1, 1], outputRange: ['-5deg', '5deg'] }) },
            { scaleX: stretch.interpolate({ inputRange: [-1, 1], outputRange: [1.07, 0.95] }) },
            { scaleY: stretch.interpolate({ inputRange: [-1, 1], outputRange: [0.9, 1.1] }) },
          ],
        }}
      />
      {DROPS.map(([dx, dy], i) => (
        <Animated.View
          key={i}
          style={{
            position: 'absolute', left: ox - size / 2, top: oy - size, width: size, height: size * 1.25,
            borderTopLeftRadius: size, borderTopRightRadius: size, borderBottomLeftRadius: size * 0.7, borderBottomRightRadius: size * 0.7,
            backgroundColor: '#8ecbe8', borderWidth: 1, borderColor: '#3f6f92',
            opacity: splash.interpolate({ inputRange: [0, 0.02, 0.7, 1], outputRange: [0, 1, 1, 0] }),
            transform: [
              { translateX: splash.interpolate({ inputRange: [0, 1], outputRange: [0, dx * width * 0.9] }) },
              { translateY: splash.interpolate({ inputRange: [0, 0.45, 1], outputRange: [0, dy * width * 0.55, width * 0.06] }) },
            ],
          }}
        />
      ))}
    </View>
  );
}
