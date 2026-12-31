// A living pet, made only from Potted's own pet drawings (src/engine/petFrames.js). It breathes, and every so often settles into another
// of its poses: sits, washes, stretches, lies down, naps. Give it room to roam and it also takes little walks.
import React, { useEffect, useMemo, useRef, useState } from 'react';
import { AccessibilityInfo, Animated, Easing, Image, StyleSheet, View } from 'react-native';
import { PET_ART } from '../engine/petFrames';

const SHADOW = require('../../assets/ui/ground_shadow.webp');
const soft = Easing.inOut(Easing.sin);
const rand = (a, b) => a + Math.random() * (b - a);
const pick = (list) => list[Math.floor(Math.random() * list.length)];
const AWAKE = ['sit', 'sit', 'sit', 'stand', 'rest', 'rest', 'groom', 'stretch', 'sleep', 'walk', 'walk'];
const NAPPER = ['sleep', 'sleep', 'sleep', 'rest', 'sit', 'stretch'];
const HOLD = { sit: [7, 15], stand: [5, 9], rest: [12, 24], sleep: [25, 50], stretch: [3, 4.5], groom: [4, 7] };   // seconds in each pose
const LOW = ['rest', 'sleep'];
const to = (v, toValue, duration, easing = soft) => Animated.timing(v, { toValue, duration, easing, useNativeDriver: true });

// x, y: where the feet stand. height: how tall the pet is when it sits. roam: how far it may walk to either side. pose: hold one pose.
// where mud sits on a pet: across, down and how big, in parts of its picture. First the dipped paws with an uneven edge, then a few splashes, each made of blobs that run together.
const MUD = [
  ...[0.05, 0.17, 0.28, 0.4, 0.51, 0.62, 0.73, 0.84, 0.95].map((x, i) => [x, 1, [0.1, 0.13, 0.11, 0.14, 0.1, 0.13, 0.11, 0.13, 0.1][i]]),
  [0.24, 0.8, 0.035], [0.29, 0.785, 0.05], [0.34, 0.81, 0.032], [0.35, 0.755, 0.014],
  [0.63, 0.76, 0.042], [0.68, 0.735, 0.03], [0.66, 0.79, 0.028], [0.72, 0.775, 0.013],
];
export default function PetRig({ petKey, x = 0, y = 0, height = 90, flip = false, pose, still = false, roam = 0, shadow = false, muddy = false }) {
  const pet = PET_ART[petKey];
  return pet ? <OnePet key={petKey} pet={pet} x={x} y={y} H={height} flip={flip} fixed={pose} still={still} roam={roam} shadow={shadow} muddy={muddy} /> : null;
}

