import React, { useState, useRef, useEffect } from 'react';
import {
  View, Text, Image, TouchableOpacity, Pressable, StyleSheet, TextInput, Animated, Easing, Platform,
} from 'react-native';
import { useGame } from '../context/GameContext';
import { PETSHOP_STATES, ORDER_ART, ORDER_ART as  PET_IMAGES, UI_IMAGES } from '../engine/assets';
import { PETS, ROOM_NAMES, playerLevel } from '../constants/gameData';
import InventoryOverlay from '../components/InventoryOverlay';
import CoinHUD from '../components/CoinHUD';
import ScreenHud from '../components/ScreenHud';
import PetSprite from '../components/PetSprite';
import { AdoptModal } from '../components/PetCard';
import PetTag from '../components/PetTag';
import { View as Card } from '../components/Frame';
import { MapTagButton } from '../components/MapTag';
import { PixelText, PixelPanel, PixelButton, COLORS, PIXEL_FONT } from '../components/Pixel';

// Pets were laid out in Plopper on a 1376×768 canvas with the bg STRETCHED to
// fill it. To match exactly, we render the bg stretched and position pets as
// fractions of the full screen (x/1376, y/768) — no cover-crop.
const PLOPPER_W = 1376;
const PLOPPER_H = 768;

// ── Pet positions in petshop.png — base 1376×768 coords, sprite CENTER anchor ─
// Laid out visually in Plopper. x/y = center, w = width (base px), flip = mirror,
// z = stack order (low = back). Projected to screen via projectPoint/projectSize.
// The painted shop (1677x938) has two arches on the right; tap one to walk through.
const ART_W = 1677, ART_H = 938;
// The player level at which each arch opens (until then it is faded and cannot be entered).
const LOCK_TITLE = 'Not unlocked yet';
const ARCH_LEVEL = { food: 1, foster: 1 };   // both open from the start for now (was 2 and 3)
const ARCHES = [
  { id: 'foster', go: 'Foster', title: 'The Foster Home', sub: 'home', level: ARCH_LEVEL.foster, x0: 1262, y0: 52, x1: 1446, y1: 592 },
  { id: 'food', go: 'PetFood', title: 'The Pet Food aisle', sub: 'aisle', level: ARCH_LEVEL.food, x0: 1462, y0: 8, x1: 1677, y1: 600 },
];

// where each pet for sale lives in the shop. size = its height when it sits; pose = it stays like this because its bed is small
export const SHOP_PETS = [
  { key: 'tiger', x: 765, y: 212, w: 106, h: 106, size: 112, flip: false, z: 0, pose: 'sit' },
  { key: 'milk', x: 690, y: 520, w: 106, h: 106, size: 112, flip: false, z: 1, pose: 'rest' },
  { key: 'ebonyandivory', x: 573, y: 342, w: 168, h: 99, size: 104, flip: false, z: 2, pose: 'rest' },
  { key: 'george', x: 372, y: 375, w: 106, h: 106, size: 112, flip: false, z: 3 },
  { key: 'martin', x: 262, y: 376, w: 118, h: 118, size: 124, flip: true, z: 4 },
  { key: 'aki', x: 440, y: 457, w: 142, h: 142, size: 150, flip: false, z: 5 },
  { key: 'storm', x: 1180, y: 458, w: 163, h: 163, size: 172, flip: false, z: 6 },
  { key: 'brownie', x: 921, y: 504, w: 112, h: 112, size: 118, flip: false, z: 7 },
  { key: 'cherry', x: 1255, y: 557, w: 110, h: 110, size: 116, flip: false, z: 8, pose: 'rest' },
  { key: 'koazy', x: 262, y: 584, w: 122, h: 122, size: 128, flip: false, z: 9 },
  { key: 'oreo', x: 1140, y: 694, w: 116, h: 116, size: 122, flip: false, z: 10 },
];



