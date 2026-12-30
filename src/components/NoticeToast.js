import React, { useEffect } from 'react';
import PaintedButton from './PaintedButton';
import { Text, Image, StyleSheet, Platform } from 'react-native';
import { View, TouchableOpacity } from './Frame';
import { SET_UI } from '../engine/assets';

const SERIF = Platform.select({ web: 'PottedSerif', default: 'PottedSerif' });
import { useGame } from '../context/GameContext';

// Shows queued game notices (pet gifts, bugs caught, lucky harvests) one at a
// time at the top of the screen, on whichever screen you're on.
const SHOW_MS = 2800;

const CALM = ['Map', 'Home'];           // a card with buttons waits until you are here, so it never sits on top of a customer or a job

export default function NoticeToast({ hidden, route, onVisit }) {
  const { state, dispatch } = useGame();
  const calm = CALM.includes(route);
  const notice = (state.notices ?? []).find((n) => !n.kind || calm);
  hidden = hidden || !!state.awaySummary; // wait for the welcome-back card

  useEffect(() => {
    if (!notice || hidden || notice.kind === 'back') return;   // a returned pet's box waits for you; a stray stays at the Foster Center anyway
    const t = setTimeout(() => dispatch({ type: 'SHIFT_NOTICE', id: notice.id }), notice.kind ? 9000 : SHOW_MS);
    return () => clearTimeout(t);
  }, [notice?.id, hidden]);

  if (!notice || hidden) return null;
  if (notice.kind) {
    const pet = notice.kind === 'back';
    return (
      <View style={styles.side} pointerEvents="box-none">
        <View style={[styles.pill, { maxWidth: '100%', paddingHorizontal: 12 }]}>
          <View style={{ flexShrink: 1 }}>
            <Text style={styles.strayTitle}>{notice.title}</Text>
            <Text style={styles.strayText}>{notice.text}</Text>
          </View>
          <PaintedButton label={pet ? 'Open box' : 'Go see'} tone="green" h={32} fontSize={13} onPress={() => { dispatch({ type: 'SHIFT_NOTICE', id: notice.id }); if (pet) dispatch({ type: 'COLLECT_ADVENTURE', petKey: notice.petKey, now: Date.now(), seed: Math.random() }); else if (onVisit) onVisit(); }} />
          <PaintedButton label="Later" tone="cream" h={32} fontSize={13} onPress={() => dispatch({ type: 'SHIFT_NOTICE', id: notice.id })} />
        </View>
      </View>
    );
  }
  return (
    <View style={styles.wrap} pointerEvents="none">
      <View style={styles.pill}>
        <Text style={styles.text}>{notice.text}</Text>
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  wrap: { position: 'absolute', top: 12, left: 0, right: 0, alignItems: 'center', zIndex: 9400 },
  side: { position: 'absolute', top: 12, left: 296, right: 66, alignItems: 'flex-end', zIndex: 9400 },     // clear of the buttons in both top corners
  pill: {
    flexDirection: 'row', alignItems: 'center', gap: 10,
    backgroundColor: '#f3e0b6', borderRadius: 16, borderWidth: 3, borderColor: '#8a5a2a',
    paddingHorizontal: 18, paddingVertical: 8, maxWidth: '78%',
  },
  strayTitle: { color: '#4a2a10', fontSize: 14, fontFamily: SERIF },
  strayText: { color: '#6a4524', fontSize: 13, fontFamily: 'Nunito' },
  text: { color: '#4a2a10', fontSize: 13.5, fontFamily: SERIF, flexShrink: 1, textAlign: 'center' },
});
