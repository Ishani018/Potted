import React, { useEffect, useRef, useState } from 'react';
import { View, Image, Pressable, ScrollView, Animated, Easing, StyleSheet } from 'react-native';
import { useGame } from '../context/GameContext';
import { stagePan } from '../engine/stage';
import { PETS, formatDuration, PLACES } from '../constants/gameData';
import { PETFOOD_IMAGES, BOX_IMAGES, SFX } from '../engine/assets';
import { PET_ART } from '../engine/petFrames';
import { UI } from '../engine/ui';
import { useBack } from '../engine/back';
import { playSfx } from '../engine/audio';
import { adventureLeftMs } from '../engine/adventures';
import { itemOf, speciesOf, suits, whyNot, heartsOf, isMuddy, isHungry, wants, tripsOut, TRIPS, WASH, TREATS, MEAL, favouriteOf } from '../engine/care';
import { T, Hearts, SOFT } from './Sheet';
import { Slot, BAR } from './BuildBar';
import PetSprite from './PetSprite';

const ORDER = [...MEAL, ...TREATS, ...WASH, 'catlitter', 'puppypads'], SCRUB = ['wipes', 'shampoo'];
const BALL = require('../../assets/ui/t_ball.webp');
export const careImage = (key) => PETFOOD_IMAGES[key === 'homemade' ? 'biscuits' : key];
const HAPPY = { cat: 'Purrrrr', dog: 'That tail is a blur', rabbit: 'Happy nose twitches' };
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const go = (v, toValue, duration, easing = Easing.inOut(Easing.quad)) => Animated.timing(v, { toValue, duration, easing, useNativeDriver: true });

// Something small that drifts up and fades: a heart, a soap bubble, a crumb.
function Drift({ x, y, kind }) {
  const a = useRef(new Animated.Value(0)).current, side = useRef((Math.random() - 0.5) * 34).current, d = useRef(kind === 'bubble' ? 12 + Math.random() * 18 : kind === 'crumb' ? 6 : 20).current;
  useEffect(() => { go(a, 1, kind === 'crumb' ? 500 : 1300, Easing.out(Easing.quad)).start(); }, []);
  const style = { position: 'absolute', left: x - d / 2, top: y - d / 2, width: d, height: d, opacity: a.interpolate({ inputRange: [0, 0.1, 0.65, 1], outputRange: [0, 1, 0.9, 0] }),
    transform: [{ translateX: a.interpolate({ inputRange: [0, 1], outputRange: [0, side] }) }, { translateY: a.interpolate({ inputRange: [0, 1], outputRange: [0, kind === 'crumb' ? 14 : -52] }) }] };
  if (kind === 'heart') return <Animated.Image pointerEvents="none" source={UI.heart.src} resizeMode="contain" style={style} />;
  if (kind === 'crumb') return <Animated.View pointerEvents="none" style={[style, { borderRadius: 3, backgroundColor: '#b98a52' }]} />;
  return <Animated.View pointerEvents="none" style={[style, { borderRadius: d, backgroundColor: 'rgba(235,248,255,0.75)', borderWidth: 1.5, borderColor: '#ffffff' }]}><View style={{ position: 'absolute', left: d * 0.2, top: d * 0.18, width: d * 0.26, height: d * 0.2, borderRadius: d, backgroundColor: '#fff' }} /></Animated.View>;
}

