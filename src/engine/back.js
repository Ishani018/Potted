import { useContext, useEffect, useRef } from 'react';
import { BackHandler, Platform } from 'react-native';
import { NavigationContext } from '@react-navigation/native';

// The phone's back button closes what is open on top (a card, the bag, a menu) before it leaves the screen.
// On a computer the Esc key does the same.
const open = [];
function closeTop() {
  for (let i = open.length - 1; i >= 0; i--) {
    if (!open[i].current.here()) continue;      // belongs to a screen underneath
    open[i].current.close();
    return true;
  }
  return false;
}
if (Platform.OS === 'web' && typeof window !== 'undefined' && window.addEventListener) {
  window.addEventListener('keydown', (e) => { if (e.key === 'Escape' && closeTop()) e.preventDefault(); });
}

export function useBack(isOpen, close) {
  const nav = useContext(NavigationContext);
  const ref = useRef({});
  ref.current = { close, here: () => !nav || nav.isFocused() };
  useEffect(() => {
    if (!isOpen) return undefined;
    open.push(ref);
    const sub = Platform.OS === 'web' ? null : BackHandler.addEventListener('hardwareBackPress', closeTop);
    return () => { const i = open.indexOf(ref); if (i >= 0) open.splice(i, 1); if (sub) sub.remove(); };
  }, [isOpen]);
}
