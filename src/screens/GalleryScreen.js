import React, { useEffect, useState } from 'react';
import { View, Text, Image, TouchableOpacity, StyleSheet } from 'react-native';
import { useGame } from '../context/GameContext';
import { GALLERY_BG, PAINTING_IMAGES, UI_IMAGES, SET_UI, CUSTOMER_IMAGES, CUSTOMER_POSES } from '../engine/assets';
import { PAINTINGS } from '../constants/gameData';
import ScreenHud from '../components/ScreenHud';
import PetRig from '../components/PetRig';
import HangingArt, { hangingBox } from '../components/HangingArt';
import Paper from '../components/Paper';
import PaintedButton from '../components/PaintedButton';
import { useNotice } from '../components/PurchaseNotice';
import InventoryOverlay from '../components/InventoryOverlay';
import { useBack } from '../engine/back';
import CoinHUD from '../components/CoinHUD';
import { isOut } from '../engine/adventures';

// Paintings on the gallery wall, laid out in Plopper (1376×768 base, CENTER
// anchor). key = PAINTINGS / PAINTING_IMAGES key.
const PLOPPER_W = 1376;
const PLOPPER_H = 768;
// Your pets visit the café, on the open floor in front of the tables. [x, y of the feet] in base pixels.
const VISITS = [[905, 672], [1050, 700], [775, 716], [1180, 682], [560, 706], [660, 652]];
const BAR = { x: 392, top: 407, feet: 524, h: 300 };   // Ben at the open end of the bar: waist and hands stay above its top
// Hanging plants: [plant, pot, x, y of the hook]
const HANGING = [['jasmine', 'macrame', 118, 128], ['petunia', 'basket', 1176, 158]];
// A gallery wall: all eight paintings in a cluster of mixed sizes on the big empty wall.
const WALL_ITEMS = [
  { key: 'sleepingpuppypainting',  x: 724, y: 243, w: 68, h: 66, z: 1 },
  { key: 'picnic',                 x: 824, y: 247, w: 104, h: 102, z: 2 },
  { key: 'campfirepainting',       x: 929, y: 240, w: 62, h: 60, z: 3 },
  { key: 'tabbycatpainting',       x: 1017, y: 244, w: 78, h: 73, z: 4 },
  { key: 'womanportraitpainting',  x: 719, y: 352, w: 70, h: 68, z: 5 },
  { key: 'beachpainting',          x: 812, y: 356, w: 88, h: 87, z: 6 },
  { key: 'weddingpainting',        x: 927, y: 358, w: 108, h: 101, z: 7 },
  { key: 'newbaby',                x: 1032, y: 355, w: 80, h: 80, z: 8 },
];

// ── Buy modal ─────────────────────────────────────────────────────────────────
function BuyModal({ paintingKey, onClose, onBought }) {
  useBack(true, onClose);
  const { state, dispatch } = useGame();
  const p = PAINTINGS[paintingKey];
  const owned = (state.player.ownedPaintings ?? []).includes(paintingKey);
  const canAfford = state.player.coins >= p.price;

  const handleBuy = () => {
    dispatch({ type: 'BUY_PAINTING', paintingKey, price: p.price });
    onBought && onBought(p);
    onClose();
  };

  const W = 330, H = 268;
  return (
    <TouchableOpacity style={styles.modalOverlay} activeOpacity={1} onPress={onClose}>
      <TouchableOpacity activeOpacity={1} onPress={() => {}} style={{ width: W, height: H, alignItems: 'center', justifyContent: 'center', gap: 7 }}>
        <Paper w={W} h={H} />
        <TouchableOpacity onPress={onClose} activeOpacity={0.8} hitSlop={10} style={{ position: 'absolute', right: 20, top: 18 }}>
          <Image source={SET_UI.close.src} style={{ width: 32, height: 31 }} resizeMode="contain" />
        </TouchableOpacity>
        <Image source={PAINTING_IMAGES[paintingKey]} style={{ width: 170, height: 118 }} resizeMode="contain" />
        <Text style={styles.title}>{p.name}</Text>
        {owned ? <Text style={styles.owned}>In your collection</Text> : (
          <>
            <View style={{ flexDirection: 'row', alignItems: 'center', gap: 6 }}>
              <Image source={UI_IMAGES.goldcoins} style={{ width: 24, height: 24 }} resizeMode="contain" />
              <Text style={styles.price}>{p.price}</Text>
            </View>
            <PaintedButton tone="green" h={40} fontSize={14} label={canAfford ? 'Buy' : `Need ${p.price - state.player.coins} more`} disabled={!canAfford} onPress={handleBuy} style={{ alignSelf: 'center', width: 150 }} />
          </>
        )}
      </TouchableOpacity>
    </TouchableOpacity>
  );
}

