import React from 'react';
import PaintedButton from './PaintedButton';
import { Text, Image, StyleSheet, Platform } from 'react-native';
import { View, TouchableOpacity } from './Frame';

// Shared pixel-art look, matching the trading board / map signs:
// Press Start 2P text (white fill, black outline) on warm wood + cream panels.
export const PIXEL_FONT = Platform.select({ web: 'PottedSerif', default: 'PottedSerif' });   // the game's one soft serif (the old pixel font is retired)

export const COLORS = {
  wood: '#a46122',
  woodDark: '#5a3410',
  woodEdge: '#2a1608',
  cream: '#f3cf94',
  creamEdge: '#b8793a',
  green: '#3d7a2a',
  greenEdge: '#1d4a14',
  gold: '#ffd060',
};

export const pixelText = (size = 12, color = '#4a2a10') => ({
  fontFamily: PIXEL_FONT,
  fontSize: Math.round(size * 1.25),
  color,
  fontWeight: 'bold',
});

export function PixelText({ size = 12, color, style, children, ...rest }) {
  return <Text {...rest} style={[pixelText(size, color), style]}>{children}</Text>;
}

// A cream card with one brown border: the same look as the nursery and order cards.
export function PixelPanel({ style, children }) {
  return (
    <View style={[styles.panel, style]}>
      <View style={styles.panelInner}>{children}</View>
    </View>
  );
}

// tone: 'green' (main action) | 'wood' (cream, secondary) | 'red' (careful).
export function PixelButton({ label, onPress, tone = 'green', disabled, style, size = 11, scale = 1 }) {
  return <PaintedButton label={label} onPress={onPress} disabled={disabled} tone={tone === 'red' ? 'rose' : tone === 'wood' ? 'cream' : 'green'}
    h={Math.round(Math.max(36, size * 3.3) * scale)} fontSize={Math.round(Math.max(12, size * 1.25 * Math.max(0.85, scale)))} style={[{ alignSelf: 'auto', flexShrink: 0 }, style]} />;
}

// Bottom-centre toast in the same style.
export function PixelToast({ message }) {
  if (!message) return null;
  return (
    <View style={styles.toast} pointerEvents="none">
      <PixelText size={10}>{message}</PixelText>
    </View>
  );
}

const styles = StyleSheet.create({
  label: { fontFamily: PIXEL_FONT, textAlign: 'center' },
  panel: { backgroundColor: '#f3e0b6', borderWidth: 4, borderColor: '#8a5a2a', borderRadius: 18 },
  panelInner: { padding: 14 },
  toast: {
    position: 'absolute', bottom: 64, alignSelf: 'center', zIndex: 300,
    backgroundColor: '#f3e0b6', borderWidth: 3, borderColor: '#8a5a2a', borderRadius: 14,
    paddingHorizontal: 16, paddingVertical: 8,
  },
});
