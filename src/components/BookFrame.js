import React from 'react';
import { View, Image, TouchableOpacity, Animated, Platform, StyleSheet } from 'react-native';
import { BOOK_ART } from '../engine/flowers';
import { useLayout } from '../context/LayoutContext';
import { useBook, CHAPTERS } from './BookNav';

// The open journal on the potting bench (drawn by tools/art/book.py at 1376 x 768; it fills the whole stage).
// Everything below is placed in that picture's own coordinates.
const W = 1376, H = 768;
const SPINE = 677, PAGE = { w: 561, y: 34, h: 692 };                      // a page: 561 wide on either side of the spine
const TEXT = { left: { x: 30, y: 40, w: 490, h: 602 }, right: { x: 57, y: 40, w: 478, h: 620 } };   // where the words go, inside a page
const TAB = { x: 1230, y: 62, w: 116, h: 72, pitch: 79 };
const CORNER = 78;
const TILT = 9;                                                            // how far the crease leans in the middle of a turn
const TABS = [{ key: 'contents', title: 'Contents', page: 0 }, ...CHAPTERS];

// A swipe across the page would otherwise start selecting text on web (and cancel the turn).
const NO_SELECT = Platform.OS === 'web' ? { userSelect: 'none' } : null;

// The bench and the book's cover: lies under every spread. Holds the drag that turns pages.
export function BookTable({ children }) {
  const { width: sw, height: sh } = useLayout();
  const book = useBook();
  const kx = sw / W, ky = sh / H;
  const ribbon = book.turn.interpolate({ inputRange: [0, 0.03, 0.97, 1], outputRange: [1, 0, 0, 1] });
  const goingTo = book.flipping ? book.flipping.to : book.page;
  const at = TABS.reduce((n, t, i) => (goingTo >= t.page ? i : n), 0);
  return (
    <View style={[StyleSheet.absoluteFill, NO_SELECT]} {...book.panHandlers}>
      <Image source={BOOK_ART.book} style={{ position: 'absolute', left: 0, top: 0, width: sw, height: sh }} resizeMode="stretch" />
      {/* one index tab per chapter, sticking out of the pages; the open one is pulled further out */}
      {TABS.map((t, i) => (
        <TouchableOpacity key={t.key} accessibilityLabel={t.title} activeOpacity={0.85} onPress={() => book.goTo(t.page)}
          style={{ position: 'absolute', zIndex: 1, left: (TAB.x + (i === at ? 12 : 0)) * kx, top: (TAB.y + i * TAB.pitch) * ky, width: TAB.w * kx, height: TAB.h * ky }}>
          <Image source={BOOK_ART.tabs[i]} style={styles.fill} resizeMode="stretch" />
        </TouchableOpacity>
      ))}
      {children}
      <Animated.View pointerEvents="none" style={{ position: 'absolute', zIndex: 9, left: 637 * kx, top: 0, width: 80 * kx, height: sh, opacity: ribbon }}>
        <Image source={BOOK_ART.ribbon} style={styles.fill} resizeMode="stretch" />
      </Animated.View>
      {!book.flipping && [-1, 1].map((d) => (d < 0 ? book.page > 0 : book.page < book.total - 1) && (
        <TouchableOpacity key={d} accessibilityLabel={d < 0 ? 'Previous page' : 'Next page'} onPress={() => book.flip(d)} activeOpacity={0.8} hitSlop={PULL}
          style={{ position: 'absolute', zIndex: 10, left: (d < 0 ? 114 : 1240 - CORNER) * kx, top: (715 - CORNER) * ky, width: CORNER * kx, height: CORNER * ky }}>
          <Image source={BOOK_ART.corner} style={[styles.fill, d < 0 && { transform: [{ scaleX: -1 }] }]} resizeMode="stretch" />
        </TouchableOpacity>
      ))}
    </View>
  );
}

