import React, { useEffect, useMemo, useState } from 'react';
import { View, Text, Image, TouchableOpacity, ScrollView, StyleSheet } from 'react-native';
import { useGame } from '../context/GameContext';
import { GALLERY_BG, PAINTING_IMAGES, UI_IMAGES, SET_UI, CUSTOMER_IMAGES, CUSTOMER_POSES, SFX } from '../engine/assets';
import { BLOOM } from '../engine/flowers';
import { PAINTINGS, CUSTOMERS } from '../constants/gameData';
import { dayKey } from '../engine/petEffects';
import { makeRand } from '../engine/rand';
import { playSfx } from '../engine/audio';
import ScreenHud from '../components/ScreenHud';
import PetRig from '../components/PetRig';
import CustomerSprite from '../components/CustomerSprite';
import HangingArt, { hangingBox } from '../components/HangingArt';
import Paper from '../components/Paper';
import Sheet, { T, Coins, SOFT } from '../components/Sheet';
import PaintedButton from '../components/PaintedButton';
import Bubble from '../components/Bubble';
import { useNotice } from '../components/PurchaseNotice';
import InventoryOverlay from '../components/InventoryOverlay';
import { useBack } from '../engine/back';
import CoinHUD from '../components/CoinHUD';
import { isOut } from '../engine/adventures';

const PLOPPER_W = 1376;
const PLOPPER_H = 768;
const VISITS = [[905, 690], [1050, 712], [775, 720], [1180, 696], [540, 706], [645, 672]];
const BAR = { x: 392, top: 407, feet: 524, h: 300 };
const HANGING = [['jasmine', 'macrame', 118, 128], ['petunia', 'basket', 1176, 158]];

// Botanical flower teas steeped behind Ben's counter
const TEAS = [
  { key: 'chamomile', name: 'Daisy Chamomile Tea',   flower: 'daisy',     cost: 16, reward: 52, note: 'Warm & honeyed — calms busy minds.' },
  { key: 'rosehip',   name: 'Rose Petal Infusion',   flower: 'rose',      cost: 22, reward: 64, note: 'Fragrant ruby steep loved by artists.' },
  { key: 'jasmine',   name: 'Jasmine Green Tea',     flower: 'jasmine',   cost: 20, reward: 58, note: 'Delicate floral steam for study breaks.' },
  { key: 'marigold',  name: 'Golden Marigold Chai',  flower: 'marigold',  cost: 18, reward: 55, note: 'Spiced sunshine in a porcelain cup.' },
  { key: 'hibiscus',  name: 'Poppy Berry Iced Tea',  flower: 'poppy',     cost: 18, reward: 55, note: 'Tart crimson refresher with garden mint.' },
];

// Two gingham tables where townsfolk drop in for tea and conversation each day
const TABLE_SPOTS = [
  { x: 642, y: 585, bubbleFlip: false },
  { x: 985, y: 585, bubbleFlip: true },
];
const GUEST_POOL = ['iris', 'walt', 'marisol', 'nori', 'posy', 'finn', 'clara', 'theo'].filter((k) => CUSTOMERS[k]);
const CHAT_LINES = {
  iris:    'Nothing beats a quiet afternoon cup before hosting my next tea party!',
  walt:    'Ah, the smell of fresh flower tea takes me back forty summers.',
  marisol: 'Look at the sunlight coming through that arched window — pure magic.',
  nori:    'Best study spot in town. Headphones on, warm teacup in hand.',
  posy:    'Ben puts a tiny flower petal right on top of the saucer!',
  finn:    'Saving up coins, one errand at a time — got any sweet berry tea?',
  clara:   'A good book and a warm pot of tea could cure just about anything.',
  theo:    'Sketching the canal bridge this morning made me thirsty!',
};

function dailyGuests(today) {
  let seed = 41;
  for (const c of String(today)) seed = (seed * 33 + c.charCodeAt(0)) >>> 0;
  const rand = makeRand(seed);
  const pool = [...GUEST_POOL];
  return [0, 1].map((i) => {
    const who = pool.splice(Math.floor(rand() * pool.length), 1)[0];
    const tea = TEAS[Math.floor(rand() * TEAS.length)];
    return { who, tea, spot: TABLE_SPOTS[i] };
  });
}

