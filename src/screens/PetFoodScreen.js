import React, { useRef, useState } from 'react';
import { View, Text, Image, Pressable, ScrollView, TouchableOpacity, Animated, Easing, StyleSheet } from 'react-native';
import { useGame } from '../context/GameContext';
import { PETFOOD_BG, PETFOOD_IMAGES, PET_IMAGES, GROUND_SHADOW } from '../engine/assets';
import { PETS, PET_FOOD } from '../constants/gameData';
import { SERVINGS, WHAT, suits } from '../engine/care';
import { SFX } from '../engine/assets';
import { playSfx } from '../engine/audio';
import Sheet, { T, Coins, SOFT } from '../components/Sheet';
import CoinHUD from '../components/CoinHUD';
import ScreenHud from '../components/ScreenHud';
import InventoryOverlay from '../components/InventoryOverlay';
import PaintedButton from '../components/PaintedButton';
import MapTag from '../components/MapTag';
import { PANTRY } from '../engine/pantryArt';

// The pet food pantry: an empty dresser in the picture, and every sack, jar and tin standing on it as its own object
// (pantryArt.js). Tap one to see what it is for and buy it for your cupboard.
const BG_W = 1376, BG_H = 768;
const ARCH = { x0: 60, y0: 200, x1: 280, y1: 700 };

// Short names, lettered in cream on the painted shelf fronts. The sheet shows the full name.
const SHELF_NAME = {
  wetdog: 'Dog Tins', wetcat: 'Cat Tins', training: 'Treats', dental: 'Chews',
  catlitter: 'Litter', puppypads: 'Puppy Pads', wipes: 'Wipes', deodoriser: 'Spray', shampoo: 'Shampoo',
};

const HEAD = 'PottedSerif';

// A packet up close: what it is for, buying it for the cupboard, and which of your pets could use it now.
function FoodSheet({ item, onClose, onPet }) {
  const { state, dispatch } = useGame(), p = state.player;
  const have = p.pantry?.[item.key] ?? 0, can = p.coins >= item.price, room = have + SERVINGS[item.key] <= 40;
  const pets = (p.ownedPets ?? []).filter((k) => suits(item, k));
  return (
    <Sheet title={item.name} width={480} onClose={onClose}>
      <View style={styles.row}>
        <Image source={PETFOOD_IMAGES[item.key]} style={styles.big} resizeMode="contain" />
        <View style={{ flex: 1, gap: 4 }}>
          <T size={14.5} body color={SOFT}>{WHAT[item.key]}</T>
          <T size={14}>{`${SERVINGS[item.key]} in a packet. ${have ? `You have ${have} at home.` : 'None at home yet.'}`}</T>
        </View>
        <View style={{ alignItems: 'center', gap: 6 }}>
          <Coins n={item.price} size={19} color={can ? '#8a5a10' : '#b04a2a'} />
          <PaintedButton label={!room ? 'Cupboard full' : 'Buy'} tone="green" h={36} fontSize={15} disabled={!can || !room} onPress={() => { dispatch({ type: 'BUY_CARE', itemKey: item.key }); playSfx(SFX.coin, 0.8); }} style={{ width: 110 }} />
        </View>
      </View>
      <T size={13.5} color={SOFT} style={{ textAlign: 'center', marginTop: 12 }}>{pets.length ? (have ? 'Who would like some?' : 'For your pets') : `You do not have a ${item.for === 'any' ? 'pet' : item.for} yet.`}</T>
      <ScrollView horizontal showsHorizontalScrollIndicator={false} contentContainerStyle={{ gap: 8, flexGrow: 1, justifyContent: 'center' }}>
        {pets.map((k) => (
          <TouchableOpacity key={k} accessibilityLabel={PETS[k].name} disabled={!have} style={styles.pet} onPress={() => onPet(k)} activeOpacity={0.8}>
            <Image source={PET_IMAGES[k]} style={styles.petImg} resizeMode="contain" />
            <T size={13} lines={1}>{p.petNames?.[k] ?? PETS[k].name}</T>
          </TouchableOpacity>
        ))}
      </ScrollView>
    </Sheet>
  );
}