// ── Main screen ───────────────────────────────────────────────────────────────
export default function PetShopScreen({ navigation }) {
  const { state } = useGame();
  const [hovered, setHovered] = useState(null);
  const [selected, setSelected] = useState(null); // petKey of open popup
  const [invOpen, setInvOpen] = useState(false);
  const [box, setBox] = useState({ w: 0, h: 0 });
  const sw = box.w, sh = box.h;
  const level = playerLevel(state.player);
  const [opening, setOpening] = useState(null);       // 'food' | 'foster' while that door is opening
  // the painted "not unlocked" banner that slides up from the bottom
  const [lockMsg, setLockMsg] = useState(null);
  const lockAnim = useRef(new Animated.Value(0)).current;
  const showLock = (m) => {
    setLockMsg(m); lockAnim.setValue(0);
    Animated.timing(lockAnim, { toValue: 1, duration: 260, easing: Easing.out(Easing.back(1.3)), useNativeDriver: false }).start();
    timers.current.push(setTimeout(() => Animated.timing(lockAnim, { toValue: 0, duration: 300, useNativeDriver: false }).start(() => setLockMsg(null)), 2600));
  };
  const openFade = useRef(new Animated.Value(0)).current;
  const timers = useRef([]);
  useEffect(() => () => timers.current.forEach(clearTimeout), []);
  useEffect(() => { setOpening(null); openFade.setValue(0); }, []);
  const tapDoor = (a) => {
    if (opening) return;
    if (level < a.level) {
      showLock({ title: LOCK_TITLE, sub: `${a.title} opens at level ${a.level}.` });
      return;
    }
    setOpening(a.id === 'food' ? 'food' : 'foster');
    openFade.setValue(0);
    Animated.timing(openFade, { toValue: 1, duration: 380, useNativeDriver: false }).start();
    timers.current.push(setTimeout(() => { navigation.navigate(a.go); timers.current.push(setTimeout(() => { setOpening(null); openFade.setValue(0); }, 400)); }, 750));
  };
  const ownedPets = state.player.ownedPets ?? [];
  const petNames = state.player.petNames ?? {};

  return (
    <View style={styles.root} onLayout={(e) => setBox({ w: e.nativeEvent.layout.width, h: e.nativeEvent.layout.height })}>
      <Image source={PETSHOP_STATES.closed} style={styles.bg} resizeMode="stretch" />
      {/* hovering a door that can be opened pushes it ajar (its open picture shows faintly) */}
      {hovered && !opening && ARCHES.some((a) => a.id === hovered && level >= a.level) && (
        <Image source={PETSHOP_STATES[hovered]} style={[styles.bg, { opacity: 0.4 }]} resizeMode="stretch" pointerEvents="none" />
      )}
      {/* the door you tapped swings open: its open picture fades in over the shut one */}
      {opening && (
        <Animated.Image source={PETSHOP_STATES[opening]} style={[styles.bg, { opacity: openFade }]} resizeMode="stretch" pointerEvents="none" />
      )}

      {SHOP_PETS.filter((p) => !ownedPets.includes(p.key)).map(({ key, x, y, w, h, size, pose, flip, z }) => {
        const cx = (x / PLOPPER_W) * sw;
        const cy = (y / PLOPPER_H) * sh;
        const spriteW = (w / PLOPPER_W) * sw;
        const spriteH = (h / PLOPPER_H) * sh;
        const adopted = ownedPets.includes(key);
        return (
          <Pressable
            key={key}
            style={{ position: 'absolute', left: cx - spriteW / 2, top: cy - spriteH / 2, width: spriteW, height: spriteH, zIndex: hovered === key ? 99 : z }}
            onHoverIn={() => setHovered(key)}
            onHoverOut={() => setHovered((h) => (h === key ? null : h))}
            onPress={() => setSelected(key)}
          >
            <PetSprite petKey={key} w={spriteW} h={spriteH} size={(size / PLOPPER_H) * sh} pose={pose || 'sit'} flip={flip} shadow />
            <View style={styles.tagWrap} pointerEvents="none">
              <PetTag show={hovered === key} label={adopted ? (petNames[key] ?? PETS[key].name).toUpperCase() : 'ADOPT'} />
            </View>
          </Pressable>
        );
      })}

      <CoinHUD />
      <ScreenHud
        sw={sw} sh={sh}
        onMap={() => navigation.navigate('Map')}
        onInventory={() => setInvOpen(true)}
      />

      {/* the two arches on the right: the Foster Home and the Pet Food aisle */}
      {sw > 0 && ARCHES.map((a) => {
        const on = hovered === a.id;
        const locked = level < a.level;
        return (
          <Pressable
            key={a.id}
            style={{ position: 'absolute', left: (a.x0 / ART_W) * sw, top: (a.y0 / ART_H) * sh, width: ((a.x1 - a.x0) / ART_W) * sw, height: ((a.y1 - a.y0) / ART_H) * sh, zIndex: 0 }}
            onHoverIn={() => setHovered(a.id)}
            onHoverOut={() => setHovered((h) => (h === a.id ? null : h))}
            onPress={() => tapDoor(a)}
          >
          </Pressable>
        );
      })}
      <MapTagButton label="Foster room" x={1112} y={120} box={box} onPress={() => tapDoor(ARCHES[0])} />
      <MapTagButton label="Pet food" x={1292} y={176} box={box} onPress={() => tapDoor(ARCHES[1])} />

      {lockMsg && sw > 0 && (
        <Animated.View pointerEvents="none" style={{
          position: 'absolute', left: (sw - sw * 0.62) / 2, bottom: sh * 0.06, width: sw * 0.62, alignItems: 'center', zIndex: 120,
          opacity: lockAnim, transform: [{ translateY: lockAnim.interpolate({ inputRange: [0, 1], outputRange: [40, 0] }) }],
        }}>
          <Card frame="panel" style={{ paddingVertical: 10, paddingHorizontal: 22, minHeight: 86, alignItems: 'center', justifyContent: 'center' }}>
            <Text style={styles.lockTitle} numberOfLines={1}>{lockMsg.title}</Text>
            <Text style={styles.lockSub} numberOfLines={2}>{lockMsg.sub}</Text>
          </Card>
        </Animated.View>
      )}

      {selected && <AdoptModal petKey={selected} onClose={() => setSelected(null)} />}

      {invOpen && (
        <InventoryOverlay onClose={() => setInvOpen(false)} onPick={() => setInvOpen(false)} />
      )}
    </View>
  );
}

