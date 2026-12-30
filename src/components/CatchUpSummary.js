import React from 'react';
import PaintedButton from './PaintedButton';
import { Text, Image, Platform, StyleSheet } from 'react-native';
import { View, TouchableOpacity } from './Frame';
import { useGame } from '../context/GameContext';
import { UI_IMAGES, SET_UI } from '../engine/assets';
import { ROOM_NAMES } from '../constants/gameData';
import { useBack } from '../engine/back';

// "While you were away" card. Shown once after coming back to the game (the
// summary is built by TICK in GameContext); dismissed with the button.

function formatAway(ms) {
  const mins = Math.floor(ms / 60000);
  const d = Math.floor(mins / 1440);
  const h = Math.floor((mins % 1440) / 60);
  const m = mins % 60;
  if (d > 0) return `${d} ${d > 1 ? 'days' : 'day'}`;
  if (h > 0) return `${h}h ${m}m`;
  return `${m}m`;
}

function plural(n, one, many) {
  return `${n} ${n === 1 ? one : many}`;
}

function roomLine(r) {
  const parts = [];
  if (r.ready) parts.push(plural(r.ready, 'ready to pick', 'ready to pick'));
  if (r.thirsty) parts.push(plural(r.thirsty, 'thirsty', 'thirsty'));
  if (r.pests) parts.push(plural(r.pests, 'bug', 'bugs'));
  if (r.wilting) parts.push(plural(r.wilting, 'wilting', 'wilting'));
  return parts.join(' · ');
}

export default function CatchUpSummary({ hidden }) {
  const { state, dispatch } = useGame();
  const summary = state.awaySummary;
  useBack(!!summary && !hidden, () => dispatch({ type: 'DISMISS_SUMMARY' }));
  if (!summary || hidden) return null;

  const rooms = Object.entries(summary.rooms)
    .map(([room, r]) => ({ room, line: roomLine(r) }))
    .filter((r) => r.line);

  return (
    <View style={styles.overlay}>
      <View style={styles.panel}>
        <Text style={styles.title}>Welcome back!</Text>
        <Text style={styles.sub}>You were away for {formatAway(summary.awayMs)}</Text>

        {rooms.length === 0 && summary.coins <= 0 && !(summary.newPests > 0) ? (
          <Text style={styles.note}>Everything is just as you left it.</Text>
        ) : null}

        {rooms.map(({ room, line }) => (
          <View key={room} style={styles.row}>
            <Text style={styles.room}>{ROOM_NAMES[room] ?? `Room ${room}`}</Text>
            <Text style={styles.line}>{line}</Text>
          </View>
        ))}

        {summary.newPests > 0 && (
          <Text style={styles.note}>
            {plural(summary.newPests, 'bug', 'bugs')} moved in while you were gone. Tap a plant with a bug to see how to shoo it.
          </Text>
        )}

        {summary.coins > 0 && (
          <View style={styles.coinRow}>
            <Image source={UI_IMAGES.goldcoins} style={styles.coin} resizeMode="contain" />
            <Text style={styles.coinTxt}>Your hanging plants earned {summary.coins} coins</Text>
          </View>
        )}

        <PaintedButton tone="green" label="Let's go!" h={44} fontSize={16} onPress={() => dispatch({ type: 'DISMISS_SUMMARY' })} style={{ width: 150, alignSelf: 'center', marginTop: 10 }} />
      </View>
    </View>
  );
}

const HEAD = Platform.select({ web: 'PottedSerif', default: 'PottedSerif' });
const BODY = Platform.select({ web: 'Nunito', default: 'Nunito' });

const styles = StyleSheet.create({
  overlay: {
    ...StyleSheet.absoluteFillObject,
    backgroundColor: 'rgba(0,0,0,0.6)',
    alignItems: 'center', justifyContent: 'center', zIndex: 9500,
  },
  panel: { width: 380, maxWidth: '86%', backgroundColor: '#f3e0b6', borderWidth: 4, borderColor: '#8a5a2a', borderRadius: 18, paddingHorizontal: 16, paddingTop: 16, paddingBottom: 18, alignItems: 'center' },
  title: { fontFamily: HEAD, fontSize: 24.5, color: '#4a2a10' },
  sub: { fontFamily: 'Nunito', color: '#7a5030', fontSize: 13, marginBottom: 10 },
  row: { alignSelf: 'stretch', flexDirection: 'row', alignItems: 'center', gap: 10, paddingVertical: 6, borderTopWidth: 1, borderTopColor: '#e2d2b4' },
  room: { fontFamily: HEAD, color: '#4a2a10', fontSize: 13, width: 100 },
  line: { flex: 1, fontFamily: 'Nunito', color: '#6a4524', fontSize: 13 },
  note: { fontFamily: 'Nunito', color: '#6a4524', fontSize: 12.5, marginTop: 6, textAlign: 'center' },
  coinRow: { flexDirection: 'row', alignItems: 'center', gap: 6, marginTop: 8 },
  coin: { width: 22, height: 22 },
  coinTxt: { fontFamily: 'Nunito', color: '#4a2a10', fontSize: 12.5 },
  btn: { width: 150, height: 44, marginTop: 16, marginBottom: 2, alignItems: 'center', justifyContent: 'center', overflow: 'hidden' },
  btnTxt: { fontFamily: HEAD, fontSize: 15.5, color: '#4a2a10' },
});
