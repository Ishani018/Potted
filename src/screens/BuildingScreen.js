import PaintedButton from '../components/PaintedButton';
import React, { useState, useRef, useEffect } from 'react';
import { useBack } from '../engine/back';
import { Text, Image, ScrollView, Animated, Easing, StyleSheet, Platform } from 'react-native';
import { View, TouchableOpacity } from '../components/Frame';
import { useGame } from '../context/GameContext';
import { BUILDING_BG, UI_IMAGES, BUTLER } from '../engine/assets';
import { APARTMENTS } from '../constants/gameData';
import CoinHUD from '../components/CoinHUD';
import ScreenHud from '../components/ScreenHud';
import InventoryOverlay from '../components/InventoryOverlay';
import Bubble from '../components/Bubble';
import Paper from '../components/Paper';
import PottedArt, { pottedLayout } from '../components/PottedArt';
import Goose from '../components/Goose';

// The building picture is 1672×941. Each door's tap area, in its pixels.
const IMG_W = 1672, IMG_H = 941;
const DOORS = {
  3: { x0: 590, y0: 92,  x1: 746, y1: 298 },
  2: { x0: 590, y0: 377, x1: 746, y1: 583 },
  1: { x0: 590, y0: 666, x1: 746, y1: 873 },
};
const FLOOR_Y = { 3: 300, 2: 585, 1: 875 };     // where the floor is on each storey (picture pixels)
const FLOOR_NAME = { 1: 'Ground floor', 2: 'First floor', 3: 'Top floor' };
const ZOOM = 1.6;                                // how far the picture is zoomed in; you scroll between floors
const FOCUS_X = 0.42;                            // the doors' side of the picture stays in view
const BUTLER_X = 405;                            // he waits just left of each door
const BUTLER_H = 172;                            // about 1.65 m next to a ~2.1 m door (213 px)
const SERIF = Platform.select({ web: 'PottedSerif', default: 'PottedSerif' });
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

const STAND = 26;   // how far down the floorboards the butler stands, clear of the skirting

