import React, { useState, useRef, useEffect, useMemo } from 'react';
import { Text, Image, Pressable, ScrollView, Animated, Easing, StyleSheet } from 'react-native';
import { View, TouchableOpacity } from '../components/Frame';
import { stagePan } from '../engine/stage';
import { useGame } from '../context/GameContext';
import { GROUND_SHADOW } from '../engine/assets';
import { UI } from '../engine/ui';
import { HOME_ROOMS, ROOM_NAMES, roomKey } from '../engine/homes';
import { depthScale, clampToFloor, clampToWall, PX_PER_M } from '../engine/aptGeometry';
import { onSide, SLANT, wallsFor } from '../engine/wallSpots';
import { DECOR, COLOURS, DECOR_TABS, DECOR_START_Y, HANG_Y, STANDS, STAND_ORDER, standOf } from '../engine/decor';
import PottedArt, { pottedLayout } from '../components/PottedArt';
import HangingArt, { hangingBox } from '../components/HangingArt';
import PaintedButton from '../components/PaintedButton';
import MapTag from '../components/MapTag';
import CoinHUD from '../components/CoinHUD';
import ScreenHud from '../components/ScreenHud';
import InventoryOverlay from '../components/InventoryOverlay';
import RoomPets from '../components/RoomPets';
import Goose from '../components/Goose';
import PetCare from '../components/PetCare';
import useThings from '../components/useThings';
import CustomerSprite from '../components/CustomerSprite';
import GoalsSheet, { GoalsButton } from '../components/GoalsSheet';
import { T, Hearts, Coins } from '../components/Sheet';
import { useToast } from '../components/Toast';
import { playSfx } from '../engine/audio';
import { SFX } from '../engine/assets';
import { priceOf, nameOf, pictureUp, scaleAt, isShelf, cosiness, isSmall, topSpot, tableUnder, settle, settleWall, headFor, USE, GLOWS, GLOW, PERCH, openFloor, PAPER_PRICE, PLANT_FLOWERS } from '../engine/house';
import { dealsOf, dealPrice } from '../engine/deals';
import { STARTERS } from '../engine/starters';
import { WALLPAPERS, PAPERS } from '../engine/wallpapers';
import { gardenName } from '../engine/gardens';
import BuildBar, { BAR, Slot, PiecePic, Puff, TOOL_PIC } from '../components/BuildBar';
import { runsOf, mainPaper, STRIPS } from '../engine/walls';
import Hint from '../components/Hint';
import { useBack } from '../engine/back';

const HEAD = 'PottedSerif';
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const TRAY = 124;
const GLOW_PIC = require('../../assets/ui/glow.webp');
const FINDS = { id: 'finds', label: 'Today’s finds' };
const hasUse = (def) => !!(def && def.furniture && USE[def.type]);
const PPM = 120;                                // furniture pictures are drawn at 120 pixels to the metre

// Where a piece sits: its box, and the point in that box that stands on (x, y).
function frameOf(def, item, H, d) {
  const size = (def.size || 0) * H * (item.scale || 1) * d * (item.on && !def.furniture ? 0.52 : 1);      // a plant for a shelf or a table is a little one
  if (def.views) {
    const v = def.views[(def.kind === 'wall' ? 0 : item.turn || 0) % def.views.length];
    const s = (PX_PER_M * H / PPM) * (item.scale || 1) * d;
    const [img, w, h, cx, cy, ox, oy, mw, mh] = v;
    if (def.kind === 'wall') return { img, w: w * s, h: h * s, ax: (ox + mw / 2) * s, ay: (oy + mh / 2) * s, half: (mw / 2) * s, up: (mh / 2) * s };
    const front = Math.max(2, oy + mh - cy);
    return { img, w: w * s, h: h * s, ax: cx * s, ay: cy * s, half: (mw / 2) * s, up: def.rug ? (mh / 2) * s : front * 0.75 * s };
  }
  if (def.plant) {
    const potW = size * 0.55, L = pottedLayout(item.pot || 4, def.plantKey, 3, potW), stand = item.on ? null : STANDS[standOf(item)];
    const sw = stand ? stand.w * potW * 1.5 : 0, sh = sw * (stand ? stand.ratio : 0);
    const h = L.boxH + sh * 0.94;
    return { L, potW, stand, sw, sh, w: L.boxW, h, ax: L.anchorX, ay: h - 3, half: potW / 2, up: 6 };
  }
  if (def.hang) { const b = hangingBox(item.pot || 'macrame', size); return { hang: size, w: b.w, h: b.h, ax: b.w / 2, ay: size / 2, half: b.w / 2, up: 0 }; }
  if (def.vase) return { img: def.img, w: size * def.aspect, h: size, ax: size * def.aspect / 2, ay: size * 0.94, half: size * def.aspect / 2, up: size * 0.08, shade: true };
  return { img: def.img, w: size, h: size, ax: size / 2, ay: size / 2, half: size / 2, up: size / 2 };
}

// Where a doorway leads, as its sign says it. Gardens are signed the same way in the house and in the flats.
const signOf = (d, aptId) => (d.to.startsWith('garden') ? gardenName(Number(d.to.slice(6))) : d.to === 'out' && aptId === 'home' ? 'Town' : ROOM_NAMES[d.to]);

// The wallpaper you chose, laid exactly over the papered parts of the room's picture (or of the room seen through a doorway).
function PaperLayer({ id, paper, W, H }) {
  return runsOf(paper).map(([name, a, b]) => {
    const q = WALLPAPERS[id]?.[name]; if (!q) return null;
    const [src, x, y, w, h] = q, st = (w * W) / STRIPS;
    return (
      <View key={a} pointerEvents="none" style={{ position: 'absolute', left: x * W + a * st, top: y * H, width: (b - a) * st + (b < STRIPS ? 0.6 : 0), height: h * H, overflow: 'hidden' }}>
        <Image source={src} resizeMode="stretch" style={{ position: 'absolute', left: -a * st, top: 0, width: w * W, height: h * H }} />
      </View>
    );
  });
}

// Where a thing may be: held inside the floor, the wall or the ceiling, whichever it belongs to.
function hold(room, item, def, f, W, H, nx, ny) {
  if (def.kind === 'floor') return isSmall(def) ? { x: clamp(nx, 0.03, 0.97), y: clamp(ny, 0.25, 0.985) } : clampToFloor(room, nx, ny, f.up / H, (f.half * 0.9) / W);
  if (def.kind === 'wall') return clampToWall(room, nx, ny, f.up / H, f.half / W, !def.painting, headFor(room, def));
  return { x: clamp(nx, 0.04, 0.96), y: clamp(ny, HANG_Y[0], HANG_Y[1]) };
}
// Where a thing standing on another one is, in the room.
function standing(room, item, base, W, H) {
  const t = topSpot(base, item.spot ?? { x: 0, y: 0 }); if (!t) return { x: base.x, y: base.y };
  const m = PX_PER_M * scaleAt(room, base); return { x: base.x + (t.right * m * H) / W, y: base.y - t.up * m };
}

