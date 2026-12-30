import React, { createContext, useContext, useMemo, useRef, useState } from 'react';
import { Animated, Easing } from 'react-native';
import { stagePan } from '../engine/stage';

// Page-turning for the garden journal. The book is a row of spreads; you turn a page by dragging it, by its
// corner, with the index tabs, or from the contents page. BookFrame draws the turning page.
export const BOOK_PAGES = [
  { key: 'contents', title: 'Contents' },
  { key: 'flowers', title: 'Flowers' },
  { key: 'rare', title: 'Rare Plants' },
  { key: 'bouquets', title: 'Bouquets' },
  { key: 'care', title: 'Care', spread: 0 },
  { key: 'care', title: 'Care', spread: 1 },
  { key: 'care', title: 'Care', spread: 2 },
  { key: 'care', title: 'Care', spread: 3 },
  { key: 'customers', title: 'Customers' },
  { key: 'pets', title: 'Pets' },
  { key: 'paintings', title: 'Paintings' },
];

// The chapters listed on the contents page → the spread each starts on.
export const CHAPTERS = [
  { key: 'flowers', title: 'Flowers' },
  { key: 'rare', title: 'Rare Plants' },
  { key: 'bouquets', title: 'Bouquets' },
  { key: 'care', title: 'Care Guide' },
  { key: 'customers', title: 'Customers' },
  { key: 'pets', title: 'Pets' },
  { key: 'paintings', title: 'Paintings' },
].map((c) => ({ ...c, page: BOOK_PAGES.findIndex((p) => p.key === c.key) }));

export const pageIndexFor = (key) => Math.max(0, BOOK_PAGES.findIndex((p) => p.key === key));

const TURN_MS = 720;
const BookContext = createContext(null);
const SpreadContext = createContext(null);

// Inside a spread, `info` and `role` are that spread's own: while a page turns there are two spreads on screen,
// the one you are leaving ('from') and the one you are going to ('to').
export const useBook = () => {
  const book = useContext(BookContext), spread = useContext(SpreadContext);
  return book && spread ? { ...book, ...spread } : book;
};

// Draws the open spread, and while a page is turning also the next one. children(info) → the spread's contents.
export function BookSpreads({ children }) {
  const { page, flipping } = useContext(BookContext);
  const list = flipping ? [page, flipping.to] : [page];
  return list.map((i) => (
    <SpreadContext.Provider key={i} value={{ info: BOOK_PAGES[i], role: !flipping ? 'open' : i === page ? 'from' : 'to' }}>
      {children(BOOK_PAGES[i])}
    </SpreadContext.Provider>
  ));
}

export function BookProvider({ startKey = 'flowers', children }) {
  const [page, setPage] = useState(pageIndexFor(startKey));
  const [flipping, setFlipping] = useState(null);     // { to, dir } while a page is in the air
  const turn = useRef(new Animated.Value(0)).current; // 0 = flat on its own side, 1 = lying on the other side
  const now = useRef({ page, flipping: null, held: false });
  now.current.page = page;

  const lift = (to) => {
    const target = Math.max(0, Math.min(BOOK_PAGES.length - 1, to));
    if (now.current.flipping || target === now.current.page) return false;
    turn.setValue(0);
    now.current.flipping = { to: target, dir: target > now.current.page ? 1 : -1 };
    setFlipping(now.current.flipping);
    return true;
  };
  // let the page fall: over to the other side (done) or back to where it was
  const drop = (done, ms) => {
    const f = now.current.flipping;
    if (!f) return;
    Animated.timing(turn, { toValue: done ? 1 : 0, duration: ms, easing: Easing.inOut(Easing.quad), useNativeDriver: false }).start(() => {
      if (done) { now.current.page = f.to; setPage(f.to); }
      now.current.flipping = null;
      setFlipping(null);
    });
  };
  const goTo = (to) => { if (lift(to)) drop(true, TURN_MS); };
  const flip = (d) => goTo(now.current.page + d);

  // drag across the book and the page follows your finger; let go past a quarter (or flick) and it turns
  // (capture, so the pages' scroll views don't swallow it)
  const pan = useMemo(() => {
    const far = (g) => { const f = now.current.flipping; return f ? Math.max(0, Math.min(1, (-f.dir * g.dx) / 420)) : 0; };
    const end = (g) => {
      if (!now.current.held) return;
      now.current.held = false;
      const t = far(g), done = t > 0.25 || (t > 0.05 && Math.abs(g.vx) > 0.35);
      drop(done, 160 + 480 * (done ? 1 - t : t));
    };
    return stagePan({
      onMoveShouldSetPanResponderCapture: (_, g) => !now.current.flipping && Math.abs(g.dx) > 8 && Math.abs(g.dx) > Math.abs(g.dy) * 2,
      onPanResponderTerminationRequest: () => false,
      onPanResponderGrant: () => {},
      onPanResponderMove: (_, g) => {
        if (!now.current.held && Math.abs(g.dx) > 4) now.current.held = lift(now.current.page + (g.dx < 0 ? 1 : -1));
        if (now.current.held) turn.setValue(far(g));
      },
      onPanResponderRelease: (_, g) => end(g),
      onPanResponderTerminate: (_, g) => end(g),
    });
  }, []);

  const value = { page, info: BOOK_PAGES[page], total: BOOK_PAGES.length, flipping, turn, goTo, flip, panHandlers: pan.panHandlers };
  return <BookContext.Provider value={value}>{children}</BookContext.Provider>;
}