const styles = StyleSheet.create({
  root: { flex: 1, backgroundColor: '#1a1200' },
  bg: { position: 'absolute', top: 0, left: 0, right: 0, bottom: 0, width: '100%', height: '100%' },

  // Sign floating above each pet (centred, overflowing the sprite box upward)
  tagWrap: { position: 'absolute', left: -40, right: -40, top: -22, alignItems: 'center', zIndex: 50 },

  archLocked: { position: 'absolute', left: 0, top: 0, right: 0, bottom: 0, borderTopLeftRadius: 999, borderTopRightRadius: 999, backgroundColor: 'rgba(252,238,196,0.62)' },
  lockTitle: { fontFamily: Platform.select({ web: 'PottedSerif', default: 'PottedSerif' }), fontSize: 17.5, color: '#4a2a10', textAlign: 'center' },
  lockSub: { fontFamily: Platform.select({ web: 'PottedSerif', default: 'PottedSerif' }), fontSize: 12, color: '#7a5030', textAlign: 'center', marginTop: 2 },

  modalOverlay: {
    ...StyleSheet.absoluteFillObject, backgroundColor: 'rgba(0,0,0,0.65)',
    alignItems: 'center', justifyContent: 'center', zIndex: 200,
  },
  modal: { alignItems: 'center', width: 320 },
  header: { flexDirection: 'row', alignItems: 'center', alignSelf: 'stretch', marginBottom: 12, gap: 10 },
  modalClose: { width: 34, height: 34 },
  floorShadow: { position: 'absolute', bottom: 2, width: 100, height: 12, borderRadius: 50, backgroundColor: 'rgba(90,52,16,0.28)' },
  priceRow: { flexDirection: 'row', alignItems: 'center', gap: 8 },
  portrait: { alignItems: 'center', justifyContent: 'center' },
  btnRow: { flexDirection: 'row', alignItems: 'center', justifyContent: 'center', gap: 8, flexWrap: 'wrap' },
  chip: { paddingHorizontal: 10 },
  perk: { alignSelf: 'stretch', marginTop: 12, paddingLeft: 10, paddingVertical: 4, borderLeftWidth: 4, borderLeftColor: COLORS.gold },
  buyRow: { alignSelf: 'stretch', flexDirection: 'row', alignItems: 'center', gap: 14, marginTop: 14 },
  sectionLabel: { alignSelf: 'stretch', marginTop: 14, marginBottom: 8 },
  roomRow: { alignSelf: 'stretch', flexDirection: 'row', justifyContent: 'space-between' },
  roomCard: { alignItems: 'center', width: 66 },
  roomThumbWrap: { width: 62, height: 44, borderRadius: 4, overflow: 'hidden', borderWidth: 3, borderColor: 'transparent', alignItems: 'center', justifyContent: 'center' },
  roomThumb: { width: '100%', height: '100%' },
  tuck: { backgroundColor: 'rgba(90,52,16,0.55)' },
  roomOn: { borderColor: COLORS.green, backgroundColor: COLORS.green },
  linkRow: { alignSelf: 'stretch', flexDirection: 'row', justifyContent: 'space-between', marginTop: 16, paddingHorizontal: 4 },
  input: {
    marginTop: 12, marginBottom: 14, minWidth: 220, textAlign: 'center',
    fontFamily: 'Nunito', fontSize: 11, color: '#5a3410',
    backgroundColor: COLORS.cream, borderWidth: 3, borderColor: COLORS.creamEdge, borderRadius: 4,
    paddingVertical: 10, paddingHorizontal: 12,
    outlineStyle: 'none',
  },
});

export { AdoptModal };
