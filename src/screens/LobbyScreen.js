import React, { useState, useEffect, useRef } from 'react';
import { Image, Animated, Easing, StyleSheet } from 'react-native';
import { View, TouchableOpacity } from '../components/Frame';
import { LOBBY_BG, BUTLER } from '../engine/assets';
import ScreenHud from '../components/ScreenHud';
import InventoryOverlay from '../components/InventoryOverlay';
import Goose from '../components/Goose';
import Bubble from '../components/Bubble';
import MapTag from '../components/MapTag';
import PottedArt, { pottedLayout } from '../components/PottedArt';

// The lobby picture is 1366×768 (tools/art/lobby.py). Tap areas, as pixels of it.
const IMG_W = 1366, IMG_H = 768;
const STAIRS = { x0: 935, y0: 100, x1: 1366, y1: 640 };
const DOOR = { x0: 62, y0: 45, x1: 285, y1: 700 };
const BOXES = { x0: 364, y0: 256, x1: 620, y1: 392 };
const LAMP = { x: 864, y: 345 }, BELL = { x: 810, y: 394 };
const PLANTS = [[588, 602, 'hydrenga', 2, 62], [946, 602, 'hydrenga', 2, 62]];   // a matching pair, one each side of the desk
//   // x, foot, flower, pot, pot width
// The butler stands behind the reception desk (picture pixels): centre x, where his feet would be, his height,
// and the desk's top edge, where he is cut off so the desk hides his legs.
const BUTLER_AT = { x: 738, feet: 553, h: 268, desk: 399 };   // a grown man behind a ~1 m desk: head to waist show
const LINES = [
  { pose: 'wave',    text: 'Welcome home! The flats are up the stairs.' },
  { pose: 'pointR',  text: 'Mind the stairs, and do mind Gooseberry.' },
  { pose: 'clip',    text: 'No post for you today, I am afraid.' },
  { pose: 'offer',   text: 'Take your time. I am always here at the desk.' },
  { pose: 'tip',     text: 'Anything you need, just ask.' },
];
const GOOSE_FLOOR = { x0: 170, x1: 1100, y0: 668, y1: 742 };   // the open floor in front of the desk (picture pixels)
const px = (r, sw, sh) => ({ position: 'absolute', left: (r.x0 / IMG_W) * sw, top: (r.y0 / IMG_H) * sh, width: ((r.x1 - r.x0) / IMG_W) * sw, height: ((r.y1 - r.y0) / IMG_H) * sh });

