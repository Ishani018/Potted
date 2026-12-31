import React, { useState, useEffect, useRef } from 'react';
import { Text, Image, ScrollView, Animated, Easing, StyleSheet, Platform } from 'react-native';
import { View, TouchableOpacity } from './Frame';
import { useLayout } from '../context/LayoutContext';
import { useGame } from '../context/GameContext';
import { SEED_IMAGES, POTTED_PLANT_IMAGES, SET_UI, DAISY_BOX, PPOT_META, HPOT_META, CAN_IMAGES, SFX } from '../engine/assets';
import { seedType, POTTED_FLOWERS, HANGING_PLANTS, PPOT_NAME, HPOT_INFO } from '../constants/gameData';
import { playSfx } from '../engine/audio';
import PaintedButton from './PaintedButton';
import { useBack } from '../engine/back';

const SERIF = Platform.select({ web: 'PottedSerif', default: 'PottedSerif' });
const COLS = 6;
const SLOTS = 30;

function seedImg(flowerKey) { return SEED_IMAGES[flowerKey] ?? POTTED_PLANT_IMAGES._seed; }

function boxContentInfo(boxId) {
  const [kind, key] = String(boxId || '').split(':');
  if (kind === 's') {
    const name = POTTED_FLOWERS[key]?.name ?? HANGING_PLANTS[key]?.name ?? key;
    return { kind, key, name: `${name} Seeds`, sub: 'Ready to plant from your Bag!', src: seedImg(key) };
  }
  if (kind === 'p') {
    const m = PPOT_META[key];
    return { kind, key, name: PPOT_NAME[key] ?? 'Shelf Pot', sub: 'Added to your shelf pots!', src: m?.src };
  }
  if (kind === 'h') {
    const m = HPOT_META[key];
    return { kind, key, name: HPOT_INFO[key]?.name ?? 'Hanging Pot', sub: 'Added to your hanging pots!', src: m?.src };
  }
  return { kind: 'c', key, name: 'Red Watering Can', sub: 'Ready to water in your greenhouse!', src: CAN_IMAGES.red?.up?.src };
}

// Cute unpacking animation when you tap a nursery box in your Bag:
// closed box wiggles -> flaps fold open -> tissue-paper box opens and the item springs up out of the box!
function UnpackStage({ item, onDone }) {
  const info = boxContentInfo(item.boxId);
  const [step, setStep] = useState('closed');
  const shake = useRef(new Animated.Value(0)).current;
  const rise = useRef(new Animated.Value(0)).current;
  const glow = useRef(new Animated.Value(0)).current;

  useEffect(() => {
    playSfx(SFX.tap, 0.8);
    Animated.sequence([
      Animated.timing(shake, { toValue: 1, duration: 70, useNativeDriver: true }),
      Animated.timing(shake, { toValue: -1, duration: 90, useNativeDriver: true }),
      Animated.timing(shake, { toValue: 0.7, duration: 75, useNativeDriver: true }),
      Animated.timing(shake, { toValue: 0, duration: 65, useNativeDriver: true }),
    ]).start();

    const t1 = setTimeout(() => { setStep('closing'); playSfx(SFX.pop, 0.85); }, 300);
    const t2 = setTimeout(() => {
      setStep('open');
      playSfx(SFX.coin, 0.85);
      Animated.parallel([
        Animated.spring(rise, { toValue: 1, friction: 5, tension: 50, useNativeDriver: true }),
        Animated.timing(glow, { toValue: 1, duration: 340, easing: Easing.out(Easing.quad), useNativeDriver: true }),
      ]).start();
    }, 480);
    return () => { clearTimeout(t1); clearTimeout(t2); };
  }, [item.id]);

  const W = 190, art = DAISY_BOX[step], u = W * (DAISY_BOX.closed.front / DAISY_BOX.closed.w) / art.front;
  const boxH = DAISY_BOX.open.h * (W * (DAISY_BOX.closed.front / DAISY_BOX.closed.w) / DAISY_BOX.open.front);

  return (
    <TouchableOpacity activeOpacity={1} onPress={step === 'open' ? onDone : undefined} style={styles.unpackWrap}>
      <View style={styles.unpackCard}>
        <Text style={styles.unpackTitle}>{step === 'open' ? `Unpacked ${info.name}!` : 'Unpacking...'}</Text>

        <View style={{ width: W + 40, height: boxH + 86, alignItems: 'center', justifyContent: 'flex-end' }}>
          {/* Warm glow behind the rising item */}
          <Animated.View pointerEvents="none" style={{
            position: 'absolute', top: 8, width: 132, height: 132, borderRadius: 66,
            backgroundColor: 'rgba(255, 224, 130, 0.45)', opacity: glow,
            transform: [{ scale: glow.interpolate({ inputRange: [0, 1], outputRange: [0.5, 1.15] }) }],
          }} />

          {/* The daisy box (closed -> closing -> open with tissue paper) */}
          <Animated.View style={{
            width: art.w * u, height: art.h * u,
            transform: [{ rotate: shake.interpolate({ inputRange: [-1, 1], outputRange: ['-6deg', '6deg'] }) }],
          }}>
            <Image source={art.src} style={{ width: '100%', height: '100%' }} resizeMode="contain" />
          </Animated.View>

          {/* The item springing up out of the tissue paper */}
          {step === 'open' && info.src && (
            <Animated.View pointerEvents="none" style={{
              position: 'absolute', bottom: boxH * 0.42, width: 112, height: 112, alignItems: 'center', justifyContent: 'center',
              opacity: rise.interpolate({ inputRange: [0, 0.25, 1], outputRange: [0, 1, 1] }),
              transform: [
                { translateY: rise.interpolate({ inputRange: [0, 1], outputRange: [28, -36] }) },
                { scale: rise.interpolate({ inputRange: [0, 1], outputRange: [0.45, 1] }) },
              ],
            }}>
              <Image source={info.src} style={{ width: 104, height: 104 }} resizeMode="contain" />
            </Animated.View>
          )}
        </View>

        {step === 'open' && (
          <>
            <Text style={styles.unpackSub}>{info.sub}</Text>
            <PaintedButton tone="green" label="Nice!" h={38} fontSize={15} onPress={onDone} style={{ width: 126, marginTop: 8 }} />
          </>
        )}
      </View>
    </TouchableOpacity>
  );
}

