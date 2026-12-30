import React, { useRef, useState } from 'react';
import { Animated, StyleSheet } from 'react-native';
import { useGame } from '../context/GameContext';
import { formatDuration } from '../constants/gameData';
import { USE } from '../engine/house';
import { SFX } from '../engine/assets';
import { playSfx, setMusicOn, getAudioPrefs } from '../engine/audio';
import { isNewDay } from '../engine/clock';
import { isMuddy } from '../engine/care';
import { PricesSheet, BakeSheet, CupboardSheet } from './HomeSheets';

// What furniture does when you tap it: lamps, naps, the radio, the bath, the clock, baking... The same in every home.
// light: called for a lamp. pet: called when a pet is picked from the cupboard. Returns [use(type), what to draw on top of the screen].
export default function useThings({ navigation, showToast, light, pet }) {
  const { state, dispatch } = useGame(), p = state.player;
  const night = useRef(new Animated.Value(0)).current, [sheet, setSheet] = useState(null);
  const nap = () => {
    if (!isNewDay(p.napDay, Date.now())) { showToast('Not sleepy: One nap a day is plenty'); return; }
    Animated.sequence([Animated.timing(night, { toValue: 1, duration: 700, useNativeDriver: true }), Animated.delay(500), Animated.timing(night, { toValue: 0, duration: 900, useNativeDriver: true })]).start();
    setTimeout(() => dispatch({ type: 'NAP', now: Date.now() }), 800);
  };
  const use = (type, it) => {
    const what = USE[type]; if (!what) return;
    playSfx(what === 'wash' ? SFX.water : SFX.tap, 0.7);
    if (what === 'light') light(it);
    else if (what === 'nap') nap();
    else if (what === 'journal') navigation.navigate('FlowerBook');
    else if (what === 'radio') { const on = !getAudioPrefs().musicOn; setMusicOn(on); showToast(on ? 'Radio on: A little music for the room' : 'Radio off: Peace and quiet'); }
    else if (what === 'wash') {
      const muddy = (p.ownedPets ?? []).filter((k) => isMuddy(p, k)).length;
      if (!muddy) showToast('Bath time: Muddy pets can be washed here once a day'); else if (!isNewDay(p.washDay, Date.now())) showToast('Still drying: One bath a day. Wipes and shampoo work any time'); else dispatch({ type: 'BATH_PETS', now: Date.now() });
    } else if (what === 'clock') {
      const next = Object.values(state.slots).filter((s) => s.flowerKey && s.lastWatered && s.cooldown).map((s) => s.lastWatered + s.cooldown - Date.now()).filter((ms) => ms > 0).sort((a, b) => a - b)[0], d = new Date();
      showToast(`${d.getHours() % 12 || 12} o’clock${d.getMinutes() ? ` and ${d.getMinutes()} minutes` : ''}: ${next ? `The next plant is thirsty in ${formatDuration(next)}` : 'Nothing is growing right now'}`, 3600);
    } else setSheet(what);
  };
  const close = () => setSheet(null);
  return [use, (
    <React.Fragment key="things">
      {sheet === 'prices' && <PricesSheet onClose={close} />}
      {sheet === 'bake' && <BakeSheet onClose={close} />}
      {sheet === 'cupboard' && <CupboardSheet onClose={close} onPet={(k) => { close(); pet(k); }} />}
      <Animated.View pointerEvents="none" style={[StyleSheet.absoluteFill, { backgroundColor: '#1a1026', opacity: night, zIndex: 400 }]} />
    </React.Fragment>
  )];
}
