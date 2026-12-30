import React, { useState, useMemo } from 'react';
import { count } from '../engine/words';
import PaintedButton from '../components/PaintedButton';
import { Image, StyleSheet, Text, Platform , ScrollView } from 'react-native';
import { View, TouchableOpacity } from '../components/Frame';
import { useGame } from '../context/GameContext';
import { TRADE_BG, TRADE_IMAGES, UI_IMAGES, SET_UI, SFX } from '../engine/assets';
import { SCALE_PARTS } from '../engine/tradeArt';
import { getDailyTrades, TRADE_FLOWERS } from '../constants/gameData';
import ScreenHud from '../components/ScreenHud';
import { useNotice } from '../components/PurchaseNotice';
import { useBack } from '../engine/back';
import { playSfx } from '../engine/audio';

const SERIF = Platform.select({ web: 'PottedSerif', default: 'PottedSerif' });

// The stall's own scales, small and still, while nothing is chosen yet.
const LittleScales = ({ w }) => {
  const k = w / 657; // the scales reach from x 355 to 1012 and y 105 to 565 in the stall picture
  return (
    <View style={{ width: w, height: 460 * k, marginBottom: 8 }}>
      {['stand', 'beam', 'left', 'right'].map((n) => { const [x, y, pw, ph] = SCALE_PARTS[n].at; return <Image key={n} source={SCALE_PARTS[n].src} resizeMode="stretch" style={{ position: 'absolute', left: (x - 355) * k, top: (y - 105) * k, width: pw * k, height: ph * k }} />; })}
    </View>
  );
};

const PlateBtn = ({ tone, label, onPress, w = 120, h = 40, disabled }) => <PaintedButton tone={tone || 'btnGreen'} label={label} onPress={onPress} h={h} disabled={disabled} fontSize={13} style={{ width: w }} />;

