import React, { useEffect, useState } from 'react';
import { View, Image, TouchableOpacity, StyleSheet } from 'react-native';
import { useGame } from '../context/GameContext';
import { UI } from '../engine/ui';
import { hungPoint } from '../engine/snapPoints';
import { PixelPanel, PixelButton, PixelText } from './Pixel';
import { useLayout } from '../context/LayoutContext';
import { projectSize } from '../engine/project';
import { msUntilThirsty, maxStageFor, pickingsLeft } from '../engine/gameEngine';
import { POTTED_FLOWERS, HANGING_PLANTS, formatDuration, pestInfo, isShielded } from '../constants/gameData';
import { useBack } from '../engine/back';

// Re-render every `ms` so countdowns tick while the popup is open.
function useNow(ms = 1000) {
  const [now, setNow] = useState(Date.now());
  useEffect(() => {
    const t = setInterval(() => setNow(Date.now()), ms);
    return () => clearInterval(t);
  }, [ms]);
  return now;
}

// What the plant needs right now → { text, color }.
function plantStatus(slot, now) {
  const max = maxStageFor(slot.type, slot.flowerKey);
  if (slot.pest) {
    const p = pestInfo(slot.pest);
    return { text: `${p.name} on it! ${p.verb}`, color: '#b04a2a' };
  }
  if (slot.stage >= max) {
    return slot.type === 'potted'
      ? { text: 'In full bloom!', color: '#3f7a2e' }
      : { text: 'Full bloom: earning coins', color: '#3f7a2e' };
  }
  if (slot.wilting) return { text: 'Wilting. Water me!', color: '#b04a2a' };
  const wait = msUntilThirsty(slot, now);
  if (wait === 0) return { text: 'Thirsty. Water me!', color: '#2a6a9a' };
  return { text: `Thirsty in ${formatDuration(wait)}`, color: '#6a4524' };
}

// The little menu beside a plant: what it needs, and what you can do with it.
export default function PlantPopup({ slot: tapped, position, onHarvest, onRemove, onClose, onPots, onPlant }) {
  const { width: sw, height: sh } = useLayout();
  const now = useNow(1000);
  const { state, dispatch } = useGame();
  const [sure, setSure] = useState(false);     // taking a plant out needs a second tap
  useBack(!!tapped, onClose);
  if (!tapped) return null;
  const slot = state.slots[tapped.slotId] ?? tapped;
  const isHang = slot.type === 'hanging';
  const canHarvest = !!slot.flowerKey && slot.stage >= maxStageFor(slot.type, slot.flowerKey);
  const hasPlant = !!slot.flowerKey;
  const others = canHarvest ? Object.values(state.slots).filter((q) => q.room === slot.room && q.slotId !== slot.slotId && q.flowerKey && !q.pest && q.stage >= maxStageFor(q.type, q.flowerKey)) : [];
  const name = POTTED_FLOWERS[slot.flowerKey]?.name ?? HANGING_PLANTS[slot.flowerKey]?.name;
  const status = hasPlant ? plantStatus(slot, now) : null;
  const shielded = hasPlant && isShielded(slot, now);

  // It opens beside the plant, never on top of it, so you see what you change.
  const W = 176, BTN = 38;
  const H = 34 + (hasPlant ? (slot.pest ? 88 : 58) : 0) + (shielded ? 16 : 0) + (canHarvest ? (BTN + 8) * (others.length ? 2 : 1) : 0) + (isHang ? 48 : 0) + (BTN + 8) * (hasPlant ? 2 : 3);
  const half = projectSize(isHang ? 92 : 78, sw, sh);
  const left = position.x + half + W + 8 < sw ? position.x + half : Math.max(8, position.x - half - W);
  const midY = position.y + projectSize(isHang ? 100 : -80, sw, sh);
  const top = Math.max(8, Math.min(midY - H / 2, sh - H - 8));
  const step = (d) => { const p = hungPoint(position, (slot.drop || 0) + d); dispatch({ type: 'HANG_POT', slotId: slot.slotId, drop: p.drop }); };

  return (
    <TouchableOpacity style={styles.overlay} activeOpacity={1} onPress={onClose}>
      <View style={[styles.popup, { left, top, width: W }]}>
        <PixelPanel>
          <View style={{ gap: 8 }}>
            {hasPlant && (
              <View style={styles.info}>
                <PixelText size={13}>{name ?? ''}</PixelText>
                <PixelText size={10} color={status.color} style={{ textAlign: 'center' }}>{status.text}</PixelText>
                <PixelText size={9} color="#7a5030" style={{ textAlign: 'center' }}>{pickingsLeft(slot) > 1 ? `Can be picked ${pickingsLeft(slot)} times` : 'This is its last bloom'}</PixelText>
                {shielded && (
                  <PixelText size={8} color="#3f7a2e" style={{ textAlign: 'center' }}>Sachet: bug-free for {formatDuration(slot.shieldUntil - now)}</PixelText>
                )}
              </View>
            )}
            {!hasPlant && onPlant && <PixelButton label="Plant a seed" onPress={() => onPlant(slot)} />}
            {canHarvest && <PixelButton label="Pick" onPress={onHarvest} />}
            {canHarvest && others.length > 0 && <PixelButton label={`Pick all ${others.length + 1}`} onPress={() => { others.forEach((q) => dispatch({ type: 'HARVEST_PLANT', slotId: q.slotId })); onHarvest(); }} />}
            {isHang && (
              <View style={styles.height}>
                <Arrow turn="90deg" label="Hang higher" onPress={() => step(-24)} />
                <PixelText size={11}>Height</PixelText>
                <Arrow turn="-90deg" label="Hang lower" onPress={() => step(24)} />
              </View>
            )}
            <PixelButton label="Change pot" tone="wood" onPress={() => onPots(slot)} />
            <PixelButton label={sure ? 'Tap again' : 'Remove'} tone="wood" onPress={() => (hasPlant && !sure ? setSure(true) : onRemove())} />
          </View>
        </PixelPanel>
      </View>
    </TouchableOpacity>
  );
}

function Arrow({ turn, label, onPress }) {
  return (
    <TouchableOpacity activeOpacity={0.7} onPress={onPress} hitSlop={5} accessibilityRole="button" accessibilityLabel={label}>
      <Image source={UI.i_left.src} style={{ width: 38, height: 38, transform: [{ rotate: turn }] }} resizeMode="contain" />
    </TouchableOpacity>
  );
}

const styles = StyleSheet.create({
  overlay: { ...StyleSheet.absoluteFillObject, zIndex: 200 },
  popup: { position: 'absolute' },
  height: { flexDirection: 'row', alignItems: 'center', justifyContent: 'space-between', paddingHorizontal: 6 },
  info: { alignItems: 'center', gap: 5, paddingBottom: 2 },
});