export default function BuildingScreen({ navigation }) {
  const { state, dispatch } = useGame();
  const [box, setBox] = useState({ w: 0, h: 0 });
  const [asking, setAsking] = useState(null);
  useBack(!!asking, () => setAsking(null));
  const [nudge, setNudge] = useState({});
  const [sheet, setSheet] = useState({ w: 0, h: 0 });
  const [invOpen, setInvOpen] = useState(false);
  const [floor, setFloor] = useState(1);
  const [pose, setPose] = useState('wave');
  const [say, setSay] = useState(null);       // what the butler is saying (null = nothing)
  const [busy, setBusy] = useState(false);
  const [held, setHeld] = useState(false);   // the goose is being carried: don't scroll the building
  const scroller = useRef(null);
  const slide = useRef(new Animated.Value(-60)).current;
  const sw = box.w, sh = box.h;
  const owned = state.player.ownedApartments ?? [];
  const coins = state.player.coins;

  const W = sw * ZOOM, H = W * IMG_H / IMG_W, k = W / IMG_W;
  const xOff = clamp(sw / 2 - FOCUS_X * W, sw - W, 0);
  const offsetFor = (f) => clamp((FLOOR_Y[f] - 250) * k - sh / 2 + 120 * k, 0, Math.max(0, H - sh - (f === 1 ? 26 * k : 0)));

  useEffect(() => { if (sw > 0 && scroller.current) scroller.current.scrollTo({ y: offsetFor(1), animated: false }); }, [sw, sh]);

  // he greets you whenever you reach a floor
  useEffect(() => {
    slide.setValue(-60);
    Animated.timing(slide, { toValue: 0, duration: 700, easing: Easing.out(Easing.quad), useNativeDriver: true }).start();
    setPose('wave'); setSay(null);
    const t = setTimeout(() => setPose('idle'), 2000);
    return () => clearTimeout(t);
  }, [floor]);

  const go = (f) => { if (f < 1 || f > 3) return; setFloor(f); scroller.current && scroller.current.scrollTo({ y: offsetFor(f), animated: true }); };
  const onScroll = (e) => {
    const y = e.nativeEvent.contentOffset.y;
    const nearest = [1, 2, 3].reduce((a, f) => (Math.abs(offsetFor(f) - y) < Math.abs(offsetFor(a) - y) ? f : a), 1);
    if (nearest !== floor) setFloor(nearest);
  };

  const chat = () => {
    const apt = APARTMENTS[floor];
    if (owned.includes(floor)) { setPose('offer'); setSay(`Your ${apt.name.toLowerCase()} is right here. Shall we go in?`); }
    else { setPose('clip'); setSay(`${apt.name}: ${apt.size.toLowerCase()}, ${apt.price} coins. Just tap the door.`); }
    setTimeout(() => { setPose('idle'); setSay(null); }, 3600);
  };

  const tapDoor = (id) => {
    if (busy) return;
    if (owned.includes(id)) navigation.navigate('Flat', { flat: id });
    else setAsking(id);
  };

  const moving = useRef(null);
  useEffect(() => () => clearTimeout(moving.current), []);
  const buy = () => {
    const id = asking, price = APARTMENTS[id].price;
    dispatch({ type: 'BUY_APARTMENT', aptId: id, price });
    setAsking(null); setBusy(true);
    setPose('keys'); setSay('Here are your keys! Welcome home.');
    moving.current = setTimeout(() => { setBusy(false); setPose('idle'); setSay(null); navigation.navigate('Flat', { flat: id }); }, 2800);
  };

  const bp = BUTLER[pose], bh = BUTLER_H * k, bw = bh * bp.w / bp.h;
  const canBuy = asking && coins >= APARTMENTS[asking].price;

  return (
    <View style={styles.root} onLayout={(e) => setBox({ w: e.nativeEvent.layout.width, h: e.nativeEvent.layout.height })}>
      {sw > 0 && (
        <ScrollView ref={scroller} scrollEnabled={!held} showsVerticalScrollIndicator={false} scrollEventThrottle={32} onScroll={onScroll} style={StyleSheet.absoluteFill} contentContainerStyle={{ width: sw, height: H }}>
          <View style={{ position: 'absolute', left: xOff, top: 0, width: W, height: H }}>
            <Image source={BUILDING_BG} style={{ width: W, height: H }} resizeMode="stretch" />

            {[1, 2, 3].map((id) => {
              const d = DOORS[id], isOwned = owned.includes(id);
              const w = (d.x1 - d.x0) * k;
              return (
                <TouchableOpacity key={id} activeOpacity={0.85} onPress={() => tapDoor(id)} style={{ position: 'absolute', left: d.x0 * k, top: d.y0 * k, width: w, height: (d.y1 - d.y0) * k, alignItems: 'center', justifyContent: 'flex-end', paddingBottom: 46 * k }}>
                </TouchableOpacity>
              );
            })}
            {/* a card on the wall beside each flat still for sale */}
            {[1, 2, 3].filter((id) => !owned.includes(id)).map((id) => (
              <TouchableOpacity key={'sale' + id} activeOpacity={0.85} onPress={() => tapDoor(id)} style={[styles.saleCard, { left: 822 * k - 42, top: (FLOOR_Y[id] - 128) * k }]}>
                <Text style={styles.saleText}>For sale</Text>
                <View style={{ flexDirection: 'row', alignItems: 'center', gap: 4 }}>
                  <Image source={UI_IMAGES.goldcoins} style={{ width: 16, height: 16 }} resizeMode="contain" />
                  <Text style={styles.lockText}>{APARTMENTS[id].price}</Text>
                </View>
              </TouchableOpacity>
            ))}

            {/* each storey carries its own name, on the gilt board above the table */}
            {[1, 2, 3].map((f) => <Text key={'n' + f} pointerEvents="none" style={[styles.floorName, { left: 989 * k - 60, top: (FLOOR_Y[f] - 185) * k - 13, height: 26, lineHeight: 26, fontSize: Math.min(19, 22 * k) }]}>{FLOOR_NAME[f]}</Text>)}

            {/* a plant in flower on each landing's little table */}
            {[[1, 'daisy', 2], [2, 'peony', 5], [3, 'rose', 1]].map(([f, plant, pot]) => {
              const potW = 46 * k, L = pottedLayout(pot, plant, 3, potW);
              return <TouchableOpacity key={'pl' + f} activeOpacity={1} onPress={() => setNudge((n) => ({ ...n, [f]: (n[f] || 0) + 1 }))} style={{ position: 'absolute', left: 989 * k - L.anchorX, top: (FLOOR_Y[f] - 72) * k - L.anchorBottom }}><PottedArt layout={L} potW={potW} seed={f} nudge={nudge[f]} /></TouchableOpacity>;
            })}

            {/* the goose follows you up the stairs and waddles along the landing */}
            <Goose k={k} bounds={{ x0: 500, x1: 1150, y0: FLOOR_Y[floor] + 30, y1: FLOOR_Y[floor] + 44 }} imgH={IMG_H} base={0.33} disabled={busy} onHold={setHeld} zOf={() => 8} />

            {/* the butler waits beside the door on whichever floor you are on */}
            <Animated.View style={{ position: 'absolute', left: BUTLER_X * k - bw / 2, top: (FLOOR_Y[floor] + STAND) * k - bh, width: bw, height: bh, transform: [{ translateX: slide }] }}>
              <TouchableOpacity activeOpacity={1} onPress={chat} style={{ width: bw, height: bh }}>
                <Image source={bp.src} resizeMode="contain" style={{ width: bw, height: bh }} />
              </TouchableOpacity>
            </Animated.View>
            {say && <Bubble flip width={235 * k} text={say} style={{ left: BUTLER_X * k - 0.22 * 235 * k, top: (FLOOR_Y[floor] + STAND) * k - bh - 235 * k * 0.414 - 6 * k }} />}
          </View>
        </ScrollView>
      )}

      <CoinHUD />
      <ScreenHud sw={sw} sh={sh} onMap={() => navigation.navigate('Map')} onInventory={() => setInvOpen(true)} />

      {/* floor switcher */}
      <View style={styles.arrows}>
        <PaintedButton label="Lobby" h={36} fontSize={13} onPress={() => navigation.navigate('Lobby')} />
        {floor < 3 && (
          <PaintedButton tone="green" label="Up" h={36} fontSize={13} onPress={() => go(floor + 1)} />
        )}
        {floor > 1 && (
          <PaintedButton tone="green" label="Down" h={36} fontSize={13} onPress={() => go(floor - 1)} />
        )}
      </View>

      {asking && (
        <TouchableOpacity style={styles.overlay} activeOpacity={1} onPress={() => setAsking(null)}>
          <TouchableOpacity activeOpacity={1} style={styles.card} onLayout={(e) => setSheet({ w: e.nativeEvent.layout.width, h: e.nativeEvent.layout.height })}>
            {sheet.w > 0 && <Paper w={sheet.w} h={sheet.h} />}
            <Text style={styles.title}>{APARTMENTS[asking].name}</Text>
            <Text style={styles.sub}>{APARTMENTS[asking].floor}</Text>
            <Text style={styles.sub}>{APARTMENTS[asking].size}</Text>
            <View style={{ flexDirection: 'row', alignItems: 'center', gap: 6, marginVertical: 12 }}>
              <Image source={UI_IMAGES.goldcoins} style={{ width: 24, height: 24 }} resizeMode="contain" />
              <Text style={[styles.title, { color: canBuy ? '#8a5a10' : '#b04a2a' }]}>{APARTMENTS[asking].price}</Text>
            </View>
            <View style={{ flexDirection: 'row', gap: 12 }}>
              <PaintedButton label="Not now" h={38} fontSize={15} onPress={() => setAsking(null)} />
              <PaintedButton tone="green" label={canBuy ? 'Buy it' : `${APARTMENTS[asking].price - coins} more to go`} h={38} fontSize={15} disabled={!canBuy} onPress={canBuy ? buy : undefined} />
            </View>
          </TouchableOpacity>
        </TouchableOpacity>
      )}
      {invOpen && <InventoryOverlay onClose={() => setInvOpen(false)} onPick={() => setInvOpen(false)} />}
    </View>
  );
}