const WALL_ITEMS = [
  { key: 'sleepingpuppypainting',  x: 724, y: 243, w: 68,  h: 66,  z: 1 },
  { key: 'picnic',                 x: 824, y: 247, w: 104, h: 102, z: 2 },
  { key: 'campfirepainting',       x: 929, y: 240, w: 62,  h: 60,  z: 3 },
  { key: 'tabbycatpainting',       x: 1017, y: 244, w: 78, h: 73,  z: 4 },
  { key: 'womanportraitpainting',  x: 719, y: 352, w: 70,  h: 68,  z: 5 },
  { key: 'beachpainting',          x: 812, y: 356, w: 88,  h: 87,  z: 6 },
  { key: 'weddingpainting',        x: 927, y: 358, w: 108, h: 101, z: 7 },
  { key: 'newbaby',                x: 1032, y: 355, w: 80,  h: 80,  z: 8 },
];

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

export default function GalleryScreen({ navigation }) {
  const { state, dispatch } = useGame();
  const [selected, setSelected] = useState(null);
  const [teaMenu, setTeaMenu] = useState(false);
  const [guestModal, setGuestModal] = useState(null);
  const [invOpen, setInvOpen] = useState(false);
  const [wave, setWave] = useState(1);
  useEffect(() => { if (!wave) return undefined; const t = setTimeout(() => setWave(0), 2600); return () => clearTimeout(t); }, [wave]);
  const [notice, notify] = useNotice();
  const [box, setBox] = useState({ w: 0, h: 0 });
  const sw = box.w, sh = box.h;

  const today = dayKey(Date.now());
  const guests = useMemo(() => dailyGuests(today), [today]);
  const teas = state.player.cafeTeas ?? {};
  const harvested = state.player.harvestedFlowers ?? {};
  const treatedToday = state.player.cafeTreatDay === today;
  const visitingPets = (state.player.ownedPets ?? []).filter((k) => !isOut(state.player, k)).slice(0, VISITS.length);

  const treatPets = () => {
    playSfx(SFX.pop, 0.9);
    if (!visitingPets.length) {
      notify({ title: 'Berry Cake Dome', subtitle: 'Adopt a pet next door and bring them in for a café treat!' });
      return;
    }
    if (treatedToday) {
      notify({ title: 'Happy Paws!', subtitle: 'Your pets already enjoyed their café pastry today.' });
      return;
    }
    dispatch({ type: 'CAFE_PET_TREAT', day: today, now: Date.now() });
    playSfx(SFX.coin, 0.8);
    notify({ title: 'Shared Café Treats!', subtitle: 'Every pet visiting the café feels extra loved (+hearts)!' });
  };

  return (
    <View style={styles.root} onLayout={(e) => setBox({ w: e.nativeEvent.layout.width, h: e.nativeEvent.layout.height })}>
      <Image source={GALLERY_BG} style={styles.bg} resizeMode="stretch" />

      {/* Community art wall paintings — tap to view/buy */}
      {WALL_ITEMS.map(({ key, x, y, w, h, z }) => {
        const cx = (x / PLOPPER_W) * sw, cy = (y / PLOPPER_H) * sh;
        const iw = (w / PLOPPER_W) * sw, ih = (h / PLOPPER_H) * sh;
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

      {/* Hanging baskets */}
      {sw > 0 && HANGING.map(([plant, pot, x, y], i) => {
        const h = 0.24 * sh, b = hangingBox(pot, h);
        return <View key={plant} pointerEvents="none" style={{ position: 'absolute', left: (x / PLOPPER_W) * sw - b.hookX, top: (y / PLOPPER_H) * sh }}><View style={{ position: 'absolute', left: b.hookX - 1.5, top: -(y / PLOPPER_H) * sh, width: 3, height: (y / PLOPPER_H) * sh + 6, backgroundColor: '#7a4a2a', borderLeftWidth: 0.7, borderRightWidth: 0.7, borderColor: '#3f2415' }} /><HangingArt pot={pot} plantKey={plant} stage={3} h={h} seed={i * 2.1} /></View>;
      })}

      {/* Daily townsfolk guests relaxing by the gingham café tables */}
      {sw > 0 && guests.map((g) => {
        const served = !!state.player.cafeServed?.[`${today}:${g.who}`];
        const gx = (g.spot.x / PLOPPER_W) * sw, gy = (g.spot.y / PLOPPER_H) * sh, gh = 0.28 * sh;
        return (
          <React.Fragment key={g.who}>
            <TouchableOpacity
              activeOpacity={0.85}
              accessibilityLabel={CUSTOMERS[g.who].name}
              onPress={() => { playSfx(SFX.tap, 0.8); setGuestModal(g); }}
              style={{ position: 'absolute', left: gx - gh * 0.32, top: gy - gh, width: gh * 0.64, height: gh, alignItems: 'center', justifyContent: 'flex-end', zIndex: 14 }}
            >
              <CustomerSprite customerKey={g.who} height={gh} />
            </TouchableOpacity>
            {!served && (
              <TouchableOpacity
                activeOpacity={0.85}
                onPress={() => { playSfx(SFX.tap, 0.8); setGuestModal(g); }}
                style={[styles.teaBadge, { left: gx - 16, top: gy - gh - 26 }]}
              >
                <Image source={BLOOM[g.tea.flower]} style={{ width: 20, height: 20 }} resizeMode="contain" />
              </TouchableOpacity>
            )}
          </React.Fragment>
        );
      })}

      {/* Visiting pets on the warm wooden floor */}
      {sw > 0 && visitingPets.map((k, i) => ({ k, x: VISITS[i][0], y: VISITS[i][1] })).sort((a, b) => a.y - b.y).map(({ k, x, y }) => (
        <PetRig key={k} petKey={k} x={(x / PLOPPER_W) * sw} y={(y / PLOPPER_H) * sh} height={((y - 324) * 0.24 / PLOPPER_H) * sh} roam={sw * 0.03} shadow />
      ))}

      {/* Ben behind the bar + clickable Teapot Bar & Berry Cake Cloche */}
      {sw > 0 && (
        <>
          <View pointerEvents="box-none" style={{ position: 'absolute', left: 0, top: 0, width: sw, height: (BAR.top / PLOPPER_H) * sh, overflow: 'hidden', zIndex: 20 }}>
            <TouchableOpacity activeOpacity={1} accessibilityLabel="Ben" onPress={() => { setWave((n) => n + 1); playSfx(SFX.tap, 0.8); setTeaMenu(true); }} style={{ position: 'absolute', left: ((BAR.x - BAR.h / 3) / PLOPPER_W) * sw, top: ((BAR.feet - BAR.h) / PLOPPER_H) * sh, width: (BAR.h * 2 / 3 / PLOPPER_W) * sw, height: (BAR.h / PLOPPER_H) * sh }}>
              {[[CUSTOMER_IMAGES.ben, !wave], [CUSTOMER_POSES.ben.wave, !!wave]].map(([src, on], i) => <Image key={i} source={src} resizeMode="contain" style={{ position: 'absolute', width: '100%', height: '100%', opacity: on ? 1 : 0 }} />)}
            </TouchableOpacity>
          </View>

          {/* Teapot & herb shelves hit area -> opens Botanical Tea Bar */}
          <TouchableOpacity
            accessibilityLabel="Botanical Tea Bar"
            activeOpacity={0.8}
            onPress={() => { playSfx(SFX.tap, 0.8); setTeaMenu(true); }}
            style={{ position: 'absolute', left: (24 / PLOPPER_W) * sw, top: (325 / PLOPPER_H) * sh, width: (155 / PLOPPER_W) * sw, height: (95 / PLOPPER_H) * sh, zIndex: 22 }}
          />

          {/* Berry cake dome cloche -> daily treat for visiting pets */}
          <TouchableOpacity
            accessibilityLabel="Berry Cake Dome"
            activeOpacity={0.8}
            onPress={treatPets}
            style={{ position: 'absolute', left: (182 / PLOPPER_W) * sw, top: (318 / PLOPPER_H) * sh, width: (86 / PLOPPER_W) * sw, height: (92 / PLOPPER_H) * sh, zIndex: 22 }}
          />

          {/* Cozy action button to open Tea Menu cleanly */}
          <View style={{ position: 'absolute', left: (72 / PLOPPER_W) * sw, bottom: 14, zIndex: 30 }}>
            <PaintedButton tone="green" label="Tea Bar" h={38} fontSize={14} onPress={() => { playSfx(SFX.tap, 0.8); setTeaMenu(true); }} style={{ width: 112 }} />
          </View>
        </>
      )}

      <CoinHUD />
      <ScreenHud sw={sw} sh={sh} onMap={() => navigation.navigate('Map')} onInventory={() => setInvOpen(true)} />

      {/* Botanical Tea Bar Sheet */}
      {teaMenu && (
        <Sheet title="Ben’s Botanical Tea Bar" width={540} onClose={() => setTeaMenu(false)}>
          <T size={13.5} body color={SOFT} style={{ marginBottom: 6 }}>
            Steep fragrant flower teas from blooms you grew (free!) or house leaves, then serve them to townsfolk visiting the café tables!
          </T>
          <ScrollView style={{ maxHeight: 250 }} showsVerticalScrollIndicator={false}>
            {TEAS.map((t, i) => {
              const cups = teas[t.key] ?? 0;
              const blooms = harvested[t.flower] ?? 0;
              const canBrew = blooms > 0 || state.player.coins >= t.cost;
              return (
                <View key={t.key} style={{ flexDirection: 'row', alignItems: 'center', gap: 10, paddingVertical: 8, borderTopWidth: i ? 1 : 0, borderTopColor: '#e6d0a6' }}>
                  <Image source={BLOOM[t.flower]} style={{ width: 38, height: 38 }} resizeMode="contain" />
                  <View style={{ flex: 1 }}>
                    <T size={15.5}>{t.name}{cups > 0 ? `  (${cups} steeped)` : ''}</T>
                    <T size={12} body color={SOFT}>{t.note}</T>
                  </View>
                  <PaintedButton
                    tone="green"
                    h={34}
                    fontSize={12.5}
                    disabled={!canBrew}
                    label={blooms > 0 ? 'Steep (1 bloom)' : `Steep (${t.cost}c)`}
                    onPress={() => {
                      dispatch({ type: 'BREW_TEA', teaKey: t.key, flowerKey: t.flower, costCoins: t.cost });
                      playSfx(SFX.pop, 0.85);
                    }}
                    style={{ width: 132 }}
                  />
                </View>
              );
            })}
          </ScrollView>
        </Sheet>
      )}

      {/* Visiting Guest Conversation & Tea Serving Sheet */}
      {guestModal && (() => {
        const g = guestModal, c = CUSTOMERS[g.who];
        const served = !!state.player.cafeServed?.[`${today}:${g.who}`];
        const cups = teas[g.tea.key] ?? 0;
        return (
          <Sheet title={`${c.name} at the Café`} width={500} onClose={() => setGuestModal(null)}>
            <View style={{ flexDirection: 'row', gap: 14, alignItems: 'center' }}>
              <View style={{ width: 96, alignItems: 'center' }}>
                <CustomerSprite customerKey={g.who} height={144} />
              </View>
              <View style={{ flex: 1, gap: 6 }}>
                <T size={14.5} body color="#4a2a10">{`“${served ? c.thanks : CHAT_LINES[g.who] ?? c.bio}”`}</T>
                {served ? (
                  <T size={13} color="#3f7a2e">{`${c.name} loved the ${g.tea.name}! Friendship grew closer.`}</T>
                ) : (
                  <View style={{ flexDirection: 'row', alignItems: 'center', gap: 8, marginTop: 4, backgroundColor: '#efe2ca', borderRadius: 10, padding: 8 }}>
                    <Image source={BLOOM[g.tea.flower]} style={{ width: 30, height: 30 }} resizeMode="contain" />
                    <View style={{ flex: 1 }}>
                      <T size={13.5}>{`Craving: ${g.tea.name}`}</T>
                      <T size={12} body color={SOFT}>{`Pays ${g.tea.reward} coins + friendship`}</T>
                    </View>
                  </View>
                )}
              </View>
            </View>
            {!served && (
              <View style={{ flexDirection: 'row', justifyContent: 'flex-end', gap: 10, marginTop: 10 }}>
                {cups === 0 && (
                  <PaintedButton
                    tone="cream"
                    h={36}
                    fontSize={13}
                    label="Open Tea Bar"
                    onPress={() => { setGuestModal(null); setTeaMenu(true); }}
                    style={{ width: 132 }}
                  />
                )}
                <PaintedButton
                  tone="green"
                  h={36}
                  fontSize={13.5}
                  disabled={cups === 0}
                  label={cups > 0 ? `Serve Tea (+${g.tea.reward}c)` : 'Steep at Bar first'}
                  onPress={() => {
                    dispatch({ type: 'SERVE_CAFE', customerKey: g.who, teaKey: g.tea.key, rewardCoins: g.tea.reward, day: today });
                    playSfx(SFX.coin, 0.9);
                  }}
                  style={{ width: 164 }}
                />
              </View>
            )}
          </Sheet>
        );
      })()}

      {selected && (
        <BuyModal
          paintingKey={selected}
          onClose={() => setSelected(null)}
          onBought={(p) => notify({ icon: PAINTING_IMAGES[selected], title: `Bought ${p.name}!`, subtitle: 'Hang it at home or in an apartment with Decorate!' })}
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
  teaBadge: {
    position: 'absolute', width: 32, height: 32, borderRadius: 16,
    backgroundColor: '#fdf0d6', borderWidth: 2, borderColor: '#8a5a2a',
    alignItems: 'center', justifyContent: 'center', zIndex: 25,
  },
  modalOverlay: {
    ...StyleSheet.absoluteFillObject,
    backgroundColor: 'rgba(40,22,10,0.55)',
    alignItems: 'center', justifyContent: 'center', zIndex: 200,
  },
  title: { fontFamily: 'PottedSerif', fontSize: 19, color: '#4a2a14' },
  price: { fontFamily: 'PottedSerif', fontSize: 18, color: '#6b4423' },
  owned: { fontFamily: 'PottedSerif', fontSize: 15, color: '#3f7a2e' },
});