// The flower market: today's six wanted flowers on the left; pick one and sell it on the right.
export default function TradingScreen({ navigation }) {
  const { state, dispatch } = useGame();
  const harvested = state.player.harvestedFlowers ?? {};
  const offers = useMemo(() => getDailyTrades(harvested), []);
  const [invOpen, setInvOpen] = useState(false);
  const [activeKey, setActiveKey] = useState(null);
  const [qty, setQty] = useState(1);
  const [notice, notify] = useNotice(1700, 62);
  const [box, setBox] = useState({ w: 0, h: 0 });

  useBack(invOpen, () => setInvOpen(false));
  const active = offers.find((o) => o.key === activeKey) || null;
  const have = active ? (harvested[active.key] ?? 0) : 0;
  const total = active ? qty * active.price : 0;

  const pick = (offer) => {
    if ((harvested[offer.key] ?? 0) <= 0) { notify({ icon: TRADE_IMAGES[offer.img], title: offer.name, subtitle: 'None left in your bag. Grow some more to sell.' }); return; }
    setActiveKey(offer.key); setQty(1);
  };

  const sell = () => {
    if (!active || have <= 0) return;
    dispatch({ type: 'TRADE_FLOWERS', flowerKey: active.key, qty, unitPrice: active.price }); playSfx(SFX.coin, 1);
    notify({ icon: TRADE_IMAGES[active.img], title: `Sold ${count(qty, active.name)}`, subtitle: `You earned ${total} coins.` });
    setActiveKey(null);
  };

  return (
    <View style={styles.root} onLayout={(e) => setBox({ w: e.nativeEvent.layout.width, h: e.nativeEvent.layout.height })}>
      <Image source={TRADE_BG} style={styles.bg} resizeMode="stretch" />
      <View style={styles.haze} />

      <View style={styles.panel}>
        <TouchableOpacity accessibilityLabel="Close" hitSlop={12} onPress={() => navigation.goBack()} style={styles.close}><Image source={SET_UI.close.src} style={{ width: 32, height: 31 }} resizeMode="contain" /></TouchableOpacity>
        <View style={styles.purse}><Image source={UI_IMAGES.goldcoins} style={{ width: 20, height: 20 }} resizeMode="contain" /><Text style={styles.purseTxt}>{state.player.coins}</Text></View>
        <Text style={styles.title}>Flower market</Text>
        <Text style={styles.sub}>Today the market wants these. Prices change every day.</Text>

        <View style={{ flexDirection: 'row', gap: 14 }}>
          {/* today's six */}
          <View style={styles.grid}>
            {offers.map((o) => {
              const n = harvested[o.key] ?? 0;
              return (
                <TouchableOpacity key={o.key} activeOpacity={0.85} onPress={() => pick(o)} style={[styles.tile, active?.key === o.key && styles.tileOn, n <= 0 && { opacity: 0.55 }]}>
                  <Image source={TRADE_IMAGES[o.img]} style={{ width: 54, height: 50 }} resizeMode="contain" />
                  <View style={styles.priceRow}>
                    <Image source={UI_IMAGES.goldcoins} style={{ width: 16, height: 16 }} resizeMode="contain" />
                    <Text style={styles.tilePrice}>{o.price}</Text>
                  </View>
                  <View style={[styles.badge, n <= 0 && { backgroundColor: '#a89a86' }]}><Text style={styles.badgeTxt}>{n}</Text></View>
                </TouchableOpacity>
              );
            })}
          </View>

          {/* what you are selling */}
          <View style={styles.detail}>
            {!active ? (
              <View style={{ flex: 1, alignItems: 'center', justifyContent: 'center' }}>
                <LittleScales w={210} />
                <Text style={styles.name}>Pick a flower to sell</Text>
                <Text style={styles.sub}>Tap one on the left, or open My flowers.</Text>
              </View>
            ) : (
              <View style={{ flexDirection: 'row', gap: 12, alignItems: 'flex-start' }}>
                <View style={styles.pic}><Image source={TRADE_IMAGES[active.img]} style={{ width: 72, height: 70 }} resizeMode="contain" /></View>
                <View style={{ flex: 1 }}>
                  <Text style={styles.name}>{active.name}</Text>
                  <View style={styles.rowLine}><Text style={styles.key}>Price each</Text><Text style={styles.val}>{active.price} coins</Text></View>
                  <View style={styles.rowLine}><Text style={styles.key}>You have</Text><Text style={styles.val}>{have}</Text></View>
                  <View style={styles.qtyRow}>
                    <TouchableOpacity onPress={() => setQty((q) => Math.max(1, q - 1))} hitSlop={10} activeOpacity={0.8}><Image source={SET_UI.left.src} style={styles.arrow} resizeMode="contain" /></TouchableOpacity>
                    <View style={styles.qtyBox}><Text style={styles.qtyNum}>{qty}</Text></View>
                    <TouchableOpacity onPress={() => setQty((q) => Math.min(have, q + 1))} hitSlop={10} activeOpacity={0.8}><Image source={SET_UI.right.src} style={styles.arrow} resizeMode="contain" /></TouchableOpacity>
                    <PlateBtn label="All" onPress={() => setQty(have)} w={54} h={34} />
                  </View>
                </View>
              </View>
            )}
            {active ? (
              <View style={styles.footer}>
                <View style={styles.priceRow}>
                  <Image source={UI_IMAGES.goldcoins} style={{ width: 24, height: 24 }} resizeMode="contain" />
                  <Text style={styles.total}>{total}</Text>
                </View>
                <View style={{ flexDirection: 'row', gap: 8 }}>
                  <PlateBtn tone="cream" label="Cancel" onPress={() => setActiveKey(null)} w={92} h={38} />
                  <PlateBtn tone="btnGreen" label={`Sell ${qty}`} onPress={sell} w={112} h={38} color="#4a2a10" />
                </View>
              </View>
            ) : null}
          </View>
        </View>

        <View style={{ alignItems: 'center', marginTop: 8 }}>
          <PlateBtn label="My flowers" onPress={() => setInvOpen(true)} w={140} h={40} />
        </View>
      </View>

      <ScreenHud sw={box.w} sh={box.h} onMap={() => navigation.navigate('Map')} />

      {invOpen && (
        <TouchableOpacity activeOpacity={1} style={styles.overlay} onPress={() => setInvOpen(false)}>
          <TouchableOpacity activeOpacity={1} style={[styles.panel, { width: '60%' }]}>
            <TouchableOpacity hitSlop={12} onPress={() => setInvOpen(false)} style={styles.close}><Image source={SET_UI.close.src} style={{ width: 32, height: 31 }} resizeMode="contain" /></TouchableOpacity>
            <Text style={styles.title}>My flowers</Text>
            <Text style={styles.sub}>Tap one the market wants today to sell it.</Text>
            {Object.entries(harvested).filter(([, n]) => n > 0).length === 0 ? (
              <Text style={[styles.sub, { textAlign: 'center', paddingVertical: 20 }]}>No harvested flowers yet.</Text>
            ) : (
              <ScrollView style={{ maxHeight: 250 }} contentContainerStyle={styles.invGrid}>
                {offers.concat([]).length >= 0 && Object.entries(harvested).filter(([, n]) => n > 0).map(([key, n]) => {
                  const o = offers.find((x) => x.key === key);
                  const img = TRADE_IMAGES[TRADE_FLOWERS[key]?.img];
                  return (
                    <TouchableOpacity key={key} disabled={!o} activeOpacity={0.85} onPress={() => { setInvOpen(false); pick(o); }} style={[styles.tile, !o && { opacity: 0.4 }]}>
                      {img ? <Image source={img} style={{ width: 54, height: 50 }} resizeMode="contain" /> : <Text style={styles.sub}>{key}</Text>}
                      <View style={styles.badge}><Text style={styles.badgeTxt}>{n}</Text></View>
                    </TouchableOpacity>
                  );
                })}
              </ScrollView>
            )}
          </TouchableOpacity>
        </TouchableOpacity>
      )}
      {notice}
    </View>
  );
}