// Being with one pet, right where it is in the room. Rub it, feed it, scrub it, throw its ball, or point it somewhere to explore.
// at: where the pet was on the screen { x, y, w, h } (window). Without it the pet stands in the middle.
export default function PetCare({ petKey, onClose, at = null, lift = 0 }) {
  const { state, dispatch } = useGame(), p = state.player, now = Date.now(), pet = PETS[petKey], art = PET_ART[petKey];
  const [box, setBox] = useState(null), [word, setWord] = useState(null), [bits, setBits] = useState([]), [held, setHeld] = useState(null);
  const [inHand, setInHand] = useState(null), [soap, setSoap] = useState(0), [going, setGoing] = useState(false), [bowl, setBowl] = useState(null), [ball, setBall] = useState(null), [face, setFace] = useState(false), [run, setRun] = useState(false);
  const root = useRef(null), frame = useRef({ x: 0, y: 0, k: 1 }), timer = useRef(null), alive = useRef(true), rub = useRef({ d: 0, last: null, soap: 0, shown: 0 }), speed = useRef(null), busy = useRef(false);
  const px = useRef(new Animated.Value(0)).current, py = useRef(new Animated.Value(0)).current, hop = useRef(new Animated.Value(0)).current, eat = useRef(new Animated.Value(0)).current, lean = useRef(new Animated.Value(0)).current, inn = useRef(new Animated.Value(0)).current;
  const bx = useRef(new Animated.Value(0)).current, by = useRef(new Animated.Value(0)).current;
  useBack(true, onClose);
  useEffect(() => { alive.current = true; Animated.spring(inn, { toValue: 1, friction: 7, tension: 70, useNativeDriver: true }).start(); return () => { alive.current = false; clearTimeout(timer.current); }; }, []);
  const live = useRef({});
  const pan = useRef(stagePan({
    onStartShouldSetPanResponder: () => true, onMoveShouldSetPanResponder: () => true, onPanResponderTerminationRequest: () => false,
    onPanResponderGrant: () => { rub.current.last = null; rub.current.d = 0; }, onPanResponderMove: (_, g) => live.current.stroke(g.moveX, g.moveY),
    onPanResponderRelease: (_, g) => { if (Math.abs(g.dx) + Math.abs(g.dy) < 6) live.current.pat(); rub.current.last = null; },
  })).current;
  if (!pet || !(p.ownedPets ?? []).includes(petKey)) return null;

  const name = p.petNames?.[petKey] ?? pet.name, sp = speciesOf(petKey), hearts = heartsOf(p, petKey), muddy = isMuddy(p, petKey, now), hungry = isHungry(p, petKey, now), want = wants(p, petKey, now);
  const away = adventureLeftMs(p, petKey, now), parcel = p.adventures?.[petKey] && !away, lively = !!(art?.poses.sit || art?.poses.stand);
  const mood = away ? `Exploring. Back in ${formatDuration(away)}` : parcel ? 'Look what I found!' : inHand ? (muddy ? 'Rub the mud away' : 'Scrub scrub') : going ? 'Where shall we go?' : muddy ? 'Muddy paws' : hungry ? 'Hungry' : want === 'love' ? 'Hoping for a treat' : 'Happy';
  // where the pet stands, and how big: a little closer than it was
  const f = frame.current, sw = box?.w ?? 0, sh = box?.h ?? 0, from = at && box ? { x: (at.x + at.w / 2 - f.x) / f.k, y: (at.y + at.h - f.y) / f.k - lift, h: at.h / f.k } : null;
  const duo = petKey === 'ebonyandivory', size = Math.max(118, Math.min(158, (from?.h ?? 110) * 1.35)), W = size * (duo ? 1.6 : 1.15);
  const X = clamp(from?.x ?? sw / 2, 130, Math.max(131, sw - 130)), Y = clamp((from?.y ?? sh * 0.76) + 3, 200, Math.max(201, sh - BAR - 8));
  const local = (wx, wy) => ({ x: (wx - f.x) / f.k, y: (wy - f.y) / f.k });
  const onPet = (q, pad = 26) => q.x > X - W / 2 - pad && q.x < X + W / 2 + pad && q.y > Y - size - pad && q.y < Y + pad;

  const tell = (text, ms = 2400) => { setWord(text); clearTimeout(timer.current); timer.current = setTimeout(() => alive.current && setWord(null), ms); };
  const drift = (kind, x, y, n = 1) => setBits((l) => [...l.slice(-22), ...Array.from({ length: n }, (_, i) => ({ id: `${Date.now()}${Math.random()}`, kind, x: x + (n > 1 ? (i - (n - 1) / 2) * 24 : 0), y: y + (i % 2) * 10 }))]);
  const jump = (n = 2) => Animated.sequence(Array.from({ length: n }).flatMap(() => [go(hop, 1, 140, Easing.out(Easing.quad)), go(hop, 0, 160, Easing.in(Easing.quad))])).start();
  const joy = () => { drift('heart', X, Y - size * 0.8, 3); jump(lively ? 2 : 1); };
  const pat = () => { if (away || busy.current) return; jump(1); drift('heart', X, Y - size * 0.85); dispatch({ type: 'STROKE_PET', petKey, now: Date.now() }); playSfx(SFX.pop, 0.5); };
  const useIt = (key) => { dispatch({ type: 'USE_CARE', petKey, itemKey: key, now: Date.now() }); };
  // rubbing with an empty hand is a cuddle; with soap or a wipe it is a wash
  const scrub = (q, key) => {
    const r = rub.current, d = r.last ? Math.hypot(q.x - r.last.x, q.y - r.last.y) : 0; r.last = q;
    if (!onPet(q, 12)) return;
    r.d += d;
    if (key) {
      if (whyNot(p, petKey, key, Date.now())) return;
      r.soap += d; if (r.d > 26) { r.d = 0; drift('bubble', q.x, q.y); }
      const full = key === 'wipes' ? 420 : 700, part = Math.min(1, r.soap / full); if (part - r.shown > 0.08) { r.shown = part; setSoap(part); }
      if (part >= 1) { r.soap = 0; r.shown = 0; setSoap(0); setInHand(null); setHeld(null); useIt(key); playSfx(SFX.water, 0.8); tell(key === 'wipes' ? 'Clean paws!' : 'Clean and fluffy!'); joy(); }
    } else if (r.d > 80) {
      r.d = 0; drift('heart', q.x, q.y - 14); Animated.sequence([go(lean, q.x > X ? 1 : -1, 160), go(lean, 0, 260)]).start();
      if (!word) tell(HAPPY[sp] ?? HAPPY.cat, 1600); dispatch({ type: 'STROKE_PET', petKey, now: Date.now() });
    }
  };
  const stroke = (wx, wy) => { if (away || busy.current) return; scrub(local(wx, wy), inHand); };
  live.current = { stroke, pat };

  // dinner goes down in front of it, and it tucks in
  const feed = (key) => {
    const no = whyNot(p, petKey, key, Date.now());
    if (no) { tell(no); playSfx(SFX.nope, 0.5); return; }
    if (busy.current) return;
    busy.current = true; setBowl(key); setInHand(null); playSfx(SFX.pop, 0.7);
    const spray = key === 'deodoriser' || !(MEAL.includes(key) || TREATS.includes(key));
    if (spray) { drift('bubble', X, Y - size * 0.5, 4); useIt(key); tell('Fresh as a daisy'); joy(); setTimeout(() => { busy.current = false; alive.current && setBowl(null); }, 700); return; }
    const bites = MEAL.includes(key) ? 4 : 2, munch = setInterval(() => drift('crumb', X + size * 0.3, Y - 14, 2), 330);
    Animated.sequence([Animated.delay(200), ...Array.from({ length: bites }).flatMap(() => [go(eat, 1, 170), go(eat, 0, 170)])]).start(() => {
      clearInterval(munch); busy.current = false; useIt(key); if (!alive.current) return; setBowl(null);
      tell(key === favouriteOf(petKey) ? `${name}’s favourite!` : MEAL.includes(key) ? 'Bowl licked clean' : 'Crunch crunch'); joy();
    });
  };
  // the ball flies on from your hand, bounces, and the pet brings it back
  const throwBall = (q) => {
    if (busy.current) return; busy.current = true;
    const v = speed.current?.vx ?? 0, to = clamp(q.x + v * 260, 40, sw - 40), far = Math.abs(v) < 0.12 && Math.abs(q.x - X) < 60 ? clamp(X + (X > sw / 2 ? -1 : 1) * 210, 40, sw - 40) : to, ground = Math.max(Y, sh - BAR - 12), floor = ground - 11;
    setHeld(null); setBall('air'); bx.setValue(q.x); by.setValue(q.y); playSfx(SFX.whoosh, 0.6);
    const fly = 300 + Math.abs(far - q.x) * 0.9;
    Animated.parallel([go(bx, far, fly, Easing.out(Easing.quad)), Animated.sequence([go(by, Math.min(q.y, floor) - 46, fly * 0.4, Easing.out(Easing.quad)), go(by, floor, fly * 0.6, Easing.in(Easing.quad)), go(by, floor - 26, 130, Easing.out(Easing.quad)), go(by, floor, 140, Easing.in(Easing.quad))])]).start(() => {
      if (!alive.current) return;
      const done = () => { busy.current = false; if (!alive.current) return; setBall(null); setRun(false); dispatch({ type: 'PLAY_PET', petKey, now: Date.now() }); joy(); };
      if (!lively) { tell(`${name} opens one eye, and goes back to sleep`); setTimeout(done, 900); return; }
      const step = Math.abs(far - X) * 3.1 + 160, trot = Animated.loop(Animated.sequence([go(hop, 0.55, 95), go(hop, 0, 95)])), dir = far < X;
      setRun(true); setFace(dir); trot.start();
      go(py, ground - Y, Math.min(step, 260), Easing.in(Easing.quad)).start();
      go(px, far - X, step).start(() => {
        if (!alive.current) { trot.stop(); return; }
        setBall('mouth'); setFace(!dir); playSfx(SFX.pop, 0.6);
        Animated.sequence([Animated.delay(Math.max(0, step * 1.15 - 240)), go(py, 0, 240, Easing.out(Easing.quad))]).start();
        go(px, 0, step * 1.15).start(() => { trot.stop(); hop.setValue(0); done(); alive.current && tell('Again! Again!'); });
      });
    });
  };
  const trip = () => {
    if (parcel) { dispatch({ type: 'COLLECT_ADVENTURE', petKey, now: Date.now(), seed: Math.random() }); onClose(); return; }
    if (muddy) { tell(`${name} needs clean paws first`); playSfx(SFX.nope, 0.5); return; }
    if (tripsOut(p, now) >= TRIPS) { tell('Two pets are out already'); playSfx(SFX.nope, 0.5); return; }
    setGoing(!going); setInHand(null); playSfx(SFX.tap, 0.7);
  };
  const send = (to, side) => {
    if (busy.current) return; busy.current = true; setGoing(false); setFace(side < 0); setRun(true); playSfx(SFX.whoosh, 0.7); tell('Bye bye!');
    Animated.loop(Animated.sequence([go(hop, 0.6, 100), go(hop, 0, 100)])).start();
    go(px, side < 0 ? -X - size : sw - X + size, 1100, Easing.in(Easing.quad)).start(() => { dispatch({ type: 'SEND_ADVENTURE', petKey, to, now: Date.now() }); onClose(); });
  };
  const cupboard = ORDER.filter((k) => p.pantry?.[k] > 0 && suits(itemOf(k), petKey));
  const move = (key) => (wx, wy) => {
    const q = local(wx, wy), t = Date.now(), l = speed.current; speed.current = { x: q.x, t, vx: l && t > l.t ? 0.6 * ((q.x - l.x) / (t - l.t)) + 0.4 * (l.vx ?? 0) : 0 };
    setHeld({ key, ...q }); if (SCRUB.includes(key)) scrub(q, key);
  };
  const pull = (key, end) => ({ onPull: () => { speed.current = null; rub.current.last = null; setGoing(false); }, onPullMove: move(key), onPullEnd: (wx, wy) => { setHeld(null); if (wx != null) end(local(wx, wy)); } });
  const signs = Object.entries(PLACES);
  const tagTop = Math.max(8, Y - size - 62);
  return (
    <View ref={root} collapsable={false} style={s.root} onLayout={(e) => { const { width, height } = e.nativeEvent.layout; root.current?.measureInWindow?.((x, y, w) => { frame.current = { x, y, k: w ? w / width : 1 }; setBox({ w: width, h: height }); }); }}>
      <Pressable accessibilityLabel="Back to the room" onPress={onClose} style={[StyleSheet.absoluteFill, { backgroundColor: 'rgba(48,24,10,0.3)', cursor: 'auto' }]} />
      {box && (
        <>
          {!away && (
            <Animated.View {...pan.panHandlers} accessibilityLabel={`Stroke ${name}`} style={{ position: 'absolute', left: X - W / 2, top: Y - size, width: W, height: size, cursor: 'grab', zIndex: 3, transformOrigin: 'bottom',
              transform: [{ translateX: px }, { translateY: py }, { translateY: hop.interpolate({ inputRange: [0, 1], outputRange: [0, -16] }) }, { translateY: eat.interpolate({ inputRange: [0, 1], outputRange: [0, 4] }) }, { scale: inn.interpolate({ inputRange: [0, 1], outputRange: [0.76, 1] }) },
                { rotate: eat.interpolate({ inputRange: [0, 1], outputRange: ['0deg', '5deg'] }) }, { rotate: lean.interpolate({ inputRange: [-1, 1], outputRange: ['-4deg', '4deg'] }) }] }}>
              <PetSprite key={run ? 'run' : 'sit'} petKey={petKey} w={W} h={size} shadow flip={face} pose={run ? 'stand' : 'sit'} muddy={muddy ? 1 - soap : 0} />
              {ball === 'mouth' && <Image source={BALL} resizeMode="contain" style={{ position: 'absolute', width: 22, height: 22, top: size * 0.42, left: face ? W * 0.1 : W * 0.74 }} />}
            </Animated.View>
          )}
          {ball === 'air' && <Animated.Image pointerEvents="none" source={BALL} resizeMode="contain" style={{ position: 'absolute', left: -13, top: -13, width: 26, height: 26, zIndex: 4, transform: [{ translateX: bx }, { translateY: by }, { rotate: bx.interpolate({ inputRange: [0, 200], outputRange: ['0deg', '430deg'] }) }] }} />}
          {bowl && <Image pointerEvents="none" source={careImage(bowl)} resizeMode="contain" style={{ position: 'absolute', left: X + size * 0.22, top: Y - 40, width: 44, height: 46, zIndex: 4 }} />}
          {parcel && <Pressable accessibilityLabel="Open the box" onPress={trip} style={{ position: 'absolute', left: X + size * 0.4, top: Y - 58, zIndex: 5 }}><Image source={BOX_IMAGES.iso} style={{ width: 66, height: 60 }} resizeMode="contain" /></Pressable>}
          <View pointerEvents="none" style={{ ...StyleSheet.absoluteFillObject, zIndex: 6 }}>{bits.map((b) => <Drift key={b.id} {...b} />)}</View>
          {/* its name, how much it loves you, and what is on its mind */}
          {!run && !going && (
            <View pointerEvents="none" style={{ position: 'absolute', left: X - 130, width: 260, top: tagTop, alignItems: 'center', zIndex: 7 }}>
              <View style={s.tag}><View style={{ flexDirection: 'row', alignItems: 'center', gap: 8 }}><T size={17}>{name}</T><Hearts n={hearts} size={14} /></View><T size={13.5} color={SOFT}>{word ?? mood}</T></View>
            </View>
          )}
          {going && signs.map(([to, q], i) => {
            const side = i - 1, x = clamp(X, 290, sw - 290) + side * 184;      // three signs in a row over its head
            return (
              <Pressable key={to} accessibilityLabel={q.name} onPress={() => send(to, side || (X > sw / 2 ? 1 : -1))} style={({ pressed }) => [s.sign, { left: x - 84, top: Math.max(8, Y - size - 88), transform: [{ scale: pressed ? 0.95 : 1 }] }]}>
                <T size={16.5}>{q.name}</T><T size={12.5} color={SOFT}>{`${q.hours} hours, ${q.gives}`}</T>{q.loves === sp && <T size={12.5} color="#4c7a34">{`${name}’s favourite`}</T>}
              </Pressable>
            );
          })}
          <View style={s.bar}>
            {!away && <Slot label="Ball" onHold={() => throwBall({ x: X, y: Y - size * 0.6 })} {...pull('ball', throwBall)}><Image source={BALL} style={{ width: 36, height: 36 }} resizeMode="contain" /></Slot>}
            <ScrollView horizontal showsHorizontalScrollIndicator={false} style={{ flex: 1 }} contentContainerStyle={{ gap: 6, alignItems: 'center' }}>
              {!away && cupboard.map((k) => {
                const no = whyNot(p, petKey, k, now), wash = SCRUB.includes(k);
                return <Slot key={k} label={itemOf(k).name} count={p.pantry[k]} on={inHand === k} onHold={() => { if (no) { tell(no); playSfx(SFX.nope, 0.5); } else if (wash) { setInHand(inHand === k ? null : k); playSfx(SFX.tap, 0.6); } else feed(k); }}
                  {...pull(k, (q) => { if (!wash && onPet(q, 40)) feed(k); else if (wash && no) tell(no); })} style={no && { opacity: 0.45 }}><Image source={careImage(k)} style={{ width: 40, height: 42 }} resizeMode="contain" /></Slot>;
              })}
              {!away && cupboard.length === 0 && <T size={14} color={SOFT} style={{ marginLeft: 8 }}>Food, treats and soap from the pet shop wait here.</T>}
            </ScrollView>
            {!away && <Slot label="Adventure" on={going} onHold={trip}><Image source={parcel ? BOX_IMAGES.iso : UI.i_map.src} style={{ width: 44, height: 44 }} resizeMode="contain" /></Slot>}
          </View>
          {(held || null) && <Image pointerEvents="none" source={held.key === 'ball' ? BALL : careImage(held.key)} resizeMode="contain" style={{ position: 'absolute', left: held.x - 24, top: held.y - 30, width: held.key === 'ball' ? 32 : 48, height: held.key === 'ball' ? 32 : 50, zIndex: 60 }} />}
        </>
      )}
    </View>
  );
}
const s = StyleSheet.create({
  root: { ...StyleSheet.absoluteFillObject, zIndex: 300, userSelect: 'none' },
  tag: { backgroundColor: '#fdf0d6', borderRadius: 16, paddingHorizontal: 14, paddingVertical: 4, alignItems: 'center' },
  sign: { position: 'absolute', width: 168, alignItems: 'center', backgroundColor: '#fdf0d6', borderRadius: 14, borderWidth: 2, borderColor: '#5a3418', paddingVertical: 6, zIndex: 8 },
  bar: { position: 'absolute', left: 0, right: 0, bottom: 0, height: BAR, flexDirection: 'row', alignItems: 'center', gap: 8, paddingHorizontal: 14, backgroundColor: '#fdf0d6', borderTopLeftRadius: 20, borderTopRightRadius: 20, zIndex: 40 },
});
