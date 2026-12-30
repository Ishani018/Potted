import { PanResponder, Platform } from 'react-native';

// The whole game is laid out on one "stage": always 420 units tall and between 1.775 and 1.9 times as wide, then scaled to
// fill the device (App.js). So every panel, letter and sprite keeps the same proportions on a small phone and on a tablet.
export const STAGE_H = 420;
const MIN_ASPECT = 1.775, MAX_ASPECT = 1.9;

let scale = 1;
export const stageScale = () => scale;
// where inside a view a touch landed (the web reports it in screen units, the phone in stage units)
export const stageLocal = (v) => (Platform.OS === 'web' ? v / scale : v);

export function fitStage(w, h) {
  const aspect = Math.max(MIN_ASPECT, Math.min(MAX_ASPECT, w / h));
  const width = Math.round(STAGE_H * aspect);
  scale = Math.min(w / width, h / STAGE_H);
  return { width, height: STAGE_H, scale, left: (w - width) / 2, top: (h - STAGE_H) / 2, sideW: Math.max(0, (w - width * scale) / 2), barH: Math.max(0, (h - STAGE_H * scale) / 2) };
}

// Touch distances arrive in device units; the game thinks in stage units. Use this instead of PanResponder.create.
const toStage = (g) => ({ ...g, dx: g.dx / scale, dy: g.dy / scale, vx: g.vx / scale, vy: g.vy / scale });
const KEYS = ['onMoveShouldSetPanResponder', 'onMoveShouldSetPanResponderCapture', 'onStartShouldSetPanResponder', 'onStartShouldSetPanResponderCapture',
  'onPanResponderGrant', 'onPanResponderMove', 'onPanResponderRelease', 'onPanResponderTerminate', 'onPanResponderTerminationRequest', 'onPanResponderReject', 'onPanResponderStart', 'onPanResponderEnd'];
export function stagePan(cfg) {
  const out = { ...cfg };
  KEYS.forEach((k) => { if (cfg[k]) out[k] = (e, g) => cfg[k](e, toStage(g)); });
  return PanResponder.create(out);
}