const styles = StyleSheet.create({
  root: { flex: 1, backgroundColor: '#1a1208', overflow: 'hidden' },
  saleCard: { position: 'absolute', width: 84, alignItems: 'center', backgroundColor: '#fdf0d6', borderRadius: 8, borderWidth: 2, borderColor: '#5a3418', paddingVertical: 3 },
  saleText: { fontFamily: SERIF, fontSize: 13, lineHeight: 16, color: '#7a5230' },
  lockChip: { flexDirection: 'row', alignItems: 'center', gap: 5, backgroundColor: '#fdf0d6', borderRadius: 16, borderWidth: 2, borderColor: '#5a3418', paddingHorizontal: 11, paddingVertical: 4 },
  lockText: { fontFamily: SERIF, fontSize: 17, color: '#4a2a10' },
  floorName: { position: 'absolute', width: 120, textAlign: 'center', fontFamily: SERIF, fontSize: 19, color: '#4a2a10' },
  arrows: { position: 'absolute', right: 14, bottom: 14, flexDirection: 'row', gap: 10, zIndex: 40 },
  arrowBtn: { paddingVertical: 9, paddingHorizontal: 18, alignItems: 'center', justifyContent: 'center' },
  bubble: { position: 'absolute', backgroundColor: '#f6e6bd', borderWidth: 2, borderColor: '#8a5a2a', borderRadius: 14, paddingVertical: 6, paddingHorizontal: 10 },
  bubbleText: { fontFamily: 'Nunito', fontSize: 11, color: '#4a2a10', textAlign: 'center' },
  overlay: { ...StyleSheet.absoluteFillObject, backgroundColor: 'rgba(40,20,8,0.5)', alignItems: 'center', justifyContent: 'center', zIndex: 200 },
  card: { paddingVertical: 26, paddingHorizontal: 40, alignItems: 'center', minWidth: 330, maxWidth: 420 },
  title: { fontFamily: SERIF, fontSize: 24, color: '#4a2a10', textAlign: 'center' },
  sub: { fontFamily: SERIF, fontSize: 15, color: '#7a5030', textAlign: 'center', marginTop: 2 },
});