export default function InventoryOverlay({ onClose, onPick, roomTypes, onBlocked }) {
  const { state, dispatch } = useGame();
  const [unpacking, setUnpacking] = useState(null);
  useBack(true, () => (unpacking ? finishUnpack() : onClose()));
  const inventory = state.inventory ?? [];
  const { width: winW, height: winH } = useLayout();

  const finishUnpack = () => {
    if (!unpacking) return;
    const id = unpacking.id;
    setUnpacking(null);
    dispatch({ type: 'UNPACK_BOX', invItemId: id });
  };

  const panelW = Math.min(winW * 0.78, 480);
  const slot = Math.floor((panelW - 44 - (COLS - 1) * 8) / COLS) - 1;
  const maxH = Math.max(240, winH * 0.9);
  const cells = Array.from({ length: Math.max(SLOTS, Math.ceil(inventory.length / COLS) * COLS) });
  const boxCount = inventory.filter((i) => i.packed).length;
  const seedCount = inventory.length - boxCount;

  return (
    <TouchableOpacity style={styles.overlay} activeOpacity={1} onPress={unpacking ? finishUnpack : onClose}>
      <TouchableOpacity activeOpacity={1} onPress={() => {}} style={[styles.panel, { width: panelW, maxHeight: maxH }]}>
        <View style={styles.titleRow}>
          <Text style={styles.title}>Bag</Text>
          <TouchableOpacity activeOpacity={0.8} onPress={onClose} style={styles.close}>
            <Image source={SET_UI.close.src} resizeMode="contain" style={{ width: 36 * SET_UI.close.w / SET_UI.close.h, height: 36 }} />
          </TouchableOpacity>
        </View>
        <ScrollView showsVerticalScrollIndicator={false} contentContainerStyle={styles.grid}>
          {cells.map((_, i) => {
            const item = inventory[i];
            if (item?.packed) {
              const info = boxContentInfo(item.boxId);
              return (
                <TouchableOpacity
                  key={item.id}
                  activeOpacity={0.75}
                  onPress={() => setUnpacking(item)}
                  style={[styles.slot, styles.packedSlot, { width: slot, height: slot }]}
                >
                  <View style={{ width: slot * 0.84, height: slot * 0.62, alignItems: 'center', justifyContent: 'center' }}>
                    <Image source={DAISY_BOX.closed.src} style={{ width: '100%', height: '100%' }} resizeMode="contain" />
                    {info.src && (
                      <View style={styles.lidSticker}>
                        <Image source={info.src} style={{ width: slot * 0.28, height: slot * 0.24 }} resizeMode="contain" />
                      </View>
                    )}
                  </View>
                  <Text numberOfLines={1} style={{ fontFamily: SERIF, fontSize: Math.max(9.5, slot * 0.17), lineHeight: Math.max(12, slot * 0.23), color: '#7a4418' }}>Unpack</Text>
                </TouchableOpacity>
              );
            }
            const fits = item && (!roomTypes || roomTypes.includes(seedType(item.flowerKey)));
            return (
              <TouchableOpacity
                key={item ? item.id : 'e' + i}
                disabled={!item}
                activeOpacity={0.7}
                onPress={() => (fits ? onPick(item) : onBlocked && onBlocked(item))}
                style={[styles.slot, { width: slot, height: slot }]}
              >
                {item && <Image source={seedImg(item.flowerKey)} style={{ width: slot * 0.7, height: slot * 0.64, opacity: fits ? 1 : 0.35 }} resizeMode="contain" />}
                {item && <Text numberOfLines={1} style={{ fontFamily: SERIF, fontSize: Math.max(9.5, slot * 0.18), lineHeight: Math.max(12, slot * 0.24), color: '#4a2a10' }}>{POTTED_FLOWERS[item.flowerKey]?.name ?? HANGING_PLANTS[item.flowerKey]?.name}</Text>}
              </TouchableOpacity>
            );
          })}
        </ScrollView>
        <Text style={styles.hint}>
          {inventory.length === 0
            ? 'Your bag is empty. Buy boxes at the nursery.'
            : `${seedCount} seed bag${seedCount === 1 ? '' : 's'}${boxCount > 0 ? ` · ${boxCount} box${boxCount === 1 ? '' : 'es'} to unpack!` : ''}`}
        </Text>

        {unpacking && <UnpackStage item={unpacking} onDone={finishUnpack} />}
      </TouchableOpacity>
    </TouchableOpacity>
  );
}

