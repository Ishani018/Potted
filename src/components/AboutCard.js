import React, { useState } from 'react';
import { Text, ScrollView, StyleSheet } from 'react-native';
import { View, TouchableOpacity } from './Frame';
import { PIXEL_FONT } from './Pixel';
import Paper from './Paper';
import PaintedButton from './PaintedButton';
import { FONT_CREDITS, FONT_LICENCE } from '../engine/fontLicence';
import { useBack } from '../engine/back';

// Behind the "i" on the title: how the game goes, in five lines.
const STEPS = [
  ['Buy', 'Choose seeds and pots at the nursery, then pay at the register.'],
  ['Plant', 'Drag a pot onto a shelf or hook, open your bag and pick a seed.'],
  ['Water', 'Drag the can over a thirsty plant and hold it there. Shoo any bugs first.'],
  ['Sell', 'Harvest full blooms for the market, or tie bouquets for the florist.'],
  ['Settle in', 'Decorate your house, look after pets, and find someone to live in each flat.'],
];
export default function AboutCard({ onClose }) {
  const [size, setSize] = useState({ w: 0, h: 0 });
  const [fonts, setFonts] = useState(false);   // the licence page for the lettering
  useBack(true, () => (fonts ? setFonts(false) : onClose()));
  if (fonts) return (
    <View style={styles.wrap}>
      <View style={styles.card} onLayout={(e) => setSize({ w: e.nativeEvent.layout.width, h: e.nativeEvent.layout.height })}>
        {size.w > 0 && <Paper w={size.w} h={size.h} />}
        <Text style={styles.title}>Font licences</Text>
        <ScrollView style={{ height: 210 }}>
          {[...FONT_CREDITS, ...FONT_LICENCE].map((t, i) => <Text key={i} style={styles.legal}>{t}</Text>)}
        </ScrollView>
        <PaintedButton label="Back" tone="green" h={36} fontSize={16} onPress={() => setFonts(false)} style={{ width: 120, alignSelf: 'center', marginTop: 8 }} />
      </View>
    </View>
  );
  return (
    <TouchableOpacity activeOpacity={1} style={styles.wrap} onPress={onClose}>
      <View style={styles.card} onLayout={(e) => setSize({ w: e.nativeEvent.layout.width, h: e.nativeEvent.layout.height })}>
        {size.w > 0 && <Paper w={size.w} h={size.h} />}
        <Text style={styles.title}>How to play</Text>
        {STEPS.map(([k, t]) => (
          <View key={k} style={styles.row}><Text style={styles.key}>{k}</Text><Text style={styles.txt}>{t}</Text></View>
        ))}
        <Text style={styles.foot}>Plants keep growing while you are away. Your garden is saved on this device only.</Text>
        <PaintedButton label="Got it" tone="green" h={36} fontSize={16} onPress={onClose} style={{ width: 120, alignSelf: 'center', marginTop: 8 }} />
        <TouchableOpacity hitSlop={12} onPress={() => setFonts(true)} style={styles.fonts}><Text style={styles.fontsTxt}>Font licences</Text></TouchableOpacity>
      </View>
    </TouchableOpacity>
  );
}
const styles = StyleSheet.create({
  wrap: { ...StyleSheet.absoluteFillObject, backgroundColor: 'rgba(30,16,6,0.6)', alignItems: 'center', justifyContent: 'center', zIndex: 100 },
  card: { width: 520, maxWidth: '94%', paddingVertical: 20, paddingHorizontal: 32 },
  title: { fontFamily: PIXEL_FONT, fontSize: 22, color: '#4a2a10', textAlign: 'center', marginBottom: 6 },
  row: { flexDirection: 'row', gap: 12, borderTopWidth: 1, borderTopColor: '#e2d2b4', paddingVertical: 6 },
  key: { width: 74, fontFamily: PIXEL_FONT, fontSize: 15.5, color: '#5a7a3a' },
  txt: { flex: 1, fontFamily: 'Nunito', fontSize: 14, color: '#4a2a10' },
  fonts: { position: 'absolute', right: 34, bottom: 28 },
  fontsTxt: { fontFamily: 'Nunito', fontSize: 12, color: '#7a5030', textDecorationLine: 'underline' },
  legal: { fontFamily: 'Nunito', fontSize: 12, lineHeight: 17, color: '#4a2a10', marginBottom: 8 },
  foot: { fontFamily: 'Nunito', fontSize: 12, color: '#7a5030', textAlign: 'center', marginTop: 8 },
});