// The next room seen through an open arch: its own furniture, small, where it really stands.
function Glimpse({ d, to, items, W, H }) {
  const [x0, y0, x1, y1, ox, oy, k] = d.view, art = HOME_ROOMS[to], nH = H * k, nW = nH * art.w / art.h, w = (x1 - x0) * W;
  return (
    <View pointerEvents="none" style={{ position: 'absolute', left: x0 * W, top: y0 * H, width: w, height: (y1 - y0) * H, overflow: 'hidden', borderTopLeftRadius: w * 0.4, borderTopRightRadius: w * 0.4, zIndex: 2 }}>
      <View style={{ position: 'absolute', left: (ox - x0) * W, top: (oy - y0) * H, width: nW, height: nH }}>
        {items.filter((it) => !it.on).map((it) => <Placed key={it.id} room={to} item={it} W={nW} H={nH} kids={items.filter((k) => k.on === it.id)} />)}
      </View>
    </View>
  );
}

// The warm light a lamp or a fire gives, laid over everything. Flames flicker a little; lamps are steady.
function Glow({ type, x, y, r, dusk }) {
  const a = useRef(new Animated.Value(1)).current, flame = type === 'fireplace' || type === 'candleset';
  useEffect(() => {
    if (!flame) return undefined;
    const to = (v, ms) => Animated.timing(a, { toValue: v, duration: ms, easing: Easing.inOut(Easing.sin), useNativeDriver: true });
    const loop = Animated.loop(Animated.sequence([to(0.78, 420), to(1, 300), to(0.86, 520), to(0.97, 380)]));
    loop.start(); return () => loop.stop();
  }, [flame]);
  return <Animated.Image source={GLOW_PIC} pointerEvents="none" style={{ position: 'absolute', left: x - r, top: y - r, width: r * 2, height: r * 2, opacity: Animated.multiply(a, dusk ? 0.62 : 0.4), zIndex: 127 }} />;
}

// One placed thing. While decorating you can drag it, and a tap picks it. The rest of the time a tap uses it.
// kids: the small things standing on this one. base: the table this one stands on, if any.
function Placed({ room, item, W, H, edit, selected, sel, onSelect, onDrop, onDragState, onUse, kids, base, ghost }) {
  const def = DECOR[item.key];
  const [pos, setPos] = useState(null);
  const start = useRef({ x: 0, y: 0 });
  const live = useRef(null);
  const lift = useRef(new Animated.Value(0)).current, wob = useRef(new Animated.Value(0)).current;
  // on a table it stands where the table is, however the table is moved or turned
  const rest = base ? standing(room, item, base, W, H) : item;
  const at = pos ?? rest, up = !!base && !pos;
  const d = def && def.kind === 'floor' ? (up ? scaleAt(room, base) : depthScale(room, at.y)) : 1;
  const f = def ? frameOf(def, item, H, d) : null;
  const small = isSmall(def);
  const fit = (nx, ny) => hold(room, item, def, f, W, H, nx, ny);
  live.current = { rest, fit, onSelect, onDrop, onDragState, W, H };
  const land = () => { lift.setValue(1); Animated.spring(lift, { toValue: 0, friction: 4, tension: 160, useNativeDriver: true }).start(); };
  const pan = useRef(stagePan({
    onStartShouldSetPanResponder: () => true,
    onMoveShouldSetPanResponder: () => true,
    onPanResponderTerminationRequest: () => false,
    onPanResponderGrant: () => { const l = live.current; start.current = { x: l.rest.x, y: l.rest.y }; l.onDragState(true); },
    onPanResponderMove: (_, g) => { if (Math.abs(g.dx) + Math.abs(g.dy) < 5) return; const l = live.current; lift.setValue(1); setPos(l.fit(start.current.x + g.dx / l.W, start.current.y + g.dy / l.H)); },
    onPanResponderRelease: (_, g) => {
      const l = live.current;
      l.onDragState(false);
      if (Math.abs(g.dx) + Math.abs(g.dy) < 5) l.onSelect(); else { const q = l.fit(start.current.x + g.dx / l.W, start.current.y + g.dy / l.H); l.onDrop(q.x, q.y, undefined, g.moveY); land(); }
      setPos(null);
    },
    onPanResponderTerminate: () => { live.current.onDragState(false); lift.setValue(0); setPos(null); },
  })).current;
  const fresh = useRef(edit).current;
  useEffect(() => { if (fresh) land(); }, []);       // something you have just put down settles into place
  if (!def) return null;
  const p = up ? rest : fit(at.x, at.y);
  const box = { position: 'absolute', left: p.x * W - f.ax, top: p.y * H - f.ay, width: f.w, height: f.h };
  const z = def.rug ? 1 : def.kind === 'floor' ? (up && isShelf(DECOR[base.key]) ? 6 : 10 + Math.round((up ? base.y : pos && small ? 1 : p.y) * 100)) : 5;
  const here = { ...item, x: p.x, y: p.y };
  const press = () => {
    wob.setValue(0); Animated.timing(wob, { toValue: 1, duration: 420, useNativeDriver: true }).start();
    onUse(item, def);
  };
  const v = def.views && def.views[(def.kind === 'wall' ? 0 : item.turn || 0) % def.views.length], q = v ? f.w / v[1] : 0;
  // on the wall that runs toward us a picture is drawn narrow and at a slant, along the lines of the room
  const slant = def.kind === 'wall' && onSide(room, p.x) ? [{ skewY: `${(Math.atan(((p.y - 0.42) * H) / ((p.x - 0.5) * W)) * 57.3).toFixed(1)}deg` }, { scaleX: SLANT }] : [];
  return (
    <>
    <Animated.View {...(edit ? pan.panHandlers : {})} pointerEvents={ghost ? 'none' : edit ? 'auto' : 'box-none'} style={{ ...box, zIndex: z, opacity: ghost ? 0.86 : 1,
      transform: [{ translateY: lift.interpolate({ inputRange: [0, 1], outputRange: [0, -7] }) }, { rotate: wob.interpolate({ inputRange: [0, 0.25, 0.5, 0.75, 1], outputRange: ['0deg', '-1.4deg', '1deg', '-0.5deg', '0deg'] }) }, ...slant] }}>
      <View pointerEvents="none" style={[StyleSheet.absoluteFill, item.flip && { transform: [{ scaleX: -1 }] }]}>
        {(f.shade || f.stand) && !up && <Image source={GROUND_SHADOW} resizeMode="stretch" style={{ position: 'absolute', left: f.ax - f.half * 1.15, top: f.h - f.half * 0.42, width: f.half * 2.5, height: f.half * 0.55 }} />}
        {f.stand && <Image source={f.stand.img} resizeMode="stretch" style={{ position: 'absolute', left: f.ax - f.sw / 2, bottom: 0, width: f.sw, height: f.sh }} />}
        {f.L && <View style={{ position: 'absolute', left: 0, top: 0 }}><PottedArt layout={f.L} potW={f.potW} shadow={!f.stand && !up} /></View>}
        {f.hang ? <HangingArt pot={item.pot || 'macrame'} plantKey={def.plantKey} stage={3} h={f.hang} /> : null}
        {f.img && <Image source={f.img} resizeMode="stretch" style={{ width: f.w, height: f.h }} />}
      </View>
      {!edit && onUse && v && !def.rug && (
        <Pressable accessibilityLabel={nameOf(def)} onPress={press} onLongPress={() => onUse(item, def, true)} style={{ position: 'absolute', left: v[5] * q, top: v[6] * q, width: v[7] * q, height: v[8] * q }} />
      )}
    </Animated.View>
    {(kids ?? []).map((k) => <Placed key={k.id} {...{ room, W, H, edit, sel, onUse }} item={k} base={here} selected={sel === k.id} onSelect={() => onSelect(k.id)} onDrop={(x, y, _, py) => onDrop(x, y, k, py)} onDragState={(on) => onDragState(on, k.id)} />)}
    {/* the picked piece can be dragged from anywhere in its frame, even when something stands in front of it */}
    {edit && selected && <View {...pan.panHandlers} accessibilityLabel="picked piece" style={{ ...box, zIndex: 128 }}><View pointerEvents="none" style={styles.ring} /></View>}
    </>
  );
}