// One spread. At rest it is just the two pages' contents. While a page turns, the leaf in the air is folded along a
// crease that travels across the page: what is left of the old page stays flat on its own side, and the folded-over
// part shows the leaf's back, which is the first strip of the page you are turning to.
//   going forward:  leaf = old right page (front) + new left page (back);  the new right page lies underneath
//   going back:     the mirror image of that
export default function BookFrame({ left, right }) {
  const { width: sw, height: sh } = useLayout();
  const { role, flipping, turn } = useBook();
  const kx = sw / W, ky = sh / H;
  const pw = PAGE.w * kx, ph = PAGE.h * ky, top = PAGE.y * ky, spine = SPINE * kx;
  const words = (side, content) => {
    const r = TEXT[side];
    return <View style={{ position: 'absolute', left: r.x * kx, top: r.y * ky, width: r.w * kx, height: r.h * ky }}>{content}</View>;
  };
  const sheet = (side, content, paper) => (
    <View style={{ width: pw, height: ph }}>
      {paper && <Image source={side === 'left' ? BOOK_ART.pageL : BOOK_ART.pageR} style={[styles.fill, StyleSheet.absoluteFill]} resizeMode="stretch" />}
      {words(side, content)}
    </View>
  );
  const flat = (side, content, z) => (
    <View key={side} pointerEvents={role === 'open' ? 'box-none' : 'none'} style={{ position: 'absolute', zIndex: z, left: side === 'left' ? spine - pw : spine, top }}>{sheet(side, content, false)}</View>
  );
  if (role === 'open' || !flipping) return <>{flat('left', left, 2)}{flat('right', right, 2)}</>;

  const dir = flipping.dir;                       // 1: the right page turns; -1: the left one
  const turning = dir > 0 ? 'right' : 'left', landing = dir > 0 ? 'left' : 'right';
  const part = { left, right };
  const D = Math.ceil(Math.hypot(pw, ph)) + 40;   // big enough that a tilted clip never shows its far edges
  const cy = ph * 0.62;                           // the crease turns about a point low on the page, as if you held the corner
  const c = turn.interpolate({ inputRange: [0, 1], outputRange: [dir * pw, 0] });             // the crease, measured from the spine
  const minusC = turn.interpolate({ inputRange: [0, 1], outputRange: [-dir * pw, 0] });
  const deg = (k) => turn.interpolate({ inputRange: [0, 0.2, 0.5, 0.8, 1], outputRange: [0, 0.7, 1, 0.6, 0].map((v) => `${v * k * dir * TILT}deg`) });

  // everything on the spine side of the crease; the contents are turned by `spin` about the crease
  const beside = (key, z, spin, children, extra) => (
    <Animated.View key={key} pointerEvents="none" style={{ position: 'absolute', zIndex: z, left: spine - D, top: top + cy - D, width: 2 * D, height: 2 * D, transform: [{ translateX: c }, { rotate: deg(1) }] }}>
      {extra}
      <View style={{ position: 'absolute', top: 0, left: dir > 0 ? 0 : D, width: D, height: 2 * D, overflow: 'hidden' }}>
        <Animated.View style={{ position: 'absolute', top: 0, left: dir > 0 ? 0 : -D, width: 2 * D, height: 2 * D, transform: [{ rotate: deg(spin) }] }}>{children}</Animated.View>
        {key === 'back' && <Image source={BOOK_ART.curl} resizeMode="stretch" style={{ position: 'absolute', top: D - cy, height: ph, width: pw * 0.34, [dir > 0 ? 'right' : 'left']: 0, transform: [{ scaleX: dir }] }} />}
      </View>
    </Animated.View>
  );

  if (role === 'from') {
    return (
      <>
        {flat(landing, part[landing], 2)}
        {beside('front', 4, -1, (
          <Animated.View style={{ position: 'absolute', left: dir > 0 ? D : D - pw, top: D - cy, transform: [{ translateX: minusC }] }}>{sheet(turning, part[turning], true)}</Animated.View>
        ), <Image source={BOOK_ART.cast} resizeMode="stretch" style={{ position: 'absolute', top: D - cy + ph * 0.02, height: ph * 0.96, width: pw * 0.16, left: dir > 0 ? D : D - pw * 0.16, transform: [{ scaleX: dir }] }} />)}
      </>
    );
  }
  // the back of the leaf: its outer edge starts at the crease and runs ahead of it, twice as fast
  const run = turn.interpolate({ inputRange: [0, 1], outputRange: [0, -dir * pw] });
  return (
    <>
      <View key={turning} pointerEvents="none" style={{ position: 'absolute', zIndex: 3, left: dir > 0 ? spine : spine - pw, top }}>{sheet(turning, part[turning], true)}</View>
      {beside('back', 5, 1, (
        <Animated.View style={{ position: 'absolute', left: dir > 0 ? D : D - pw, top: D - cy, transform: [{ translateX: run }] }}>
          <Image source={BOOK_ART.cast} resizeMode="stretch" style={{ position: 'absolute', top: ph * 0.02, height: ph * 0.97, width: pw * 0.07, [dir > 0 ? 'left' : 'right']: -pw * 0.07, transform: [{ scaleX: -dir }] }} />
          {sheet(landing, part[landing], true)}
        </Animated.View>
      ))}
    </>
  );
}

const PULL = { top: 10, bottom: 10, left: 10, right: 10 };
const styles = StyleSheet.create({ fill: { width: '100%', height: '100%' } });
