import React from 'react';
import { Image, StyleSheet, View } from 'react-native';

import { useGame } from '../context/GameContext';
import { UI_IMAGES } from '../engine/assets';
import { PixelText, COLORS } from './Pixel';

export default function CoinHUD({ beside }) {      // beside: the corner already has a button, so sit next to it
  const { state } = useGame();
  return (
    <View style={[styles.container, beside && { left: 62, top: 17 }]}>
      <Image source={UI_IMAGES.goldcoins} style={styles.icon} resizeMode="contain" />
      <PixelText size={11}>{state.player.coins}</PixelText>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    position: 'absolute', top: 12, left: 14, flexDirection: 'row', alignItems: 'center', gap: 6, zIndex: 20,
    backgroundColor: '#fff1d6', borderWidth: 1.5, borderBottomWidth: 3, borderColor: '#4a2a18', borderRadius: 99,
    paddingLeft: 6, paddingRight: 13, paddingVertical: 3,
  },
  icon: { width: 22, height: 22 },
});
