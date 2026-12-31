import React, { useState, useEffect, useRef } from 'react';
import { View, Image, Pressable, Animated, Easing, StyleSheet, Platform } from 'react-native';
import { MAIN_BG, SFX } from '../engine/assets';
import { UI } from '../engine/ui';
import PaintedButton from '../components/PaintedButton';
import AboutCard from '../components/AboutCard';
import { playSfx, ensureMusic, setMusicOn, getAudioPrefs, subscribeAudio, loadAudioPrefs } from '../engine/audio';

// Painted at 1672 px across; everything on it is placed in those pixels so it stays put on the street.
const BG_W = 1670, BG_H = 941;
const BG_BLUR = Platform.select({ web: 1.5, ios: 5, default: 3 });

// The lamps in the picture: their light breathes a little. [x, y, how far it reaches]
const LAMPS = [[315, 315, 92], [1215, 368, 54], [1394, 340, 62], [1637, 312, 74]];

function LampGlow({ x, y, r, delay }) {
  const v = useRef(new Animated.Value(0)).current;
  useEffect(() => {
    const ease = Easing.inOut(Easing.sin);
    const a = Animated.loop(Animated.sequence([
      Animated.timing(v, { toValue: 1, duration: 1500 + delay, easing: ease, useNativeDriver: true }),
      Animated.timing(v, { toValue: 0, duration: 1900 + delay, easing: ease, useNativeDriver: true }),
    ]));
    a.start();
    return () => a.stop();
  }, []);
  return (
    <Animated.View pointerEvents="none" style={{ position: 'absolute', left: x - r, top: y - r, width: 2 * r, height: 2 * r, opacity: v }}>
      {[1, 0.78, 0.58, 0.4, 0.24].map((q) => <View key={q} style={{ position: 'absolute', left: r * (1 - q), top: r * (1 - q), width: 2 * r * q, height: 2 * r * q, borderRadius: r * q, backgroundColor: 'rgba(255,205,110,0.05)' }} />)}
    </Animated.View>
  );
}

function IconBtn({ icon, onPress, label }) {
  return (
    <Pressable accessibilityLabel={label} onPress={onPress} hitSlop={6} style={({ pressed }) => ({ width: 54, height: 54, transform: [{ scale: pressed ? 0.93 : 1 }] })}>
      <Image source={UI[icon].src} style={{ width: 54, height: 54 }} resizeMode="contain" />
    </Pressable>
  );
}

export default function MainScreen({ navigation }) {
  const [box, setBox] = useState({ w: 0, h: 0 });
  const [audio, setAudio] = useState(getAudioPrefs());
  const [about, setAbout] = useState(false);
  useEffect(() => subscribeAudio(setAudio), []);
  // Load the saved volume, then try to start the music (browsers wait for the first tap).
  useEffect(() => { loadAudioPrefs().then(ensureMusic); }, []);

  // The logo drops in, settles, then keeps swaying a touch. The Play button gives a small hop now and then.
  const drop = useRef(new Animated.Value(0)).current;
  const sway = useRef(new Animated.Value(0)).current;
  const hop = useRef(new Animated.Value(0)).current;
  useEffect(() => {
    Animated.spring(drop, { toValue: 1, friction: 5, tension: 34, useNativeDriver: true }).start();
    const ease = Easing.inOut(Easing.sin);
    const a = Animated.loop(Animated.sequence([
      Animated.timing(sway, { toValue: 1, duration: 2100, easing: ease, useNativeDriver: true }),
      Animated.timing(sway, { toValue: -1, duration: 2100, easing: ease, useNativeDriver: true }),
    ]));
    const b = Animated.loop(Animated.sequence([
      Animated.delay(2600),
      Animated.timing(hop, { toValue: 1, duration: 170, easing: Easing.out(Easing.quad), useNativeDriver: true }),
      Animated.timing(hop, { toValue: 0, duration: 420, easing: Easing.bounce, useNativeDriver: true }),
    ]));
    a.start(); b.start();
    return () => { a.stop(); b.stop(); };
  }, []);

  const handlePlay = async () => {
    playSfx(SFX.tap, 0.8);
    await ensureMusic();
    navigation.replace('Loading');
  };

  // the street picture covers the screen; k = screen units per picture pixel
  const k = Math.max(box.w / BG_W, box.h / BG_H), left = (box.w - BG_W * k) / 2, top = (box.h - BG_H * k) / 2;
  const signW = 600 * k, signH = signW * UI.logo.h / UI.logo.w;
  const playH = 118 * k, playW = playH * 2.75;

  return (
    <View style={styles.root} onLayout={(e) => setBox({ w: e.nativeEvent.layout.width, h: e.nativeEvent.layout.height })}>
      <Image source={MAIN_BG} style={styles.bg} resizeMode="cover" blurRadius={BG_BLUR} />
      {box.w > 0 && (
        <>
          <View pointerEvents="box-none" style={{ position: 'absolute', left, top, width: BG_W * k, height: BG_H * k }}>
            {LAMPS.map(([x, y, r], i) => <LampGlow key={i} x={x * k} y={y * k} r={r * k} delay={i * 170} />)}
          </View>
          <Animated.View pointerEvents="none" style={{ position: 'absolute', left: (box.w - signW) / 2, top: Math.max(6, top + 40 * k), width: signW, height: signH,
            transform: [
              { translateY: drop.interpolate({ inputRange: [0, 1], outputRange: [-signH * 1.1, 0] }) },
              { translateY: -signH / 2 }, { rotate: sway.interpolate({ inputRange: [-1, 1], outputRange: ['-0.7deg', '0.7deg'] }) }, { translateY: signH / 2 },
            ] }}>
            <Image source={UI.logo.src} style={{ width: signW, height: signH }} resizeMode="contain" />
          </Animated.View>

          <Animated.View style={{ position: 'absolute', left: (box.w - playW) / 2, top: Math.min(top + 740 * k, box.h - playH - 16), transform: [{ translateY: hop.interpolate({ inputRange: [0, 1], outputRange: [0, -7] }) }] }}>
            <PaintedButton label="Play" tone="green" h={playH} fontSize={62 * k} onPress={handlePlay} style={{ width: playW }} />
          </Animated.View>
        </>
      )}

      <View style={[styles.corner, { left: 14 }]}><IconBtn icon="i_gear" label="Settings" onPress={() => { playSfx(SFX.tap, 0.8); navigation.navigate('Settings'); }} /></View>
      <View style={[styles.corner, { right: 14 }]}>
        <IconBtn icon="i_info" label="How to play" onPress={() => { playSfx(SFX.tap, 0.8); setAbout(true); }} />
        <IconBtn icon={audio.musicOn ? 'i_sound_round' : 'i_mute_round'} label="Music" onPress={() => setMusicOn(!audio.musicOn)} />
      </View>

      {about && <AboutCard onClose={() => setAbout(false)} />}
    </View>
  );
}

const styles = StyleSheet.create({
  root: { flex: 1, backgroundColor: '#24140b', overflow: 'hidden' },
  bg: { position: 'absolute', top: 0, left: 0, right: 0, bottom: 0, width: '100%', height: '100%', transform: [{ scale: 1.02 }] },
  corner: { position: 'absolute', top: 14, flexDirection: 'row', gap: 8, zIndex: 10 },
});
