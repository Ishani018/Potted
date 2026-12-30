import React, { useCallback } from 'react';
import { StyleSheet } from 'react-native';
import { View, TouchableOpacity } from './Frame';
import { useGame } from '../context/GameContext';
import { isShielded, formatDuration } from '../constants/gameData';
import { maxStageFor } from '../engine/gameEngine';
import { T } from './Sheet';
import HeldSeedBanner from './HeldSeedBanner';
import RemedyIcon from './RemedyIcon';
import { supplySlot } from './SupplyTile';

// The bag of herbalist remedies, shown in the garden rooms. Tap a remedy to pick
// it up (tap again to put it back), then tap a plant to use it. Hidden while the
// bag is empty. Position is in the 1376×768 base space, next to the inventory button.
const PLOPPER_W = 1376;
const PLOPPER_H = 768;
const SLOT0 = 1;   // the tiles before it in the bottom row (the bag, the pots)

const HINTS = {
  balm: 'Tap a plant with a bug on it',
  sachet: 'Tap a growing plant to hang the sachet on it',
};

export default function RemedyBar({ sw, sh, slot0 = SLOT0 }) {
  const { state, dispatch } = useGame();
  if (!sw || !sh) return null;
  const rem = state.player.remedies ?? {};
  const held = state.heldRemedy;
  const kinds = ['balm', 'sachet'].filter((k) => (rem[k] ?? 0) > 0);

  const item = supplySlot(0, sw, sh).size;

  return (
    <>
      {kinds.map((k, i) => {
        const on = held === k;
        return (
          <TouchableOpacity
            key={k}
            activeOpacity={0.8}
            onPress={() => dispatch({ type: 'HOLD_REMEDY', kind: k })}
            style={[styles.slot, on && styles.slotOn, { left: supplySlot(slot0 + i, sw, sh).cx - item / 2, top: supplySlot(0, sw, sh).cy - item / 2, width: item, height: item }]}
          >
            <RemedyIcon kind={k} size={item * 0.72} />
            <View style={styles.badge}><T size={12.5} color="#fff3d0">{rem[k]}</T></View>
          </TouchableOpacity>
        );
      })}
      {held && (
        <HeldSeedBanner
          icon={(size) => <RemedyIcon kind={held} size={size} />}
          hint={HINTS[held]}
          onCancel={() => dispatch({ type: 'CLEAR_REMEDY' })}
        />
      )}
    </>
  );
}

// Use inside a room: returns tryUse(slot) → true if a remedy is armed (the tap was
// handled, with a toast saying what happened), false to let the tap open the plant.
export function useRemedyUse(showToast) {
  const { state, dispatch } = useGame();
  const held = state.heldRemedy;
  return useCallback((slot) => {
    if (!held) return false;
    if (held === 'balm') {
      if (!slot.pest) { showToast('No bug on this plant'); return true; }
      dispatch({ type: 'USE_REMEDY', slotId: slot.slotId });
      return true;
    }
    if (slot.stage >= maxStageFor(slot.type, slot.flowerKey)) { showToast('Already in full bloom, it needs no protection'); return true; }
    if (isShielded(slot)) { showToast(`Already protected for ${formatDuration(slot.shieldUntil - Date.now())}`); return true; }
    dispatch({ type: 'USE_REMEDY', slotId: slot.slotId });
    return true;
  }, [held, dispatch, showToast]);
}

const styles = StyleSheet.create({
  slot: {
    position: 'absolute', zIndex: 30, alignItems: 'center', justifyContent: 'center',
    backgroundColor: '#f3e0b6', borderWidth: 3, borderColor: '#8a5a2a', borderRadius: 14,
  },
  slotOn: { borderColor: '#2f5a22', backgroundColor: '#d6e2a8' },
  badge: {
    position: 'absolute', right: -6, bottom: -6, backgroundColor: '#8a5a2a',
    borderWidth: 0, borderRadius: 10, minWidth: 20, height: 20, alignItems: 'center', justifyContent: 'center',
  },
});