// One product on its shelf. It hops when you touch it; its name is lettered on the shelf edge below it.
function Product({ p, item, sw, sh, onPress }) {
  const a = useRef(new Animated.Value(0)).current;
  const u = sw / BG_W, v = sh / BG_H, w = p.w * u, h = p.h * u;
  const hop = () => {
    a.setValue(0);
    Animated.timing(a, { toValue: 1, duration: 420, easing: Easing.out(Easing.quad), useNativeDriver: true }).start();
    onPress();
  };
  return (
    <>
      <Pressable onPress={hop} accessibilityLabel={item.name} style={{ position: 'absolute', left: (p.x - p.slot / 2) * u, top: p.y * v - h, width: p.slot * u, height: h + (p.lip[1] - p.y) * v }}>
        {/* a soft pool of shade on the board under it */}
        <Image source={GROUND_SHADOW} resizeMode="stretch" style={{ position: 'absolute', left: (p.slot / 2 - p.mid * 1.1) * u, top: h - 9 * v, width: p.mid * 2.2 * u, height: 15 * v }} />
        <Animated.Image source={PETFOOD_IMAGES[p.key]} resizeMode="stretch" style={{
          position: 'absolute', left: (p.slot / 2 - p.mid) * u, top: 0, width: w, height: h,
          transform: [
            { translateY: a.interpolate({ inputRange: [0, 0.35, 0.7, 1], outputRange: [0, -h * 0.1, 0, 0] }) },
            { rotate: a.interpolate({ inputRange: [0, 0.25, 0.5, 0.75, 1], outputRange: ['0deg', '-3deg', '2deg', '-1deg', '0deg'] }) },
          ],
        }} />
      </Pressable>
      <View pointerEvents="none" style={{ position: 'absolute', left: (p.x - p.slot / 2 - 14) * u, width: (p.slot + 28) * u, top: p.lip[0] * v, height: (p.lip[1] - p.lip[0]) * v, alignItems: 'center', justifyContent: 'center' }}>
        <Text numberOfLines={1} style={{ fontFamily: HEAD, fontSize: Math.max(13, 24 * u), lineHeight: Math.max(15, 28 * u), letterSpacing: 0.4, color: '#fbeccb' }}>{SHELF_NAME[p.key] ?? item.name}</Text>
      </View>
    </>
  );
}

export default function PetFoodScreen({ navigation }) {
  const [box, setBox] = useState({ w: 0, h: 0 });
  const [picked, setPicked] = useState(null), [pet, setPet] = useState(null);
  const [invOpen, setInvOpen] = useState(false);
  const sw = box.w, sh = box.h;

  return (
    <View style={styles.root} onLayout={(e) => setBox({ w: e.nativeEvent.layout.width, h: e.nativeEvent.layout.height })}>
      <Image source={PETFOOD_BG} style={styles.bg} resizeMode="stretch" />

      {sw > 0 && PANTRY.map((p) => {
        const item = PET_FOOD.find((f) => f.key === p.key);
        return <Product key={p.key} p={p} item={item} sw={sw} sh={sh} onPress={() => setPicked(item)} />;
      })}

      {/* the arch on the left leads back into the pet shop */}
      {sw > 0 && (
        <Pressable accessibilityLabel="Pet shop" onPress={() => navigation.navigate('PetShop')}
          style={{ position: 'absolute', left: (ARCH.x0 / BG_W) * sw, top: (ARCH.y0 / BG_H) * sh, width: ((ARCH.x1 - ARCH.x0) / BG_W) * sw, height: ((ARCH.y1 - ARCH.y0) / BG_H) * sh, alignItems: 'center' }}>
          <View pointerEvents="none" style={{ marginTop: '-14%' }}><MapTag label="Pet shop" u={sw / BG_W} /></View>
        </Pressable>
      )}

      <CoinHUD />
      <ScreenHud sw={sw} sh={sh} onMap={() => navigation.navigate('Map')} onInventory={() => setInvOpen(true)} />

      {picked && <FoodSheet item={picked} onClose={() => setPicked(null)} onPet={(k) => { setPicked(null); navigation.navigate('Home', { pet: k }); }} />}
      {invOpen && <InventoryOverlay onClose={() => setInvOpen(false)} onPick={() => setInvOpen(false)} />}
    </View>
  );
}

const styles = StyleSheet.create({
  root: { flex: 1, backgroundColor: '#1a1200' },
  bg: { position: 'absolute', top: 0, left: 0, right: 0, bottom: 0, width: '100%', height: '100%' },
  row: { flexDirection: 'row', alignItems: 'center', gap: 16 },
  big: { width: 84, height: 92 },
  pet: { width: 74, alignItems: 'center' },
  petImg: { width: 60, height: 52 },
});