const styles = StyleSheet.create({
  root: { flex: 1, backgroundColor: '#1a1208' },
  bg: { position: 'absolute', top: 0, left: 0, right: 0, bottom: 0, width: '100%', height: '100%' },
  haze: { ...StyleSheet.absoluteFillObject, backgroundColor: 'rgba(30,18,6,0.45)' },
  panel: { position: 'absolute', alignSelf: 'center', top: '7%', width: '80%', backgroundColor: '#f3e0b6', borderWidth: 4, borderColor: '#8a5a2a', borderRadius: 18, paddingHorizontal: 18, paddingVertical: 11 },
  overlay: { ...StyleSheet.absoluteFillObject, backgroundColor: 'rgba(0,0,0,0.55)', alignItems: 'center', justifyContent: 'center', zIndex: 200 },
  title: { fontFamily: SERIF, fontSize: 20.5, color: '#4a2a10' },
  sub: { fontFamily: SERIF, fontSize: 14, color: '#7a5030', marginBottom: 8 },
  grid: { width: 226, flexDirection: 'row', flexWrap: 'wrap', gap: 8, alignContent: 'flex-start' },
  tile: { width: 68, height: 80, borderRadius: 12, alignItems: 'center', justifyContent: 'center' },
  tileOn: { backgroundColor: '#d6e2a8' },
  priceRow: { flexDirection: 'row', alignItems: 'center', gap: 4 },
  tilePrice: { fontFamily: SERIF, fontSize: 13, color: '#4a2a10' },
  badge: { position: 'absolute', right: 2, top: 0, backgroundColor: '#8a5a2a', borderRadius: 9, minWidth: 18, height: 18, alignItems: 'center', justifyContent: 'center', paddingHorizontal: 4 },
  badgeTxt: { fontFamily: SERIF, fontSize: 11.5, color: '#fff3d0' },
  detail: { flex: 1, minHeight: 190, justifyContent: 'space-between', paddingLeft: 6 },
  pic: { width: 87, height: 87, borderRadius: 14, backgroundColor: '#efe2ca', borderWidth: 2, borderColor: '#cbb08a', alignItems: 'center', justifyContent: 'center' },
  name: { fontFamily: SERIF, fontSize: 20.5, color: '#4a2a10' },
  rowLine: { flexDirection: 'row', justifyContent: 'space-between', borderTopWidth: 1, borderTopColor: '#e2d2b4', paddingVertical: 5 },
  key: { fontFamily: SERIF, fontSize: 14, color: '#7a5030' },
  val: { fontFamily: SERIF, fontSize: 13, color: '#4a2a10' },
  qtyRow: { flexDirection: 'row', alignItems: 'center', justifyContent: 'space-between', gap: 4, marginTop: 16 },
  arrow: { width: 30, height: 30 },
  qtyBox: { minWidth: 44, paddingVertical: 4, alignItems: 'center', backgroundColor: '#fff6df', borderWidth: 2, borderColor: '#cbb08a', borderRadius: 10 },
  qtyNum: { fontFamily: SERIF, fontSize: 18.5, color: '#4a2a10' },
  footer: { flexDirection: 'row', alignItems: 'center', justifyContent: 'space-between', marginTop: 18 },
  total: { fontFamily: SERIF, fontSize: 22, color: '#4a2a10' },
  purse: { position: 'absolute', right: 54, top: 13, flexDirection: 'row', alignItems: 'center', gap: 5, zIndex: 5 },
  purseTxt: { fontFamily: SERIF, fontSize: 16, color: '#4a2a10' },
  close: { position: 'absolute', right: 10, top: 8, zIndex: 5 },
  invGrid: { flexDirection: 'row', flexWrap: 'wrap', gap: 10, justifyContent: 'center', paddingTop: 6 },
});
