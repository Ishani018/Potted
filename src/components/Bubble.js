import React from 'react';
import { View, Text } from 'react-native';
import { HEAD_FONT } from './PaintedButton';

// What somebody says: warm paper with one ink line, just as big as the words need, and a small tail pointing at whoever speaks.
// `width` is the most it may take; it grows upwards from the tail, so the tail always stays by the speaker.
// flip: the tail is on the left instead of the right.
const PAPER = '#fffaf0', INK = '#4a2b1a', LINE = 1.8, TAIL = 13;
export default function Bubble({ width, text, style, flip }) {
  const height = width * 0.414, size = Math.max(12.5, Math.min(19, width * 0.066)), side = flip ? 'left' : 'right';
  return (
    <View pointerEvents="none" style={[{ position: 'absolute', width, height, justifyContent: 'flex-end', alignItems: flip ? 'flex-start' : 'flex-end' }, style]}>
      <View style={{ maxWidth: width, marginBottom: TAIL, backgroundColor: PAPER, borderWidth: LINE, borderColor: INK, borderRadius: 18, paddingHorizontal: 16, paddingTop: 9, paddingBottom: 10, shadowColor: '#3a2012', shadowOpacity: 0.22, shadowRadius: 5, shadowOffset: { width: 0, height: 3 } }}>
        <Text style={{ fontFamily: HEAD_FONT, fontSize: size, lineHeight: size * 1.3, color: '#4a2a10', textAlign: 'center' }}>{text}</Text>
        {/* the tail: a small turned square whose inner half covers the line of the paper */}
        <View style={{ position: 'absolute', bottom: -TAIL * 0.62, [side]: width * 0.17, width: TAIL, height: TAIL, backgroundColor: PAPER, borderRightWidth: LINE, borderBottomWidth: LINE, borderColor: INK, borderBottomRightRadius: 3, transform: [{ rotate: '45deg' }] }} />
      </View>
    </View>
  );
}
