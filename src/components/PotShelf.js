import React, { useEffect, useRef } from 'react';
import { Animated, Image, ScrollView, Text, TouchableOpacity, View } from 'react-native';
import { useNavigation } from '@react-navigation/native';
import { useLayout } from '../context/LayoutContext';
import { useGame } from '../context/GameContext';
import { HPOT_META, HPOT_ORDER, PPOT_META, PPOT_IDS, SFX } from '../engine/assets';
import { playSfx } from '../engine/audio';
import { UI } from '../engine/ui';
import PaintedButton, { HEAD_FONT } from './PaintedButton';
import { useBack } from '../engine/back';

// The pots you own, standing in one row along the bottom of the room. Tap one and the plant above changes into it at once,
// so you choose by looking at the real thing. Without a slot it picks the pot that the next new pot will be.
export const POT_SHELF_H = 96;
const CELL = 66;

function Pot({ pic, on, onPress, hanging }) {
  const hop = useRef(new Animated.Value(0)).current;
  useEffect(() => {
    if (on) Animated.sequence([
      Animated.timing(hop, { toValue: 1, duration: 120, useNativeDriver: true }),
      Animated.spring(hop, { toValue: 0, friction: 4, tension: 150, useNativeDriver: true }),
    ]).start();
  }, [on]);
  const k = Math.min(50 / pic.w, (hanging ? 74 : 48) / pic.h);
  return (
    <TouchableOpacity activeOpacity={0.8} onPress={onPress} accessibilityRole="button" accessibilityState={{ selected: on }}
      style={{ width: CELL, height: POT_SHELF_H, alignItems: 'center', justifyContent: hanging ? 'center' : 'flex-end', paddingBottom: hanging ? 0 : 20 }}>
      {on && <View style={{ position: 'absolute', width: 58, height: 80, top: 8, borderRadius: 18, backgroundColor: '#f7d59a' }} />}
      <Animated.View style={{ transform: [{ translateY: hop.interpolate({ inputRange: [0, 1], outputRange: [0, -7] }) }] }}>
        <Image source={pic.src} style={{ width: pic.w * k, height: pic.h * k }} resizeMode="contain" />
      </Animated.View>
    </TouchableOpacity>
  );
}

export default function PotShelf({ type, slotId, onClose }) {
  useBack(true, onClose);
  const { width: sw } = useLayout();
  const nav = useNavigation();
  const { state, dispatch } = useGame();
  const { player } = state;
  const hanging = type === 'hanging', slot = slotId ? state.slots[slotId] : null;
  const ids = hanging ? HPOT_ORDER.filter((id) => (player.ownedHPots ?? ['macrame']).includes(id)) : PPOT_IDS.filter((id) => (player.ownedPPots ?? [4]).includes(id));
  const cur = slot?.pot ?? (hanging ? player.hangingPot ?? 'macrame' : player.pottedPot ?? 4);
  const rise = useRef(new Animated.Value(0)).current;
  useEffect(() => { Animated.timing(rise, { toValue: 1, duration: 190, useNativeDriver: true }).start(); }, []);
  const pick = (pot) => {
    playSfx(SFX.pop, 0.9);
    if (slot) dispatch({ type: hanging ? 'SET_SLOT_POT' : 'SET_SLOT_PPOT', slotId, pot });
    else dispatch({ type: hanging ? 'PICK_HPOT' : 'PICK_PPOT', pot });
  };
  const start = Math.max(0, ids.indexOf(cur) * CELL - sw * 0.25);
  return (
    <TouchableOpacity activeOpacity={1} onPress={onClose} accessibilityLabel="Close pots" style={{ position: 'absolute', left: 0, right: 0, top: 0, bottom: 0, zIndex: 200 }}>
      <Animated.View style={{ position: 'absolute', left: 0, right: 0, bottom: 0, transform: [{ translateY: rise.interpolate({ inputRange: [0, 1], outputRange: [POT_SHELF_H + 24, 0] }) }] }}>
        <TouchableOpacity activeOpacity={1} onPress={() => {}} style={{ height: POT_SHELF_H, backgroundColor: '#fff3da', borderTopWidth: 2, borderColor: '#4a2b1a', flexDirection: 'row', alignItems: 'center' }}>
          <Text style={{ fontFamily: HEAD_FONT, fontSize: 17, color: '#4a2a10', width: 96, textAlign: 'center' }}>{slot ? 'Change pot' : 'Next pot'}</Text>
          <ScrollView horizontal showsHorizontalScrollIndicator={false} style={{ flex: 1 }} contentOffset={{ x: start, y: 0 }} contentContainerStyle={{ alignItems: 'center' }}>
            {ids.map((id) => <Pot key={id} hanging={hanging} pic={hanging ? HPOT_META[id] : PPOT_META[id]} on={id === cur} onPress={() => pick(id)} />)}
          </ScrollView>
          <PaintedButton label="Buy more" h={38} style={{ alignSelf: 'center', marginHorizontal: 10 }} onPress={() => { onClose(); nav.navigate('Nursery'); }} />
          <TouchableOpacity onPress={onClose} accessibilityRole="button" accessibilityLabel="Done" hitSlop={6} style={{ marginRight: 14 }}>
            <Image source={UI.i_check.src} style={{ width: 44, height: 45 }} resizeMode="contain" />
          </TouchableOpacity>
        </TouchableOpacity>
      </Animated.View>
    </TouchableOpacity>
  );
}