// ── Main screen ───────────────────────────────────────────────────────────────
export default function GalleryScreen({ navigation }) {
  const { state } = useGame();
  const [selected, setSelected] = useState(null);
  const [invOpen, setInvOpen] = useState(false);
  const [wave, setWave] = useState(1);   // Ben waves when you come in and whenever you tap him, then goes back to standing
  useEffect(() => { if (!wave) return undefined; const t = setTimeout(() => setWave(0), 2600); return () => clearTimeout(t); }, [wave]);
  const [notice, notify] = useNotice();
  const [box, setBox] = useState({ w: 0, h: 0 });
  const sw = box.w, sh = box.h;

  return (
    <View
      style={styles.root}
      onLayout={(e) => setBox({ w: e.nativeEvent.layout.width, h: e.nativeEvent.layout.height })}
    >
      <Image source={GALLERY_BG} style={styles.bg} resizeMode="stretch" />

      {/* Paintings on the wall (Plopper base-px coords) — tap to view/buy */}
      {WALL_ITEMS.map(({ key, x, y, w, h, z }) => {
        const cx = (x / PLOPPER_W) * sw;
        const cy = (y / PLOPPER_H) * sh;
        const iw = (w / PLOPPER_W) * sw;
        const ih = (h / PLOPPER_H) * sh;
        return (
          <TouchableOpacity
            key={key}
            style={{ position: 'absolute', left: cx - iw / 2, top: cy - ih / 2, width: iw, height: ih, zIndex: z }}
            hitSlop={{ top: 8, bottom: 8, left: 6, right: 6 }}
            activeOpacity={0.8}
            onPress={() => setSelected(key)}
          >
            <Image source={PAINTING_IMAGES[key]} style={{ width: iw, height: ih }} resizeMode="contain" />
          </TouchableOpacity>
        );
      })}

      {/* baskets on cords from the ceiling */}
      {sw > 0 && HANGING.map(([plant, pot, x, y], i) => {
        const h = 0.24 * sh, b = hangingBox(pot, h);
        return <View key={plant} pointerEvents="none" style={{ position: 'absolute', left: (x / PLOPPER_W) * sw - b.hookX, top: (y / PLOPPER_H) * sh }}><View style={{ position: 'absolute', left: b.hookX - 1.5, top: -(y / PLOPPER_H) * sh, width: 3, height: (y / PLOPPER_H) * sh + 6, backgroundColor: '#7a4a2a', borderLeftWidth: 0.7, borderRightWidth: 0.7, borderColor: '#3f2415' }} /><HangingArt pot={pot} plantKey={plant} stage={3} h={h} seed={i * 2.1} /></View>;
      })}

      {/* visiting pets, the nearest drawn last */}
      {sw > 0 && (state.player.ownedPets ?? []).filter((k) => !isOut(state.player, k)).slice(0, VISITS.length).map((k, i) => ({ k, x: VISITS[i][0], y: VISITS[i][1] })).sort((a, b) => a.y - b.y).map(({ k, x, y }) => (
        <PetRig key={k} petKey={k} x={(x / PLOPPER_W) * sw} y={(y / PLOPPER_H) * sh} height={((y - 324) * 0.24 / PLOPPER_H) * sh} roam={sw * 0.03} shadow />
      ))}

      {/* Ben behind the bar: drawn above the picture but cut off at the counter's top edge */}
      {sw > 0 && (
        <View pointerEvents="box-none" style={{ position: 'absolute', left: 0, top: 0, width: sw, height: (BAR.top / PLOPPER_H) * sh, overflow: 'hidden', zIndex: 20 }}>
          <TouchableOpacity activeOpacity={1} accessibilityLabel="Ben" onPress={() => setWave((n) => n + 1)} style={{ position: 'absolute', left: ((BAR.x - BAR.h / 3) / PLOPPER_W) * sw, top: ((BAR.feet - BAR.h) / PLOPPER_H) * sh, width: (BAR.h * 2 / 3 / PLOPPER_W) * sw, height: (BAR.h / PLOPPER_H) * sh }}>
            {[[CUSTOMER_IMAGES.ben, !wave], [CUSTOMER_POSES.ben.wave, !!wave]].map(([src, on], i) => <Image key={i} source={src} resizeMode="contain" style={{ position: 'absolute', width: '100%', height: '100%', opacity: on ? 1 : 0 }} />)}
          </TouchableOpacity>
        </View>
      )}

      {/* Standard HUD — settings (TL) + map (TR) + inventory (BL) */}
      <CoinHUD />
      <ScreenHud
        sw={sw} sh={sh}
        onMap={() => navigation.navigate('Map')}
        onInventory={() => setInvOpen(true)}
      />

      {selected && (
        <BuyModal
          paintingKey={selected}
          onClose={() => setSelected(null)}
          onBought={(p) => notify({ icon: PAINTING_IMAGES[selected], title: `Bought ${p.name}!`, subtitle: 'Hang it at home with Decorate, or in your Balcony frame.' })}
        />
      )}
      {notice}
      {invOpen && <InventoryOverlay onClose={() => setInvOpen(false)} onPick={() => setInvOpen(false)} />}
    </View>
  );
}

const styles = StyleSheet.create({
  root: { flex: 1, backgroundColor: '#1a1208' },
  bg: { position: 'absolute', top: 0, left: 0, right: 0, bottom: 0, width: '100%', height: '100%' },
  mapBtn: { position: 'absolute', top: 12, right: 14, width: 48, height: 48, zIndex: 30 },

  modalOverlay: {
    ...StyleSheet.absoluteFillObject,
    backgroundColor: 'rgba(40,22,10,0.55)',
    alignItems: 'center', justifyContent: 'center', zIndex: 200,
  },
  title: { fontFamily: 'PottedSerif', fontSize: 19, color: '#4a2a14' },
  price: { fontFamily: 'PottedSerif', fontSize: 18, color: '#6b4423' },
  owned: { fontFamily: 'PottedSerif', fontSize: 15, color: '#3f7a2e' },

});
