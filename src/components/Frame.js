import React from 'react';
import { View as RNView, TouchableOpacity as RNTouch, StyleSheet, Animated } from 'react-native';
import Paper from './Paper';

// Drop-in View / TouchableOpacity: any box styled with the game's paper colours and a border gets the
// game's soft paper drawn behind it, so every popup and chip in the game shares one look.
const PAPER = { '#f3e0b6': 1, '#f6e6bd': 1, 'rgba(243,224,182,0.95)': 1 };
const SOFT = { tag: ['#fdf0d6', 0.2], inner: ['#f6e2bd', 0], inner_on: ['#d5e3b4', 0] };

// panel: the scalloped paper sheet. tag / inner / inner_on: soft plain shapes, never a bordered box.
export function FrameArt({ kind = 'panel', w, h, bleed = 0 }) {
  if (kind === 'panel' && h < 84) kind = 'tag';   // a small notice stays plain
  if (kind === 'panel') return <Paper w={w} h={h} bleed={bleed} />;
  const [fill, shade] = SOFT[kind], r = Math.min(h / 2, 14);
  return (
    <RNView pointerEvents="none" style={{ position: 'absolute', left: -bleed, top: -bleed, width: w, height: h }}>
      {shade ? <RNView style={{ position: 'absolute', left: 1, right: 1, top: 3, bottom: -3, borderRadius: r, backgroundColor: `rgba(58,30,12,${shade})` }} /> : null}
      <RNView style={{ flex: 1, borderRadius: r, backgroundColor: fill }} />
    </RNView>
  );
}

function framed(Base) {
  return function Framed({ style, frame, children, onLayout, ...rest }) {
    const [sz, setSz] = React.useState(null);
    const f = StyleSheet.flatten(style) || {};
    const bw = f.borderWidth || 0;
    const kind = frame || (PAPER[f.backgroundColor] && bw ? (bw >= 4 ? 'panel' : 'tag') : null);
    const pop = React.useRef(new Animated.Value(kind === 'panel' ? 0 : 1)).current;
    React.useEffect(() => { if (kind === 'panel') Animated.spring(pop, { toValue: 1, friction: 7, tension: 120, useNativeDriver: true }).start(); }, []);
    if (!kind) return <Base style={style} onLayout={onLayout} {...rest}>{children}</Base>;
    // the frame is thicker than the old border: give the contents a little more room
    const more = kind === 'panel' ? 8 : 0, pad = (a, b) => (f[a] ?? f[b] ?? f.padding ?? 0) + more;
    const room = more ? { paddingTop: pad('paddingTop', 'paddingVertical'), paddingBottom: pad('paddingBottom', 'paddingVertical'), paddingLeft: pad('paddingLeft', 'paddingHorizontal'), paddingRight: pad('paddingRight', 'paddingHorizontal') } : null;
    const Box = kind === 'panel' && Base === RNView ? Animated.View : Base;
    const spring = Box === Animated.View ? { transform: [...(f.transform || []), { scale: pop.interpolate({ inputRange: [0, 1], outputRange: [0.9, 1] }) }] } : null;
    return (
      <Box
        {...rest}
        style={[f, { backgroundColor: 'transparent', borderColor: 'transparent', shadowOpacity: 0, elevation: 0 }, room, spring]}
        onLayout={(e) => { const { width, height } = e.nativeEvent.layout; setSz((p) => (p && p.w === width && p.h === height ? p : { w: width, h: height })); onLayout && onLayout(e); }}
      >
        {sz && <FrameArt kind={kind} w={sz.w} h={sz.h} bleed={bw} />}
        {children}
      </Box>
    );
  };
}
export const View = framed(RNView);
export const TouchableOpacity = framed(RNTouch);