const Round = ({ icon, onPress, label }) => (
  <TouchableOpacity activeOpacity={0.8} onPress={onPress} accessibilityLabel={label}>
    <Image source={UI[icon].src} style={{ width: 42, height: 43 }} resizeMode="contain" />
  </TouchableOpacity>
);

export default function ApartmentScreen({ navigation, route }) {
  const aptId = route?.params?.aptId ?? 'home';
  const { state, dispatch } = useGame();
  const [box, setBox] = useState({ w: 0, h: 0 });
  const [where, setWhere] = useState(route?.params?.room ?? 'living');
  useEffect(() => { const petKey = route?.params?.pet; if (petKey) { setPetOpen({ petKey }); navigation.setParams({ pet: undefined }); } }, [route?.params?.pet]);
  useEffect(() => { if (state.player.newcomer) dispatch({ type: 'WELCOMED' }); }, [state.player.newcomer]);      // from here the hints show the way; the full how-to is behind the "i" on the title
  const [edit, setEdit] = useState(false);
  const [tab, setTab] = useState('living');
  const [colour, setColour] = useState({ 1: 'green', 2: 'cream', 3: 'red' }[aptId] ?? 'red');
  const [selected, setSelected] = useState(null);
  const [tool, setToolTo] = useState({ t: 'hand' });      // what is in your hand: hand | brush (c) | roll (q) | put (key)
  const [shop, setShop] = useState(false), [pulling, setPulling] = useState(false);
  const [ghost, setGhost] = useState(null);               // the piece you are holding, shown where it would land
  const [brushC, setBrushC] = useState('red'), [rollQ, setRollQ] = useState(undefined);      // the last colour, and the last paper (none yet)
  const [puff, setPuff] = useState(null), [tip, setTip] = useState(null);      // dust where something landed; the brush under your finger
  const root = useRef(null), frame = useRef(null), hand = useRef({}), stroke = useRef(new Set()), edge = useRef(0);
  const [dragging, setDragging] = useState(null);     // the id of the piece in hand
  const [invOpen, setInvOpen] = useState(false);
  const [petOpen, setPetOpen] = useState(null);
  const [sheet, setSheet] = useState(null);      // 'goals'
  const [toast, showToast] = useToast(3000, edit ? 150 : 96);
  const [held, setHeld] = useState(false);      // the goose is being carried
  const [door, setDoor] = useState(null);       // the doorway being walked through
  const walk = useRef(new Animated.Value(0)).current;
  const scroller = useRef(null);
  const scrollX = useRef(0);
  const sw = box.w, sh = box.h;
  const home = aptId === 'home';                 // the first house: one big room, with the pets, the goose and the three garden doors
  const room = roomKey(aptId, where), art = HOME_ROOMS[room];
  const itemsIn = (key) => (state.player.apartmentItems ?? {})[key] ?? STARTERS[key] ?? [];
  const items = itemsIn(room);
  const papers = state.player.wallpaper ?? {}, paper = papers[room] ?? null;
  const ownedArt = state.player.ownedPaintings ?? [];

  // the room picture fills the screen's height (or its width, if that is bigger) and pans sideways
  const size = (a) => { const s = sw > 0 ? Math.max(sh / a.h, sw / a.w) : 1; return [a.w * s, a.h * s]; };
  const [W, H] = size(art);
  const hour = new Date().getHours(), dusk = hour >= 19 || hour < 6;
  const lift = edit && shop ? TRAY - 18 : edit || petOpen ? BAR - 14 : 0;            // slide the room up so the floor isn't hidden behind the tray

  // Walk through a doorway: step toward it, a moment of dark, then the next room fades in.
  const go = (d) => {
    if (door) return;
    setSelected(null); setGhost(null); setDoor(d);
    Animated.timing(walk, { toValue: 1, duration: 340, easing: Easing.in(Easing.quad), useNativeDriver: true }).start(() => {
      const garden = d.to.startsWith('garden');
      if (garden || d.to === 'out') {
        if (garden) { dispatch({ type: 'SET_ROOM', room: Number(d.to.slice(6)) }); navigation.navigate('Garden'); } else navigation.navigate(home ? 'Map' : 'Building');
        setEdit(false);
        setTimeout(() => { walk.setValue(0); setDoor(null); }, 60);
        return;
      }
      const from = where, next = HOME_ROOMS[roomKey(aptId, d.to)], [nw] = size(next);
      const back = next.doors.find((q) => q.to === from);
      const x = back ? clamp(((back.x0 + back.x1) / 2) * nw - sw / 2, 0, Math.max(0, nw - sw)) : 0;
      setWhere(d.to); setDoor({ in: true }); setEdit(false);
      if (DECOR_TABS.some((t) => t.id === d.to)) setTab(d.to);
      setTimeout(() => {
        scrollX.current = x;
        scroller.current && scroller.current.scrollTo({ x, animated: false });
        Animated.timing(walk, { toValue: 0, duration: 380, easing: Easing.out(Easing.quad), useNativeDriver: true }).start(() => setDoor(null));
      }, 40);
    });
  };
  useBack(edit, () => (shop ? setShop(false) : selected ? setSelected(null) : tool.t !== 'hand' ? setTool({ t: 'hand' }) : setEdit(false)));
  const zoom = door && !door.in ? 0.3 : 0.04;   // how far the step forward goes
  const ox = door && !door.in ? ((door.x0 + door.x1) / 2 - 0.5) * W : 0, oy = door && !door.in ? ((door.y0 + door.y1) / 2 - 0.5) * H : 0;
  const step = (to) => walk.interpolate({ inputRange: [0, 1], outputRange: [0, to] });

  // drop a piece: a small thing finds the table under it, anything else the nearest free floor
  const p = state.player, now = Date.now();
  const spotFor = (it, x, y) => {
    const def = DECOR[it.key];
    if (def.kind === 'wall') { const q = settleWall(room, it, x, y, items); return { x: q.x, y: q.y, full: q.full && (headFor(room, def) ? 'No clear wall for a shelf here. Try a flat or your plot' : 'There is no free wall for that here') }; }
    if (def.kind !== 'floor') return { x, y };
    if (isSmall(def)) { const t = tableUnder(room, items, it.id, x, y, it); if (t) { const base = items.find((q) => q.id === t.on); return { x, y: base.y, on: t.on, spot: t.spot, full: t.full && (isShelf(DECOR[base.key]) ? 'This shelf is full' : 'Nothing more fits on there') }; } }
    if (def.rug) return { x, y };
    const q = settle(room, { ...it, on: null }, x, y, items);
    return { x: q.x, y: q.y, full: q.full && 'There is no room for that here' };
  };
  const putAway = (id) => { dispatch({ type: 'REMOVE_APT_ITEM', aptId: room, id }); setSelected(null); playSfx(SFX.whoosh, 0.6); };
  const drop = (it, x, y, py) => {
    if (py != null && frame.current && (py - frame.current.y) / frame.current.k > sh - BAR + 6) { putAway(it.id); return; }     // let go over the bar
    const { full, ...at } = spotFor(it, x, y); if (full) { showToast(full); playSfx(SFX.nope, 0.5); return; }      // it goes back where it was
    dispatch({ type: 'MOVE_APT_ITEM', aptId: room, id: it.id, ...at }); playSfx(SFX.pop, 0.6);
  };
  // what one more of these costs right now, and why it cannot be had
  const offer = (def) => {
    const spare = p.store?.[def.key] ?? 0;
    if (def.painting) return { free: true, no: pictureUp(p, def.key) ? 'That picture is already on a wall' : null, up: pictureUp(p, def.key) };
    if (spare) return { spare };
    if (def.plantKey) { const n = p.harvestedFlowers?.[def.plantKey] ?? 0; return { flower: n, no: n < PLANT_FLOWERS ? 'Grow one of these in a garden first' : null }; }
    const full = priceOf(def), price = dealPrice(def, now, full);
    return { price, deal: price < full, no: p.coins < price ? `You need ${price - p.coins} more coins` : null };
  };
  // Using a piece at home.
  const [useIt, things] = useThings({ navigation, showToast, light: (it) => dispatch({ type: 'LIGHT_APT_ITEM', aptId: room, id: it.id }), pet: (petKey) => setPetOpen({ petKey }) });
  const use = (it, def, long) => { if (long) { setEdit(true); setSelected(it.id); return; } if (hasUse(def)) useIt(def.type, it); else playSfx(SFX.tap, 0.7); };

  // ── The thing in your hand ──
  const setTool = (t) => { setToolTo(t); setSelected(null); setTip(null); setShop(false); if (t.t === 'brush') setBrushC(t.c); if (t.t === 'roll') setRollQ(t.q); playSfx(SFX.tap, 0.5); setGhost(null); if (t.t === 'put') aim(t, null); };
  const turnOf = useRef(0);
  const measure = () => root.current?.measureInWindow?.((x, y, w) => { frame.current = { x, y, k: w ? w / sw : 1 }; });
  const spotAt = (px, py) => { const q = frame.current ?? { x: 0, y: 0, k: 1 }, sx = (px - q.x) / q.k, sy = (py - q.y) / q.k; return { sx, sy, x: (sx + scrollX.current) / W, y: (sy - (sh - H - lift)) / H }; };
  // Show the piece where it would land: on the nearest free floor, the shelf or table under it, or the wall.
  function aim(t, at) {
    const def = DECOR[t.key]; if (!def) return;
    const it = { id: 'ghost', key: t.key, kind: def.kind, turn: def.kind === 'floor' ? turnOf.current : 0, scale: 1 };
    const x0 = at ? at.x : (scrollX.current + sw / 2) / W, y0 = at ? at.y + (def.kind === 'floor' && !def.rug ? 0.02 : 0) : DECOR_START_Y[def.kind];
    const f = frameOf(def, it, H, def.kind === 'floor' ? depthScale(room, clamp(y0, 0.72, 0.98)) : 1), h = hold(room, it, def, f, W, H, x0, y0), q = spotFor(it, h.x, h.y);
    const o = offer(def), no = o.no ?? (items.length >= 40 ? 'This room is full. Put something away first' : q.full || null);
    const g = { ...it, ...q, full: undefined, no, cant: !!o.no, price: o.price, t };
    hand.current.ghost = g; setGhost(g);
  }
  const letGo = () => {
    const g = hand.current.ghost; if (!g) return;
    const def = DECOR[g.key];
    if (g.no) {      // too dear, or not grown yet: it goes back. No room just here: keep holding it and try elsewhere
      playSfx(SFX.nope, 0.5); if (!g.cant) return;
      showToast(g.no); hand.current.ghost = null; setGhost(null); setToolTo({ t: 'hand' }); return;
    }
    const { no, cant, price, t, full, ...piece } = g, id = Date.now().toString(36) + Math.floor(Math.random() * 1e4);
    dispatch({ type: 'PLACE_APT_ITEM', aptId: room, item: { ...piece, id }, now: Date.now() });
    playSfx(price ? SFX.coin : SFX.pop, 0.7);
    const base = g.on && items.find((q) => q.id === g.on), at = base ? standing(room, g, base, W, H) : g, w = frameOf(def, g, H, base ? scaleAt(room, base) : scaleAt(room, g)).half * 1.6;
    if (def.kind === 'floor') setPuff({ id, x: at.x * W, y: at.y * H, w });
    hand.current.ghost = null; setGhost(null);
    // more of the same in your bag: keep holding it. Otherwise your hands are free again.
    if ((p.store?.[g.key] ?? 0) < 2) { setToolTo({ t: 'hand' }); setSelected(id); }
  };
  // the piece on top under a point of the room
  const pieceAt = (x, y) => {
    let best = null;
    items.forEach((it) => {
      const def = DECOR[it.key]; if (!def?.furniture) return;
      const base = it.on && items.find((q) => q.id === it.on), c = base ? standing(room, it, base, W, H) : it, f = frameOf(def, it, H, base ? scaleAt(room, base) : scaleAt(room, it));
      const v = def.views[(def.kind === 'wall' ? 0 : it.turn || 0) % def.views.length], k = f.w / v[1], l = c.x * W - f.ax + v[5] * k, t = c.y * H - f.ay + v[6] * k;
      const z = def.rug ? 1 : def.kind === 'wall' ? 5 : 10 + c.y * 100 + (base ? 50 : 0);
      if (x * W >= l && x * W <= l + v[7] * k && y * H >= t && y * H <= t + v[8] * k && (!best || z > best.z)) best = { it, def, z };
    });
    return best;
  };
  const reach = (px, py) => {
    const at = spotAt(px, py); edge.current = W - sw > 4 ? (at.sx < 46 ? -1 : at.sx > sw - 46 ? 1 : 0) : 0;
    if (tool.t === 'put') { aim(tool, at); return; }
    setTip({ x: at.sx, y: at.sy });
    if (tool.t === 'brush') {
      const hit = pieceAt(at.x, at.y);
      if (hit && hit.def.set !== tool.c && !stroke.current.has(hit.it.id) && DECOR[`f_${tool.c}_${hit.def.type}`]) { stroke.current.add(hit.it.id); dispatch({ type: 'PAINT_APT_ITEM', aptId: room, id: hit.it.id, set: tool.c }); playSfx(SFX.pop, 0.6); }
    }
    if (tool.t === 'roll') {
      if (tool.q === undefined) { if (!stroke.current.size) showToast('Pick a paper first'); stroke.current.add('none'); return; }
      const q = Object.values(WALLPAPERS[room] ?? {})[0], strip = q ? Math.floor(((at.x - q[1]) / q[3]) * STRIPS) : -1;
      if (strip < 0 || strip >= STRIPS || at.y > q[2] + q[4] + 0.12 || stroke.current.has(strip)) return;
      stroke.current.add(strip);
      const own = !tool.q || (p.ownedPapers ?? []).includes(tool.q) || Object.values(papers).flat().includes(tool.q);
      if (!own && p.coins < PAPER_PRICE) { if (stroke.current.size === 1) { showToast(`You need ${PAPER_PRICE - p.coins} more coins`); playSfx(SFX.nope, 0.5); } return; }
      if (stroke.current.size === 1) playSfx(own ? SFX.whoosh : SFX.coin, 0.6);
      dispatch({ type: 'ROLL_WALL', room, strip, paper: tool.q });
    }
  };
  const reachEnd = () => { stroke.current = new Set(); edge.current = 0; setTip(null); if (tool.t === 'put') letGo(); };
  const fns = useRef({}); fns.current = { reach, reachEnd, measure, setTool, aim, spotAt, letGo, W, sw, room };
  const pan = useRef(stagePan({
    onStartShouldSetPanResponder: () => true, onMoveShouldSetPanResponder: () => true, onPanResponderTerminationRequest: () => false,
    onPanResponderGrant: (_, g) => fns.current.reach(g.x0, g.y0), onPanResponderMove: (_, g) => { hand.current.last = [g.moveX, g.moveY]; fns.current.reach(g.moveX, g.moveY); },
    onPanResponderRelease: () => fns.current.reachEnd(), onPanResponderTerminate: () => { edge.current = 0; setTip(null); },
  })).current;
  // holding something at the edge of the screen walks you along a wide room
  useEffect(() => {
    if (!edit) return undefined;
    const t = setInterval(() => {
      const l = fns.current; if (!edge.current) return;
      const x = clamp(scrollX.current + edge.current * 9, 0, l.W - l.sw); if (x === scrollX.current) return;
      scrollX.current = x; scroller.current?.scrollTo({ x, animated: false }); if (hand.current.last) l.reach(...hand.current.last);
    }, 30);
    return () => clearInterval(t);
  }, [edit]);
  const pull = (key) => ({
    onPull: () => { measure(); setPulling(shop); setTool({ t: 'put', key }); },
    onPullMove: (x, y) => { hand.current.last = [x, y]; const at = fns.current.spotAt(x, y); hand.current.over = at.sy < sh - BAR; if (hand.current.over) fns.current.aim({ t: 'put', key }, at); },
    onPullEnd: (x) => { setPulling(false); if (x != null && hand.current.over) fns.current.letGo(); },
  });
  const turnIt = () => { turnOf.current = (turnOf.current + 1) % 8; const g = hand.current.ghost; if (g) { const n = { ...g, turn: turnOf.current }; hand.current.ghost = n; setGhost(n); } playSfx(SFX.tap, 0.5); };
  const have = [
    ...Object.keys(p.store ?? {}).filter((k) => p.store[k] > 0 && DECOR[k]).map((k) => ({ def: DECOR[k], n: p.store[k] })),
    ...ownedArt.filter((k) => DECOR['w_' + k] && !pictureUp(p, 'w_' + k)).map((k) => ({ def: DECOR['w_' + k], n: 1 })),
    ...Object.values(DECOR).filter((d) => d.plantKey && (p.harvestedFlowers?.[d.plantKey] ?? 0) >= PLANT_FLOWERS && !(p.store?.[d.key] > 0)).map((d) => ({ def: d, n: p.harvestedFlowers[d.plantKey] })),
  ];

  const tabs = [FINDS, ...DECOR_TABS.filter((t) => !t.paper && t.id !== 'plants' && t.id !== 'pictures')];
  const cur = tabs.find((t) => t.id === tab) ?? tabs[1];
  const tabItems = cur === FINDS ? dealsOf(now).map((k) => DECOR[k]) : Object.values(DECOR).filter((d) => cur.match(d, colour) && !d.painting);
  const cosy = cosiness(items, room), beat = useRef(new Animated.Value(1)).current, was = useRef(null);
  useEffect(() => {        // one more heart: the hearts jump
    const w = was.current; was.current = { room, n: cosy.hearts };
    if (w && w.room === room && cosy.hearts > w.n) { beat.setValue(1.5); Animated.spring(beat, { toValue: 1, friction: 3, useNativeDriver: true }).start(); playSfx(SFX.add, 0.7); }
  }, [room, cosy.hearts]);
  const sel = selected && items.find((it) => it.id === selected), sd = sel && DECOR[sel.key];
  // soft places to curl up, best first, each with the height of its seat
  const perches = home ? ['petbed', 'sofa', 'armchair', 'bed', 'bench', 'rug', 'rugoval', 'runner', 'wingback'].flatMap((t) => items.filter((it) => !it.on && DECOR[it.key]?.type === t)).filter((it) => ![3, 4, 5].includes(it.turn || 0) || DECOR[it.key].rug).slice(0, 3).map((it) => { const m = PX_PER_M * depthScale(room, it.y) * (it.scale || 1); return { x: it.x, y: it.y - PERCH[DECOR[it.key].type] * m, m, z: 11 + Math.round(it.y * 100) }; }) : [];
  const spots = useMemo(() => (home ? openFloor(room, items, 11) : null), [home, room, items]);
  const stool = home && items.find((it) => DECOR[it.key]?.type === 'ottoman');
  const takeBack = sel && sel.paid && now - sel.bought < 600000;
  const act = (type, more) => dispatch({ type, aptId: room, id: selected, ...more });

  return (
    <View ref={root} collapsable={false} style={styles.root} onLayout={(e) => { setBox({ w: e.nativeEvent.layout.width, h: e.nativeEvent.layout.height }); }}>
      {sw > 0 && (
        <ScrollView ref={scroller} horizontal scrollEnabled={!dragging && !held} showsHorizontalScrollIndicator={false} scrollEventThrottle={16}
          onScroll={(e) => { scrollX.current = e.nativeEvent.contentOffset.x; }}
          style={StyleSheet.absoluteFill} contentContainerStyle={{ width: W, height: sh }}>
          <Animated.View style={{ position: 'absolute', left: 0, top: sh - H - lift, width: W, height: H, transform: [{ translateX: step(-ox * zoom) }, { translateY: step(-oy * zoom) }, { scale: walk.interpolate({ inputRange: [0, 1], outputRange: [1, 1 + zoom] }) }] }}>
            <TouchableOpacity activeOpacity={1} onPress={() => setSelected(null)} style={{ position: 'absolute', left: 0, top: 0 }}>
              <Image source={art.src} style={{ width: W, height: H }} resizeMode="stretch" />
              <PaperLayer id={room} paper={paper} W={W} H={H} />
              {art.doors.filter((d) => d.view).map((d) => <PaperLayer key={d.to} id={`${room}>${d.to}`} paper={mainPaper(papers[roomKey(aptId, d.to)])} W={W} H={H} />)}
            </TouchableOpacity>
            {art.doors.filter((d) => d.view).map((d) => <Glimpse key={'v' + d.to} d={d} to={roomKey(aptId, d.to)} items={itemsIn(roomKey(aptId, d.to))} W={W} H={H} />)}
            {art.doors.map((d) => (
              <TouchableOpacity key={d.to} activeOpacity={1} onPress={() => (edit ? setSelected(null) : go(d))} accessibilityLabel={signOf(d, aptId)}
                style={{ position: 'absolute', left: d.x0 * W, top: d.y0 * H, width: (d.x1 - d.x0) * W, height: (d.y1 - d.y0) * H, zIndex: 3 }} />
            ))}
            {items.filter((it) => !it.on || !items.some((q) => q.id === it.on)).map((it) => (
              <Placed key={it.id} room={room} item={it} W={W} H={H} edit={edit && tool.t === 'hand'} selected={selected === it.id} sel={selected} onUse={use} kids={items.filter((k) => k.on === it.id)}
                onSelect={(id = it.id) => { if (selected !== id) setSelected(id); else if (DECOR[items.find((q) => q.id === id)?.key]?.views && DECOR[items.find((q) => q.id === id).key].kind === 'floor') { dispatch({ type: 'TURN_APT_ITEM', aptId: room, id }); playSfx(SFX.tap, 0.5); } }}
                onDrop={(x, y, k = it, py) => drop(k, x, y, py)}
                onDragState={(d, id = it.id) => { setDragging(d ? id : null); if (d) setSelected(id); }} />
            ))}
            {/* every bit of free wall lights up while you hold something to hang */}
            {edit && (ghost || dragging) && (() => {
              const it = ghost ?? items.find((q) => q.id === dragging), def = it && DECOR[it.key]; if (def?.kind !== 'wall') return null;
              const f = frameOf(def, it, H, 1);
              return wallsFor(room, f.half / W, f.up / H, !def.painting, headFor(room, def)).map((s) => <View key={s.join()} pointerEvents="none" style={{ position: 'absolute', left: s[0] * W, top: s[2] * H, width: (s[1] - s[0]) * W, height: (s[3] - s[2]) * H, borderRadius: 10, backgroundColor: '#fff6d0', opacity: 0.34, zIndex: 4 }} />);
            })()}
            {/* the thing in your hand, already where it would land, with light on the spot */}
            {ghost && (() => {
              const def = DECOR[ghost.key], base = ghost.on && items.find((q) => q.id === ghost.on), c = base ? standing(room, ghost, base, W, H) : ghost, f = frameOf(def, ghost, H, base ? scaleAt(room, base) : scaleAt(room, ghost));
              const w = Math.max(26, f.half * 2.3), h = def.kind === 'floor' && !def.rug ? w * 0.4 : f.h * 1.12, tint = ghost.no ? '#e0705c' : '#b9e08a';
              return (
                <React.Fragment key="ghost">
                  <View pointerEvents="none" style={{ position: 'absolute', left: c.x * W - w / 2, top: c.y * H - h / 2, width: w, height: h, borderRadius: def.kind === 'floor' ? w : 14, backgroundColor: tint, opacity: 0.55, borderWidth: 2, borderColor: '#fffbe6', zIndex: base ? 6 : def.kind === 'floor' ? 9 : 4 }} />
                  <Placed key={ghost.key} room={room} item={ghost} base={base || undefined} W={W} H={H} ghost />
                  {(ghost.price || ghost.no) && <View pointerEvents="none" style={[styles.tag, { left: clamp(c.x * W - 150, scrollX.current + 4, scrollX.current + sw - 304), top: Math.max(H * 0.12, c.y * H - f.ay - 28) }]}><View style={styles.tagIn}>{ghost.no && !(ghost.price && ghost.cant) ? <T size={13} color="#a33c2c">{ghost.no}</T> : <Coins n={ghost.price} size={14} color={ghost.no ? '#a33c2c' : '#8a5a10'} />}</View></View>}
                </React.Fragment>
              );
            })()}
            {puff && <Puff key={puff.id} {...puff} />}
            {home && !edit && !petOpen && <Hint screen="home" line={false} spots={Object.fromEntries(['pot', 'seed', 'water', 'pick', 'deliver'].map((id) => { const d = art.doors.find((q) => q.to === (id === 'deliver' ? 'out' : 'garden1')); return [id, { x: ((d.x0 + d.x1) / 2) * W, y: ((d.y0 + d.y1) / 2) * H, r: 58 }]; }))} />}
            {/* the pets who live at home, and the goose: asleep on a footstool if you have put one out, otherwise pottering about */}
            {home && !(edit && tool.t !== 'hand') && <RoomPets room="home" sw={W} sh={H} perches={perches} spots={spots} onPetPress={edit ? undefined : (petKey, at) => setPetOpen({ petKey, at })} hide={petOpen?.petKey} zOf={(y) => 10 + Math.round(y * 100)} />}
            {home && !edit && (stool
              ? <Goose key="nap" k={W / 1671} base={0.52 * depthScale(room, stool.y)} perch={{ x: stool.x * 1671, y: (stool.y - 0.31 * PX_PER_M * depthScale(room, stool.y) * (stool.scale || 1)) * H / (W / 1671), z: 11 + Math.round(stool.y * 100) }} />
              : <Goose key="up" k={W / 1671} imgH={940} base={0.42} bounds={{ x0: 420, x1: 1380, y0: 770, y1: 900 }} onHold={setHeld} zOf={(y) => 10 + Math.round(y / 9.4)} />)}
            {/* in the evening the room goes dusky, and the lamps you have lit make their own warm pools */}
            {dusk && <View pointerEvents="none" style={{ position: 'absolute', left: 0, top: 0, width: W, height: H, backgroundColor: '#5a2a0c', opacity: 0.2, zIndex: 126 }} />}
            {items.filter((it) => !it.off && it.id !== dragging && it.on !== (dragging ?? 0) && GLOWS.includes(DECOR[it.key]?.type)).map((it) => {
              const type = DECOR[it.key].type, base = it.on && items.find((q) => q.id === it.on), t = base && topSpot(base, it.spot ?? { x: 0, y: 0 }), m = PX_PER_M * H * scaleAt(room, base || it), k = it.scale || 1;
              return <Glow key={'g' + it.id} type={type} dusk={dusk} x={(base ? base.x : it.x) * W + (t ? t.right * m : 0)} y={(base ? base.y : it.y) * H - (t ? t.up * m : 0) - GLOW[type][0] * m * k} r={GLOW[type][1] * m * k} />;
            })}
            {/* each doorway is named, so you can see where it leads */}
            {!edit && art.doors.map((d, i) => (
              <View key={d.to} pointerEvents="box-none" style={{ position: 'absolute', left: Math.max(4, ((d.x0 + d.x1) / 2) * W - 90), width: 180, top: d.y0 * H - 26 * (H / 420), alignItems: d.x0 < 0.01 ? 'flex-start' : 'center', zIndex: 130 }}>
                <TouchableOpacity activeOpacity={0.8} onPress={() => go(d)}><MapTag label={signOf(d, aptId)} u={H / 768} delay={i * 180} /></TouchableOpacity>
              </View>
            ))}
          </Animated.View>
        </ScrollView>
      )}
      <Animated.View pointerEvents="none" style={[StyleSheet.absoluteFill, { backgroundColor: '#2a170c', opacity: walk, zIndex: 20 }]} />

      {!edit && !petOpen && <CoinHUD beside={home} />}
      <ScreenHud sw={sw} sh={sh} onSettings={home ? () => navigation.navigate('Settings') : undefined} onMap={home ? undefined : () => navigation.navigate('Map')} onInventory={edit ? undefined : () => setInvOpen(true)} bookLow onBook={home && !edit ? () => navigation.navigate('FlowerBook') : undefined} />
      {home && !edit && sw > 0 && <GoalsButton onPress={() => setSheet('goals')} style={{ position: 'absolute', left: (206 / 1376) * sw + 20, bottom: (16 / 768) * sh, width: (88 / 1376) * sw, height: (88 / 768) * sh, zIndex: 30 }} />}

      {/* hands reach into the room: everything except moving things about */}
      {edit && tool.t !== 'hand' && <View {...pan.panHandlers} onLayout={measure} accessibilityLabel="room" style={{ position: 'absolute', left: 0, right: 0, top: 0, bottom: BAR, zIndex: 34, cursor: 'crosshair' }} />}
      {edit && tip && <Image pointerEvents="none" source={TOOL_PIC[tool.t]} resizeMode="contain" style={{ position: 'absolute', left: tip.x - (tool.t === 'brush' ? 4 : 28), top: tip.y - (tool.t === 'brush' ? 52 : 14), width: 56, height: 60, zIndex: 36 }} />}

      {edit && tool.t === 'hand' && sel && sd && !dragging && (() => {      // what you can do with the piece you picked, right beside it
        const base = sel.on && items.find((q) => q.id === sel.on), c = base ? standing(room, sel, base, W, H) : sel, f = frameOf(sd, sel, H, base ? scaleAt(room, base) : scaleAt(room, sel));
        const top = c.y * H - f.ay + sh - H - lift - 48;
        return (
          <View style={[styles.tools, { left: clamp(c.x * W - scrollX.current - 110, 8, sw - 228), top: clamp(top, 8, sh - BAR - 60) }]} pointerEvents="box-none">
            {sd.furniture && sd.kind === 'floor' && <Round icon="i_turn" label="Turn" onPress={() => act('TURN_APT_ITEM')} />}
            {!sd.furniture && !sd.painting && <Round icon="i_flip" label="Flip" onPress={() => act('FLIP_APT_ITEM')} />}
            {sd.plant && !sel.on && <PaintedButton label="Stand" h={36} fontSize={14} onPress={() => act('STAND_APT_ITEM', { stand: STAND_ORDER[(STAND_ORDER.indexOf(standOf(sel)) + 1) % STAND_ORDER.length] })} />}
            <Round icon="i_bag" label="Put away" onPress={() => putAway(selected)} />
            {takeBack && <PaintedButton label={`Return for ${sel.paid}`} h={36} fontSize={14} onPress={() => { act('RETURN_APT_ITEM', { now: Date.now() }); setSelected(null); playSfx(SFX.coin, 0.7); }} />}
          </View>
        );
      })()}

      {/* how cosy this room is, and one idea to make it cosier */}
      {sw > 0 && ((edit && !shop) || (!edit && (where !== 'living' || !home))) && (
        <Animated.View pointerEvents="none" style={[styles.cosy, edit && (tool.t === 'brush' || tool.t === 'roll') && { display: 'none' }, edit ? { left: 14, bottom: BAR + 10 } : { top: 44, alignSelf: 'center' }, { transform: [{ scale: beat }] }]}>
          <Hearts n={cosy.hearts} size={16} />{edit && <T size={13.5}>{cosy.tip}</T>}
        </Animated.View>
      )}
      {home && !edit && !petOpen && !sheet && <Hint screen="home" bottom={16} spots={{ pot: { x: -99, y: -99, r: 1 }, seed: { x: -99, y: -99, r: 1 }, water: { x: -99, y: -99, r: 1 }, pick: { x: -99, y: -99, r: 1 }, deliver: { x: -99, y: -99, r: 1 }, decorate: { x: sw - 66, y: sh - 34, r: 54 } }} />}
      <View style={[styles.deco, { bottom: edit ? BAR + 8 : 14 }, shop && { display: 'none' }]}>
        {ghost && DECOR[ghost.key].views && DECOR[ghost.key].kind === 'floor' && <PaintedButton label="Turn" h={40} fontSize={15} onPress={turnIt} />}
        {!edit && home && <PaintedButton label="My plot" h={40} fontSize={15} onPress={() => navigation.navigate('Plot')} />}
        <PaintedButton tone="green" label={edit ? 'Done' : 'Decorate'} h={40} fontSize={15} onPress={() => { setEdit(!edit); setSelected(null); setToolTo({ t: 'hand' }); setGhost(null); setShop(false); setTimeout(measure, 60); if (!edit) setTab(DECOR_TABS.some((t) => t.id === where) ? where : 'living'); }} />
      </View>

      {edit && !shop && tool.t === 'brush' && (
        <View style={styles.pop}>{COLOURS.map((c) => <TouchableOpacity key={c.id} accessibilityLabel={`Paint ${c.id}`} onPress={() => setTool({ t: 'brush', c: c.id })} hitSlop={6} style={[styles.dot, { width: 34, height: 34, borderRadius: 17, backgroundColor: c.dot }, tool.c === c.id && styles.dotOn]} />)}<T size={14}>Brush it over the furniture</T></View>
      )}
      {edit && !shop && tool.t === 'roll' && (
        <View style={[styles.pop, { right: 120 }]}>
          <ScrollView horizontal showsHorizontalScrollIndicator={false} contentContainerStyle={{ gap: 8, alignItems: 'center' }}>
            {PAPERS.map((q) => {
              const id = q.id === 'original' ? null : q.id, own = !id || (p.ownedPapers ?? []).includes(id) || Object.values(papers).flat().includes(id);
              return (
                <TouchableOpacity key={q.id} activeOpacity={0.8} accessibilityLabel={`${q.name} wallpaper`} onPress={() => setTool({ t: 'roll', q: id })} style={{ alignItems: 'center' }}>
                  <View style={[styles.swatch, tool.q === id && styles.swatchOn]}><Image source={q.src} style={{ width: 54, height: 34 }} resizeMode="cover" /></View>
                  {own ? <T size={11.5} lines={1}>{q.name}</T> : <Coins n={PAPER_PRICE} size={11} />}
                </TouchableOpacity>
              );
            })}
          </ScrollView>
        </View>
      )}
      {edit && !shop && <BuildBar tool={tool} setTool={setTool} have={have} pull={pull} coins={p.coins} brushC={brushC} rollQ={rollQ} onShop={() => { setTool({ t: 'hand' }); setShop(true); }} />}
      {edit && shop && <Pressable accessibilityLabel="Close shop" onPress={() => setShop(false)} style={[StyleSheet.absoluteFill, { zIndex: 41 }]} />}
      {/* stays (out of sight) while you pull something out of it: the finger still belongs to it */}
      {edit && (shop || pulling) && (
        <View pointerEvents={shop ? 'auto' : 'none'} style={[styles.tray, !shop && { opacity: 0, zIndex: -1, elevation: 0 }]}>
          <View style={{ flexDirection: 'row', alignItems: 'center', height: 30, paddingHorizontal: 14 }}>
            {cur.furniture && (
              <View style={{ flexDirection: 'row', gap: 7, marginRight: 12 }}>
                {COLOURS.map((c) => (
                  <TouchableOpacity key={c.id} accessibilityLabel={`${c.id} furniture`} onPress={() => setColour(c.id)} hitSlop={{ top: 8, bottom: 8, left: 3, right: 3 }}
                    style={[styles.dot, { backgroundColor: c.dot }, colour === c.id && styles.dotOn]} />
                ))}
              </View>
            )}
            <ScrollView horizontal showsHorizontalScrollIndicator={false} contentContainerStyle={{ gap: 18, alignItems: 'center' }}>
              {tabs.map((t) => (
                <TouchableOpacity key={t.id} onPress={() => setTab(t.id)} activeOpacity={0.8} style={[styles.tab, tab === t.id && styles.tabOn]}>
                  <Text style={[styles.tabText, tab === t.id && { color: '#4a2a10' }]}>{t.label}</Text>
                </TouchableOpacity>
              ))}
            </ScrollView>
            <Coins n={p.coins} size={16} style={{ marginLeft: 12, marginRight: 10 }} />
            <TouchableOpacity accessibilityLabel="Close shop" hitSlop={8} onPress={() => setShop(false)}><Image source={UI.i_close.src} style={{ width: 28, height: 29 }} resizeMode="contain" /></TouchableOpacity>
          </View>
          <ScrollView key={tab + colour} horizontal showsHorizontalScrollIndicator={false} contentContainerStyle={{ paddingHorizontal: 14, gap: 12, alignItems: 'center' }} style={{ flex: 1 }}>
            {tabItems.map((d) => {
              const o = offer(d);
              return (
                <View key={d.key} style={[{ alignItems: 'center' }, o.no && { opacity: 0.45 }]}>
                  <Slot label={d.key} onHold={() => setTool({ t: 'put', key: d.key })} {...pull(d.key)} style={{ width: 76, height: 58, backgroundColor: 'transparent' }}><PiecePic def={d} h={52} /></Slot>
                  {o.price ? <Coins n={o.price} size={13} color={o.deal ? '#3f7a2e' : '#8a5a10'} /> : <T size={12.5} lines={1} color="#7a5030">{o.spare ? `have ${o.spare}` : o.flower != null ? (o.flower ? `grown ${o.flower}` : 'grow one') : o.up ? 'hung' : 'yours'}</T>}
                </View>
              );
            })}
          </ScrollView>
        </View>
      )}
      {petOpen && <PetCare {...petOpen} lift={lift} onClose={() => setPetOpen(null)} />}
      {things}
      {sheet === 'goals' && <GoalsSheet onClose={() => setSheet(null)} />}
      {toast}
      {invOpen && <InventoryOverlay onClose={() => setInvOpen(false)} onPick={() => setInvOpen(false)} />}
    </View>
  );
}