const styles = StyleSheet.create({
  overlay: { ...StyleSheet.absoluteFillObject, backgroundColor: 'rgba(0,0,0,0.7)', alignItems: 'center', justifyContent: 'center', zIndex: 9000 },
  panel: { backgroundColor: '#f3e0b6', borderWidth: 4, borderColor: '#8a5a2a', borderRadius: 18, paddingHorizontal: 18, paddingTop: 10, paddingBottom: 10, overflow: 'hidden' },
  titleRow: { alignItems: 'center', justifyContent: 'center', marginBottom: 8 },
  title: { fontFamily: SERIF, fontSize: 22, color: '#4a2a10' },
  close: { position: 'absolute', right: -6, top: -2 },
  grid: { flexDirection: 'row', flexWrap: 'wrap', gap: 8 },
  slot: { borderRadius: 10, backgroundColor: '#efe2ca', borderWidth: 2, borderColor: '#cbb08a', alignItems: 'center', justifyContent: 'center' },
  packedSlot: { backgroundColor: '#fae8c4', borderColor: '#b57b3c' },
  lidSticker: { position: 'absolute', top: '12%', backgroundColor: '#fff6e2', borderRadius: 4, paddingHorizontal: 2, paddingVertical: 1, borderWidth: 1, borderColor: '#9a6236' },
  hint: { fontFamily: 'Nunito', fontSize: 11, color: '#7a5030', textAlign: 'center', marginTop: 8 },
  unpackWrap: { ...StyleSheet.absoluteFillObject, backgroundColor: 'rgba(36, 20, 10, 0.72)', alignItems: 'center', justifyContent: 'center', zIndex: 50, padding: 14 },
  unpackCard: { backgroundColor: '#fdf0d6', borderWidth: 3.5, borderColor: '#8a5a2a', borderRadius: 18, paddingVertical: 14, paddingHorizontal: 24, alignItems: 'center', minWidth: 260 },
  unpackTitle: { fontFamily: SERIF, fontSize: 19, color: '#4a2a10', textAlign: 'center' },
  unpackSub: { fontFamily: 'Nunito', fontSize: 12.5, color: '#6a4524', textAlign: 'center', marginTop: 4 },
});