export default function LobbyScreen({ navigation }) {
  const [box, setBox] = useState({ w: 0, h: 0 });
  const [invOpen, setInvOpen] = useState(false);
  const [line, setLine] = useState(0);
  const [pose, setPose] = useState('wave');
  const [lit, setLit] = useState(true);
  const [nudge, setNudge] = useState({});
  const ding = useRef(new Animated.Value(0)).current;
  const sw = box.w, sh = box.h, u = sh / IMG_H;

  useEffect(() => { const t = setTimeout(() => setPose('idle'), 2200); return () => clearTimeout(t); }, []);

  const say = (n) => { setLine(n); setPose(LINES[n].pose); };
  const ring = () => { ding.setValue(0); Animated.timing(ding, { toValue: 1, duration: 500, easing: Easing.out(Easing.quad), useNativeDriver: true }).start(); say(3); };
  const talk = () => { const n = (line + 1) % LINES.length; setLine(n); setPose(LINES[n].pose); };

  return (
    <View style={styles.root} onLayout={(e) => setBox({ w: e.nativeEvent.layout.width, h: e.nativeEvent.layout.height })}>
      <Image source={LOBBY_BG} style={styles.bg} resizeMode="stretch" />

      {sw > 0 && (
        <>
          {/* the staircase leads up to the three floors */}
          <TouchableOpacity activeOpacity={1} onPress={() => navigation.navigate('Building')} style={px(STAIRS, sw, sh)} />
          <View pointerEvents="none" style={{ position: 'absolute', left: (1012 / IMG_W) * sw, width: (240 / IMG_W) * sw, top: (214 / IMG_H) * sh, alignItems: 'center' }}><MapTag label="Upstairs" u={sh / 768} /></View>
          <View pointerEvents="none" style={{ position: 'absolute', left: (74 / IMG_W) * sw, width: (200 / IMG_W) * sw, top: (84 / IMG_H) * sh, alignItems: 'center' }}><MapTag label="Town" u={sh / 768} delay={200} /></View>
          <TouchableOpacity activeOpacity={1} onPress={() => say(2)} style={px(BOXES, sw, sh)} accessibilityLabel="Letter boxes" />

          {/* the goose wanders the lobby floor */}
          <Goose k={sw / IMG_W} bounds={GOOSE_FLOOR} imgH={IMG_H} base={0.42} />

          {/* the butler, behind the desk: his legs are cut off at the desk's top edge */}
          <View pointerEvents="none" style={{ position: 'absolute', left: 0, top: 0, width: sw, height: (BUTLER_AT.desk / IMG_H) * sh, overflow: 'hidden' }}>
            {/* every pose stays loaded, so he never blinks out when he changes */}
            {['idle', ...LINES.map((q) => q.pose)].map((q) => (<Image key={q} source={BUTLER[q].src} resizeMode="contain" style={{ position: 'absolute', opacity: q === pose ? 1 : 0, left: ((BUTLER_AT.x - (BUTLER_AT.h * BUTLER[q].w / BUTLER[q].h) / 2) / IMG_W) * sw, top: ((BUTLER_AT.feet - BUTLER_AT.h) / IMG_H) * sh, width: ((BUTLER_AT.h * BUTLER[q].w / BUTLER[q].h) / IMG_W) * sw, height: (BUTLER_AT.h / IMG_H) * sh }} />))}
          </View>
          <TouchableOpacity activeOpacity={1} onPress={talk} style={{ position: 'absolute', left: ((BUTLER_AT.x - 130) / IMG_W) * sw, top: ((BUTLER_AT.feet - BUTLER_AT.h) / IMG_H) * sh, width: (260 / IMG_W) * sw, height: ((BUTLER_AT.desk - BUTLER_AT.feet + BUTLER_AT.h) / IMG_H) * sh }} />
          <Bubble width={(300 / IMG_W) * sw} text={LINES[line].text} style={{ left: ((BUTLER_AT.x - 0.78 * 300 - 26) / IMG_W) * sw, top: ((BUTLER_AT.feet - BUTLER_AT.h - 160) / IMG_H) * sh }} />
          {/* the desk lamp switches on and off, the bell calls the butler, the plants rustle */}
          {lit && [96, 66, 38].map((r) => <View key={r} pointerEvents="none" style={{ position: 'absolute', left: (LAMP.x / IMG_W) * sw - r * u, top: (LAMP.y / IMG_H) * sh - r * u, width: 2 * r * u, height: 2 * r * u, borderRadius: r * u, backgroundColor: '#ffdf8e', opacity: 0.13 }} />)}
          <TouchableOpacity activeOpacity={1} onPress={() => setLit(!lit)} accessibilityLabel="Lamp" style={{ position: 'absolute', left: (LAMP.x / IMG_W) * sw - 38 * u, top: (LAMP.y / IMG_H) * sh - 30 * u, width: 76 * u, height: 92 * u }} />
          <Animated.View pointerEvents="none" style={{ position: 'absolute', left: (BELL.x / IMG_W) * sw - 24 * u, top: (BELL.y / IMG_H) * sh - 24 * u, width: 48 * u, height: 48 * u, borderRadius: 24 * u, borderWidth: 2, borderColor: '#ffe7a8', opacity: ding.interpolate({ inputRange: [0, 0.02, 1], outputRange: [0, 0.9, 0] }), transform: [{ scale: ding.interpolate({ inputRange: [0, 1], outputRange: [0.4, 1.7] }) }] }} />
          <TouchableOpacity activeOpacity={1} onPress={ring} accessibilityLabel="Bell" style={{ position: 'absolute', left: (BELL.x / IMG_W) * sw - 36 * u, top: (BELL.y / IMG_H) * sh - 36 * u, width: 72 * u, height: 64 * u }} />
          {PLANTS.map(([x, y, plant, pot, w], i) => {
            const potW = w * u, L = pottedLayout(pot, plant, 3, potW);
            return <TouchableOpacity key={i} activeOpacity={1} onPress={() => setNudge((n) => ({ ...n, [i]: (n[i] || 0) + 1 }))} style={{ position: 'absolute', left: (x / IMG_W) * sw - L.anchorX, top: (y / IMG_H) * sh - L.anchorBottom }}><PottedArt layout={L} potW={potW} seed={i + 4} nudge={nudge[i]} /></TouchableOpacity>;
          })}
          {/* the front door goes back out to the map */}
          <TouchableOpacity activeOpacity={1} onPress={() => navigation.navigate('Map')} style={px(DOOR, sw, sh)} />
        </>
      )}

      <ScreenHud sw={sw} sh={sh} onInventory={() => setInvOpen(true)} />
      {invOpen && <InventoryOverlay onClose={() => setInvOpen(false)} onPick={() => setInvOpen(false)} />}
    </View>
  );
}

const styles = StyleSheet.create({
  root: { flex: 1, backgroundColor: '#1a1208' },
  bg: { position: 'absolute', top: 0, left: 0, right: 0, bottom: 0, width: '100%', height: '100%' },
});