const styles = StyleSheet.create({
  root: { flex: 1, userSelect: 'none', backgroundColor: '#2a170c', overflow: 'hidden' },
  name: { position: 'absolute', top: 10, alignSelf: 'center', backgroundColor: '#fdf0d6', borderRadius: 16, borderWidth: 2, borderColor: '#5a3418', overflow: 'hidden', paddingHorizontal: 16, paddingVertical: 3, fontFamily: HEAD, fontSize: 17, color: '#4a2a10', zIndex: 30 },
  deco: { position: 'absolute', right: 14, zIndex: 40, flexDirection: 'row', gap: 8 },
  cosy: { position: 'absolute', flexDirection: 'row', alignItems: 'center', gap: 8, backgroundColor: '#fdf0d6', borderRadius: 14, paddingHorizontal: 12, paddingVertical: 4, zIndex: 41 },
  tag: { position: 'absolute', width: 300, alignItems: 'center', zIndex: 129 },
  tagIn: { backgroundColor: '#fdf0d6', borderRadius: 11, paddingHorizontal: 9, paddingVertical: 2 },
  pop: { position: 'absolute', left: 14, bottom: BAR + 8, flexDirection: 'row', alignItems: 'center', gap: 11, backgroundColor: '#fdf0d6', borderRadius: 16, paddingHorizontal: 12, paddingVertical: 6, zIndex: 43 },
  tools: { position: 'absolute', flexDirection: 'row', alignItems: 'center', gap: 8, zIndex: 38 },
  ring: { position: 'absolute', left: -3, right: -3, top: -3, bottom: -3, borderWidth: 2, borderRadius: 12, borderColor: '#fff0c4', borderStyle: 'dashed' },
  tray: { position: 'absolute', left: 0, right: 0, bottom: 0, height: TRAY, backgroundColor: '#fdf0d6', borderTopLeftRadius: 20, borderTopRightRadius: 20, zIndex: 42, paddingTop: 4, shadowColor: '#3a1e0c', shadowOpacity: 0.35, shadowRadius: 10, shadowOffset: { width: 0, height: -2 }, elevation: 12 },
  dot: { width: 18, height: 18, borderRadius: 9, borderWidth: 1.5, borderColor: '#8a6a4a' },
  dotOn: { borderWidth: 3, borderColor: '#4a2a10', transform: [{ scale: 1.15 }] },
  tab: { paddingBottom: 1, borderBottomWidth: 2.5, borderBottomColor: 'transparent' },
  tabOn: { borderBottomColor: '#7f9f6b' },
  tabText: { fontFamily: HEAD, fontSize: 15, color: '#a07c54' },
  swatch: { borderRadius: 9, borderWidth: 2, borderColor: '#cbb08a', overflow: 'hidden' },
  swatchOn: { borderColor: '#4a2a10', borderWidth: 3 },
  swatchName: { fontFamily: HEAD, fontSize: 12, color: '#a07c54', marginTop: 1 },
  tile: { width: 72, height: 74, alignItems: 'center', justifyContent: 'flex-end' },
});
