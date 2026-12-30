import React, { useState } from 'react';
import { View, Text, Image, Pressable, StyleSheet } from 'react-native';
import { useGame } from '../context/GameContext';
import { FOSTER_BG } from '../engine/assets';
import { STRAYS, FOSTER_SEATS, strayFits, FOSTER_SIZE, FOSTER_BASE_W, CUSTOMERS } from '../constants/gameData';
import CoinHUD from '../components/CoinHUD';
import ScreenHud from '../components/ScreenHud';
import InventoryOverlay from '../components/InventoryOverlay';
import PetSprite from '../components/PetSprite';
import { MapTagButton } from '../components/MapTag';
import PetTag from '../components/PetTag';
import { AdoptModal } from '../components/PetCard';

// The Foster Center: the pet shop's big back room. Customers find strays and bring
// them here; each takes an empty seat until you adopt it. Tap one to read
// where it was found and to adopt it (it then lives in your garden like any pet).

export default function FosterScreen({ navigation }) {
  const { state } = useGame();
  const [box, setBox] = useState({ w: 0, h: 0 });
  const [hovered, setHovered] = useState(null);
  const [picked, setPicked] = useState(null);
  const [invOpen, setInvOpen] = useState(false);
  const sw = box.w, sh = box.h;
  const strays = state.player.strays ?? [];
  // where each stray sits: its own seat if it fits there, otherwise the nearest free one that does
  // (an older save may have a big dog on the little bench)
  const seats = {};
  const used = new Set();
  strays.forEach((st) => {
    let seat = FOSTER_SEATS.find((x) => x.id === st.seat);
    if (!seat || !strayFits(STRAYS[st.key], seat) || used.has(seat.id)) {
      seat = FOSTER_SEATS.find((x) => !used.has(x.id) && strayFits(STRAYS[st.key], x) && x.id === 'pawRug')
        ?? FOSTER_SEATS.find((x) => !used.has(x.id) && strayFits(STRAYS[st.key], x)) ?? FOSTER_SEATS[0];
    }
    used.add(seat.id); seats[st.key] = seat;
  });
  const seatOf = (st) => seats[st.key];
  const fx = (v) => (v / FOSTER_SIZE.w) * sw;
  const fy = (v) => (v / FOSTER_SIZE.h) * sh;
  const fw = (v) => (v / FOSTER_BASE_W) * sw;   // pet widths

  return (
    <View style={styles.root} onLayout={(e) => setBox({ w: e.nativeEvent.layout.width, h: e.nativeEvent.layout.height })}>
      <Image source={FOSTER_BG} style={styles.bg} resizeMode="stretch" />

      {sw > 0 && strays.map((stray) => {
        const def = STRAYS[stray.key];
        const seat = seatOf(stray);
        const w = fw(def.fw * seat.scale);
        const h = w / def.aspect;
        const on = hovered === stray.key;
        return (
          <Pressable
            key={stray.key}
            style={{ position: 'absolute', left: fx(seat.x) - w / 2, top: fy(seat.y) - h, width: w, height: h, zIndex: on ? 40 : Math.round(seat.y / 10) }}
            onHoverIn={() => setHovered(stray.key)}
            onHoverOut={() => setHovered((k) => (k === stray.key ? null : k))}
            onPress={() => setPicked(stray)}
          >
            <PetSprite petKey={stray.key} w={w} h={h} size={fw((def.species === 'dog' ? 104 : 90) * seat.scale)} shadow />
            <View style={styles.tagWrap} pointerEvents="none"><PetTag show={on} label="Foster" /></View>
          </Pressable>
        );
      })}

      {/* the room's name, and a line under it when nobody is waiting */}
      {sw > 0 && (
        <View style={styles.roomTitle} pointerEvents="none">
          <Text style={styles.title}>{strays.length ? 'Foster room' : 'Foster room: no strays today'}</Text>
        </View>
      )}

      {/* the door on the right leads back into the pet shop */}
      {sw > 0 && (
        <Pressable
          style={{ position: 'absolute', left: fx(1530), top: fy(280), width: fx(1677 - 1530), height: fy(757 - 280), zIndex: 6 }}
          onPress={() => navigation.navigate('PetShop')}
        />
      )}

      <MapTagButton label="Pet shop" x={1290} y={188} box={box} onPress={() => navigation.navigate('PetShop')} />
      <CoinHUD />
      <ScreenHud sw={sw} sh={sh} onMap={() => navigation.navigate('Map')} onInventory={() => setInvOpen(true)} />

      {picked && <AdoptModal petKey={picked.key} onClose={() => setPicked(null)} finder={picked.finder} />}
      {invOpen && <InventoryOverlay onClose={() => setInvOpen(false)} onPick={() => setInvOpen(false)} />}
    </View>
  );
}

const styles = StyleSheet.create({
  root: { flex: 1, backgroundColor: '#1a1200' },
  bg: { position: 'absolute', top: 0, left: 0, right: 0, bottom: 0, width: '100%', height: '100%' },
  tagWrap: { position: 'absolute', left: -40, right: -40, top: -22, alignItems: 'center', zIndex: 50 },
  roomTitle: { position: 'absolute', left: 0, right: 0, top: 12, alignItems: 'center', zIndex: 30 },
  title: { fontFamily: 'PottedSerif', fontSize: 15, color: '#4a2a14', backgroundColor: '#fdf0d6', borderRadius: 16, paddingHorizontal: 16, paddingVertical: 5, overflow: 'hidden' },
});
