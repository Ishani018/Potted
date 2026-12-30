import React, { useState } from 'react';
import { View, Text, Image, Pressable } from 'react-native';
import { UI } from '../engine/ui';
import PlateImage, { inkFor } from './PlateImage';

export const HEAD_FONT = 'PottedSerif';
const TONE = { btnCream: 'cream', btnRed: 'rose', btnGreen: 'green' };
export const bw = (key, h) => h * 2.6;

// Every labelled button in the game. It presses down a little when touched. icon: a name from engine/ui.
export default function PaintedButton({ label, icon, onPress, disabled, tone = 'btnCream', h = 34, style, fontSize = 14 }) {
  const [w, setW] = useState(0);
  const t = TONE[tone] || tone;
  return (
    <Pressable disabled={disabled} onPress={onPress} onLayout={(e) => setW(e.nativeEvent.layout.width)}
      style={({ pressed }) => [{ height: h, minWidth: h * 2.2, alignSelf: 'flex-start', opacity: disabled ? 0.5 : 1, transform: [{ translateY: pressed ? 2 : 0 }, { scale: pressed ? 0.98 : 1 }] }, style]}>
      {w > 0 && <PlateImage w={w} h={h} tone={t} />}
      <View style={{ flex: 1, flexDirection: 'row', gap: 6, alignItems: 'center', justifyContent: 'center', paddingHorizontal: h * 0.5, paddingBottom: h * 0.09 }}>
        {icon ? <Image source={UI[icon].src} style={{ width: h * 0.56, height: h * 0.56 }} resizeMode="contain" /> : null}
        <Text numberOfLines={1} style={{ fontFamily: HEAD_FONT, fontSize: fontSize * 1.16, color: inkFor(t), textAlign: 'center' }}>{label}</Text>
      </View>
    </Pressable>
  );
}
