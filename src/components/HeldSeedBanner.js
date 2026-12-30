import React from 'react';
import { View, Image, Pressable, StyleSheet } from 'react-native';
import { SEED_IMAGES } from '../engine/assets';
import { UI } from '../engine/ui';
import { T } from './Sheet';

// "You're holding a seed": a small paper note at the top of the garden, clear of every pot. The cross puts the seed back.
export default function HeldSeedBanner({ flowerKey, hint, onCancel, icon }) {
  const text = (hint ?? 'Tap an empty pot to plant').replace(/\s*·\s*tap( here)? to cancel/i, '');
  return (
    <View style={styles.wrap} pointerEvents="box-none">
      <View style={styles.note}>
        {icon ? icon(30) : <Image source={SEED_IMAGES[flowerKey]} style={{ width: 30, height: 32 }} resizeMode="contain" />}
        <T size={15}>{text}</T>
        <Pressable accessibilityLabel="Put it back" hitSlop={12} onPress={onCancel}><Image source={UI.i_close.src} style={{ width: 28, height: 29 }} resizeMode="contain" /></Pressable>
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  wrap: { position: 'absolute', top: 10, left: 0, right: 0, alignItems: 'center', zIndex: 120 },
  note: { flexDirection: 'row', alignItems: 'center', gap: 10, backgroundColor: '#fdf0d6', borderRadius: 20, borderWidth: 2, borderColor: '#5a3418', paddingLeft: 12, paddingRight: 6, paddingVertical: 3 },
});