function OnePet({ pet, x, y, H, flip, fixed, still, roam, shadow, muddy }) {
  const has = (p) => !!pet.poses[p];
  const first = Object.keys(pet.poses).find((p) => p !== 'walk');
  const near = (p) => (has(p) ? p : LOW.includes(p) ? LOW.find(has) || first : first);     // the closest pose this pet has a drawing for
  const choices = useMemo(() => (pet.nap ? NAPPER : AWAKE).filter((p) => has(p) && (p !== 'walk' || roam > 0)), [pet, roam > 0]);
  const start = () => { const p = fixed ? near(fixed) : near(pet.nap ? 'sleep' : pick(['sit', 'sit', 'rest'])); return { pose: p, n: still ? 0 : Math.floor(Math.random() * pet.poses[p].length), left: null }; };
  const [now, setNow] = useState(start);
  const [old, setOld] = useState(null);
  const [step, setStep] = useState(0);
  const [calm, setCalm] = useState(false);
  const v = useRef({ breath: new Animated.Value(0), fade: new Animated.Value(1), walk: new Animated.Value(0), bob: new Animated.Value(0) }).current;
  const at = useRef(0);
  const quiet = still || calm;
  const art = pet.poses[now.pose][now.n % pet.poses[now.pose].length];
  const change = (next) => { setOld(now.pose === 'walk' ? null : { art, left: now.left }); v.fade.setValue(now.pose === 'walk' ? 1 : 0); setNow(next); };

  useEffect(() => {
    AccessibilityInfo.isReduceMotionEnabled().then(setCalm).catch(() => {});
    const sub = AccessibilityInfo.addEventListener('reduceMotionChanged', setCalm);
    return () => sub.remove();
  }, []);

  // what it does next
  useEffect(() => {
    if (quiet) return undefined;
    if (now.pose === 'walk') {
      const far = at.current > 0 ? -rand(0.4, 1) : rand(0.4, 1), ms = Math.abs(far - at.current) * roam * 1000 / (H * 0.55);
      const go = Animated.timing(v.walk, { toValue: far, duration: ms, easing: Easing.inOut(Easing.quad), useNativeDriver: true });
      const beat = Animated.loop(Animated.sequence([to(v.bob, 1, 150), to(v.bob, 0, 150)])); beat.start();
      const feet = setInterval(() => setStep((s) => s + 1), 220);
      go.start(({ finished }) => { if (finished) { at.current = far; setNow({ pose: near('sit'), n: 0, left: now.left }); } });
      return () => { clearInterval(feet); beat.stop(); v.bob.setValue(0); go.stop(); };
    }
    if (fixed && !roam && pet.poses[near(fixed)].length < 2) return undefined;
    const [a, b] = HOLD[now.pose] || HOLD.sit;
    const t = setTimeout(() => {
      let p = fixed ? near(fixed) : now.pose === 'sleep' && has('stretch') ? 'stretch' : pick(choices);
      if (!fixed && LOW.includes(p) !== LOW.includes(now.pose) && has('sit') && now.pose !== 'sit') p = 'sit';       // it sits up before it stands, and sits before it lies down
      const list = pet.poses[p];
      const n = p === now.pose ? now.n + 1 : Math.floor(Math.random() * list.length);
      if (p === now.pose && list.length < 2) { setNow({ ...now }); return; }
      change({ pose: p, n, left: p === 'walk' ? at.current > 0 : now.left });
    }, rand(a, b) * 1000);
    return () => clearTimeout(t);
  }, [now, quiet, fixed]);

  // breathing: slower and deeper asleep
  const asleep = now.pose === 'sleep';
  useEffect(() => {
    if (quiet) return undefined;
    const half = asleep ? 2100 : 1500;
    const loop = Animated.loop(Animated.sequence([to(v.breath, 1, half), to(v.breath, 0, half * 1.15)]));
    const t = setTimeout(() => loop.start(), rand(0, 900));
    return () => { clearTimeout(t); loop.stop(); };
  }, [asleep, quiet]);

  // the new drawing fades in over the old one
  useEffect(() => {
    if (!old) return undefined;
    const a = to(v.fade, 1, 220); a.start(({ finished }) => finished && setOld(null));
    return () => a.stop();
  }, [now]);

  // Continuous frame-by-frame idle motion for multi-frame poses (e.g. our 6-step living pet animations!)
  const poseFrames = pet.poses[now.pose];
  useEffect(() => {
    if (quiet || now.pose === 'walk' || poseFrames.length < 2) return undefined;
    let timer;
    const tickFrame = () => {
      timer = setTimeout(() => {
        setStep((s) => s + 1);
        tickFrame();
      }, rand(360, 560));
    };
    timer = setTimeout(tickFrame, rand(80, 420));
    return () => clearTimeout(timer);
  }, [now.pose, quiet, poseFrames.length]);

  const place = (f) => ({ position: 'absolute', left: (-f.a * f.r * H) / 2, top: -f.r * H, width: f.a * f.r * H, height: f.r * H });
  const face = (left) => [{ scaleX: (left === null ? flip : left) ? -1 : 1 }];
  const animated = now.pose === 'walk' || (!quiet && poseFrames.length > 1);
  const steps = animated ? poseFrames : [art], w = art.a * art.r * H;
  return (
    <View pointerEvents="none" style={[styles.feet, { left: x, top: y }]}>
      <Animated.View style={{ transform: [{ translateX: v.walk.interpolate({ inputRange: [-1, 1], outputRange: [-roam, roam] }) }] }}>
        {shadow && <Image source={SHADOW} resizeMode="stretch" style={{ position: 'absolute', left: -w * 0.53, top: -H * 0.10, width: w * 1.06, height: H * 0.19 }} />}
        <Animated.View style={{ width: 0, height: 0, transform: [{ translateY: v.bob.interpolate({ inputRange: [0, 1], outputRange: [0, -H * 0.022] }) }, { scaleY: v.breath.interpolate({ inputRange: [0, 1], outputRange: [1, asleep ? 1.03 : 1.015] }) }] }}>
          {old && <View style={{ position: 'absolute', transform: face(old.left) }}><Image source={old.art.src} fadeDuration={0} style={place(old.art)} /></View>}
          <Animated.View style={{ position: 'absolute', width: 0, height: 0, opacity: v.fade, transform: face(now.left) }}>
            {steps.map((f, i) => <Image key={i} source={f.src} fadeDuration={0} style={[place(f), { opacity: i === step % steps.length || !animated ? 1 : 0 }]} />)}
            {/* mud: soft patches that follow the pet's own drawing, thickest at the paws. They go one by one as you scrub. */}
            {muddy > 0 && (() => { const f = steps[animated ? step % steps.length : 0], fw = f.a * f.r * H, fh = f.r * H; return (
              <View needsOffscreenAlphaCompositing style={{ position: 'absolute', left: -fw / 2, top: -fh, width: fw, height: fh, opacity: 0.62 }}>
                {MUD.slice(0, Math.ceil(MUD.length * Number(muddy))).map(([mx, my, mr], i) => { const r = mr * fh; return (
                  <View key={i} style={{ position: 'absolute', left: mx * fw - r, top: my * fh - r * 0.8, width: r * 2, height: r * 1.6, borderRadius: r, overflow: 'hidden' }}>
                    <Image source={f.src} fadeDuration={0} style={{ position: 'absolute', left: r - mx * fw, top: r * 0.8 - my * fh, width: fw, height: fh, tintColor: '#7a5230' }} />
                  </View>); })}
              </View>); })()}
          </Animated.View>
        </Animated.View>
      </Animated.View>
    </View>
  );
}

const styles = StyleSheet.create({ feet: { position: 'absolute', width: 0, height: 0, overflow: 'visible' } });
