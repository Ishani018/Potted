import React, { useEffect, useState } from 'react';
import { View, Text, Image, StyleSheet } from 'react-native';
import { useGame } from '../context/GameContext';
import { MAP_BG, SFX } from '../engine/assets';
import { dayKey } from '../engine/petEffects';
import { playSfx } from '../engine/audio';
import CoinHUD from '../components/CoinHUD';
import ScreenHud from '../components/ScreenHud';
import Sheet, { T, Coins, SOFT } from '../components/Sheet';
import PaintedButton from '../components/PaintedButton';

// The Clocktower and Post Office: three small daily quests, counted from your first visit each day.
const QUESTS = [
  { id: 'grow', text: 'Harvest 2 flowers', need: 2, coins: 40, have: (p, b) => (p.harvestCount ?? 0) - b.harvest },
  { id: 'serve', text: 'Serve a customer at the florist', need: 1, coins: 50, have: (p, b) => (p.customersServed ?? 0) - b.served },
  { id: 'wild', text: 'Pick 2 wildflowers in town', need: 2, coins: 30, have: (p, b, day) => (p.wild?.day === day ? p.wild.got.length : 0) },
];

export default function PostOfficeScreen({ navigation }) {
  const { state, dispatch } = useGame();
  const [box, setBox] = useState({ w: 0, h: 0 });
  const day = dayKey(Date.now()), p = state.player, q = p.quests;
  useEffect(() => { dispatch({ type: 'QUEST_START', day }); }, [day]);
  const ready = q?.day === day;
  const done = ready ? QUESTS.filter((x) => q.claimed.includes(x.id)).length : 0;

  return (
    <View style={styles.root} onLayout={(e) => setBox({ w: e.nativeEvent.layout.width, h: e.nativeEvent.layout.height })}>
      <Image source={MAP_BG} style={styles.bg} resizeMode="cover" blurRadius={4} />
      <View style={styles.dim} />
      <Sheet title="Post Office" width={520} onClose={() => navigation.navigate('Map')} right={<T size={13} color={SOFT}>{`${done} of ${QUESTS.length} today`}</T>}>
        <T size={14} body color={SOFT} style={{ marginBottom: 4 }}>The clock above chimes at dawn. Fresh errands arrive each morning.</T>
        {ready && QUESTS.map((x, i) => {
          const n = Math.min(x.need, Math.max(0, x.have(p, q.base, day))), ok = n >= x.need, got = q.claimed.includes(x.id);
          return (
            <View key={x.id} style={{ flexDirection: 'row', alignItems: 'center', gap: 12, paddingVertical: 10, borderTopWidth: i ? 1 : 0, borderTopColor: '#e6d0a6' }}>
              <View style={{ flex: 1 }}>
                <T size={16.5}>{x.text}</T>
                <T size={12.5} body color={SOFT}>{got ? 'Done. Thank you!' : `${n} of ${x.need}`}</T>
              </View>
              <Coins n={x.coins} size={16} />
              <PaintedButton label={got ? 'Claimed' : 'Collect'} tone="green" h={34} fontSize={13} disabled={!ok || got} onPress={() => { dispatch({ type: 'QUEST_CLAIM', id: x.id, coins: x.coins, day }); playSfx(SFX.coin, 0.9); }} style={{ width: 96 }} />
            </View>
          );
        })}
        {done === QUESTS.length && <T size={14} color="#3f7a2e" style={{ marginTop: 8, textAlign: 'center' }}>All done. Come back tomorrow for new errands.</T>}
      </Sheet>
      <CoinHUD />
      <ScreenHud sw={box.w} sh={box.h} onMap={() => navigation.navigate('Map')} />
    </View>
  );
}

const styles = StyleSheet.create({
  root: { flex: 1, backgroundColor: '#1a1208' },
  bg: { position: 'absolute', top: 0, left: 0, right: 0, bottom: 0, width: '100%', height: '100%' },
  dim: { position: 'absolute', top: 0, left: 0, right: 0, bottom: 0, backgroundColor: 'rgba(30,16,8,0.45)' },
});
