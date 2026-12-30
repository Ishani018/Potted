import React, { useState } from 'react';
import { Text, Image, TextInput, StyleSheet, Platform } from 'react-native';
import { View, TouchableOpacity } from './Frame';
import PaintedButton from './PaintedButton';
import { useGame } from '../context/GameContext';
import { useLayout } from '../context/LayoutContext';
import { PETCARD_GRASS, PERK_ICONS, SET_UI, UI_IMAGES } from '../engine/assets';
import { PETS, ROOM_NAMES, CUSTOMERS, formatDuration } from '../constants/gameData';
import Portrait from './Portrait';
import PetSprite from './PetSprite';
import { PIXEL_FONT } from './Pixel';
import { useBack } from '../engine/back';
import { adventureLeftMs } from '../engine/adventures';

// the card's lettering: the same soft serif as the other painted pop-ups
const HEAD = Platform.select({ web: 'PottedSerif', default: 'PottedSerif' });
const pixelText = (size, color) => ({
  fontFamily: HEAD, fontSize: Math.round(size * 1.45), color: color ?? '#fbf3da',
  ...(color ? {} : { textShadowColor: 'rgba(40,24,6,0.8)', textShadowOffset: { width: 0, height: 1 }, textShadowRadius: 2 }),
});

// Pet card — the painted "Pixel-Art Pet Adoption Frame" (pet_frame.png, 599×656)
// with live content laid over its painted slots: banner (title), big window (pet,
// perk, room picker), name plate, coin box (price / refund) and green button.
// The window text/buttons were wiped from the art so all text is live.
const REFUND_FRACTION = 0.5; // coins returned when giving a pet up for adoption
const INK = '#5a3410', SOFT = '#8a5a24', GREEN = '#2f6a22';
const IMG_W = 600, IMG_H = 624;

// slot rectangles as fractions of the image
const F = {
  banner:   { l: 0.193, t: 0.034, w: 0.579, h: 0.077 },
  close:    { l: 0.854, t: 0.036, w: 0.116, h: 0.111 },
  window:   { l: 0.064, t: 0.147, w: 0.852, h: 0.405 },
  perk:     { l: 0.09, t: 0.56, w: 0.77, h: 0.12 },
  plate:    { l: 0.093, t: 0.706, w: 0.764, h: 0.117 },
  coinBox:  { l: 0.0675, t: 0.847, w: 0.326, h: 0.116 },
  button:   { l: 0.418, t: 0.847, w: 0.466, h: 0.116 },
};

// A pet sitting on its grass patch: the patch is wider than the pet, the pet's feet land on it.
function OnGrass({ petKey, w, h, winW }) {
  const gw = Math.min(winW * 0.8, w * 1.75), gh = gw * (146 / 620);
  return (
    <View style={{ width: gw, height: h + gh * 0.35, alignItems: 'center', justifyContent: 'flex-end' }}>
      <Image source={PETCARD_GRASS} style={{ position: 'absolute', bottom: 0, width: gw, height: gh }} resizeMode="stretch" />
      <View style={{ width: w, height: h, marginBottom: gh * 0.30 }}><PetSprite petKey={petKey} w={w} h={h} /></View>
    </View>
  );
}

export function AdoptModal({ petKey, onClose, finder }) {
  useBack(true, onClose);
  const { state, dispatch } = useGame();
  const { height: frameH, width: frameW } = useLayout();
  const pet = PETS[petKey];
  const owned = (state.player.ownedPets ?? []).includes(petKey);
  const placedRoom = state.player.petPlacements?.[petKey] ?? null;   // 'all' | room number (older saves) | null
  const savedName = state.player.petNames?.[petKey];
  const canAfford = state.player.coins >= pet.price;
  const refund = Math.floor(pet.price * REFUND_FRACTION);
  const isPair = petKey === 'ebonyandivory';

  const [sure, setSure] = useState(false);   // rehoming needs a second tap
  const trip = state.player.adventures?.[petKey];
  const away = trip ? adventureLeftMs(state.player, petKey, Date.now()) : 0;
  const [step, setStep] = useState(null); // null | 'greet' | 'rename'
  const [name, setName] = useState(savedName ?? pet.name);

  const handleAdopt = () => {
    dispatch({ type: 'BUY_PET', petKey, price: pet.price });
    setName(pet.name);
    setStep('greet'); setFresh(true);
  };
  const [fresh, setFresh] = useState(false);          // just adopted: once they have a name, off they go home
  const done = (as) => { if (!fresh) { setStep(null); return; } dispatch({ type: 'PET_HOME', petKey, name: as }); onClose(); };
  const saveName = () => { dispatch({ type: 'NAME_PET', petKey, name }); done(name.trim() || pet.name); };
  const handlePlace = (room) => dispatch({ type: 'PLACE_PET', petKey, room });
  const handleGiveUp = () => { dispatch({ type: 'GIVE_UP_PET', petKey, refund }); onClose(); };

  const greeting = step === 'greet' && owned;
  const renaming = step === 'rename' && owned;
  const manage = owned && !greeting && !renaming;
  const showCoin = !greeting && !renaming;           // coin art only on price/refund views

  const W = Math.max(320, (frameW || 854) * 0.6);
  const picW = 140;
  const bannerText = greeting ? 'Welcome home!' : renaming ? 'Pick a new name' : owned ? 'Your pet' : 'Meet your new friend';
  const display = savedName ?? pet.name;
  const fav = (state.player.favourites ?? []).includes('pet:' + petKey);

  // bottom row actions
  let left = null, right = null;
  if (greeting) {
    left = { label: 'Keep name', onPress: () => done(pet.name) };
    right = { label: 'Rename', onPress: () => { setName(pet.name); setStep('rename'); } };
  } else if (renaming) {
    left = { label: 'Cancel', onPress: () => setStep(fresh ? 'greet' : null) };
    right = { label: 'Save', onPress: saveName };
  } else if (owned) {
    left = { label: sure ? `Sure? +${refund} coins` : 'Find a new home', onPress: () => (sure ? handleGiveUp() : setSure(true)) };
    right = { label: 'Rename', onPress: () => { setName(savedName ?? pet.name); setStep('rename'); } };
  } else {
    right = { label: canAfford ? (isPair ? 'Adopt the pair' : 'Adopt') : `Need ${pet.price - state.player.coins} more`, onPress: canAfford ? handleAdopt : undefined, disabled: !canAfford };
  }

  const Btn = ({ b }) => <PaintedButton tone={b === right ? 'green' : 'cream'} label={b.label} disabled={!b.onPress} onPress={b.onPress} h={42} fontSize={13} style={{ width: Math.min(170, W * 0.36) }} />;

  return (
    <TouchableOpacity style={s.overlay} activeOpacity={1} onPress={onClose}>
      <TouchableOpacity activeOpacity={1} onPress={() => {}} style={[s.panel, { width: W }]}>
        <View style={s.topRight}>
          <TouchableOpacity onPress={() => dispatch({ type: 'TOGGLE_FAV', id: 'pet:' + petKey })} activeOpacity={0.8}>
            <Image source={(fav ? SET_UI.heart : SET_UI.heartOff).src} style={{ width: 34, height: 30 }} resizeMode="contain" />
          </TouchableOpacity>
          <TouchableOpacity onPress={onClose} activeOpacity={0.8}>
            <Image source={SET_UI.close.src} style={{ width: 32, height: 31 }} resizeMode="contain" />
          </TouchableOpacity>
        </View>

        <View style={{ flexDirection: 'row', gap: 14, alignItems: 'center' }}>
          <View style={[s.picFrame, { width: 140, height: 130 }]}>
            {renaming || greeting
              ? <PetSprite petKey={petKey} w={110} h={110} />
              : <OnGrass petKey={petKey} winW={picW} w={84} h={88} />}
          </View>
          <View style={{ flex: 1 }}>
            <Text numberOfLines={1} style={s.petName}>{display}</Text>
            {renaming ? (
              <View>
              <TextInput value={name} onChangeText={(t) => setName(t.slice(0, 12))} maxLength={12} autoFocus selectTextOnFocus placeholder={pet.name}
                placeholderTextColor="#b8793a" onSubmitEditing={saveName} style={s.input} />
              <Text style={[s.body, { marginTop: 4 }]}>{`${name.length} of 12 letters`}</Text>
              </View>
            ) : greeting ? (
              <Text style={s.body}>You adopted {pet.name}! They already have a name, but you can give them a new one if you like.</Text>
            ) : (
              <>
                {!owned ? <View style={s.priceRow}>
                  <Image source={UI_IMAGES.goldcoins} style={{ width: 26, height: 26 }} resizeMode="contain" />
                  <Text style={s.price}>{pet.price}</Text>
                </View> : null}
                {pet.effect ? <Text style={s.body}>{pet.effect.desc}</Text> : null}
                <View style={s.detailRow}><Text style={s.detailKey}>Breed</Text><Text style={s.detailVal}>{pet.breed}</Text></View>
                {pet.effect ? <View style={s.detailRow}><Text style={s.detailKey}>Perk</Text><Text style={s.detailVal}>{pet.effect.title}</Text></View> : null}
                {finder && CUSTOMERS[finder] ? <View style={s.detailRow}><Text style={s.detailKey}>Found by</Text><Text style={s.detailVal}>{CUSTOMERS[finder].name}</Text></View> : null}
                {manage ? (
                  <View style={{ flexDirection: 'row', gap: 8, marginTop: 6 }}>
                    {[[null, 'Home'], ['all', 'Gardens']].map(([val, label]) => {
                      const on = (placedRoom === 'all' || (typeof placedRoom === 'number')) ? val === 'all' : val === null;
                      return (
                        <TouchableOpacity key={label} activeOpacity={0.85} onPress={() => handlePlace(val)} style={[s.choice, on && s.choiceOn]}>
                          <Text style={{ fontFamily: HEAD, fontSize: 13, color: on ? '#fff3d0' : INK }}>{label}</Text>
                        </TouchableOpacity>
                      );
                    })}
                  </View>
                ) : null}
              </>
            )}
          </View>
        </View>

        <View style={s.footRow}>
          {left ? <Btn b={left} /> : null}
          <Btn b={right} green />
        </View>
      </TouchableOpacity>
    </TouchableOpacity>
  );
}

const s = StyleSheet.create({
  overlay: { ...StyleSheet.absoluteFillObject, backgroundColor: 'rgba(20,12,0,0.55)', alignItems: 'center', justifyContent: 'center', zIndex: 200 },
  panel: { backgroundColor: '#f3e0b6', borderWidth: 4, borderColor: '#8a5a2a', borderRadius: 18, padding: 12, gap: 10 },
  headRow: { flexDirection: 'row', alignItems: 'center', justifyContent: 'space-between' },
  title: { fontFamily: HEAD, fontSize: 20.5, color: '#4a2a10', flex: 1 },
  topRight: { position: 'absolute', right: 12, top: 10, zIndex: 5, flexDirection: 'row', alignItems: 'center', gap: 10 },
  tag: { fontFamily: 'Nunito', fontSize: 11, color: '#fff3d0', backgroundColor: '#8a5a2a', borderRadius: 8, paddingHorizontal: 8, paddingVertical: 1, overflow: 'hidden' },
  detailRow: { flexDirection: 'row', justifyContent: 'space-between', borderTopWidth: 1, borderTopColor: '#e2d2b4', paddingVertical: 2 },
  detailKey: { fontFamily: 'Nunito', fontSize: 12, color: '#7a5030' },
  detailVal: { fontFamily: HEAD, fontSize: 13, color: '#4a2a10' },
  picFrame: { borderRadius: 14, backgroundColor: '#efe2ca', borderWidth: 2, borderColor: '#cbb08a', alignItems: 'center', justifyContent: 'center', overflow: 'hidden' },
  petName: { fontFamily: HEAD, fontSize: 20.5, color: '#4a2a10' },
  breed: { fontFamily: 'Nunito', fontSize: 12, color: '#7a5030' },
  body: { fontFamily: 'Nunito', fontSize: 13, color: '#6a4524', marginBottom: 4 },
  perkRow: { flexDirection: 'row', alignItems: 'center', gap: 8, marginTop: 2 },
  perkTitle: { fontFamily: HEAD, fontSize: 14, color: GREEN },
  perkDesc: { fontFamily: 'Nunito', fontSize: 11, color: '#6a4524' },
  priceRow: { flexDirection: 'row', alignItems: 'center', gap: 6, marginBottom: 4 },
  price: { fontFamily: HEAD, fontSize: 22, color: '#4a2a10' },
  footRow: { flexDirection: 'row', justifyContent: 'flex-end', gap: 10 },
  choice: { borderRadius: 10, borderWidth: 2, borderColor: '#cbb08a', backgroundColor: '#ecd9a6', paddingHorizontal: 12, paddingVertical: 5 },
  choiceOn: { borderColor: '#2f5a22', backgroundColor: '#4f8a3a' },
  input: { fontFamily: HEAD, fontSize: 17, color: INK, backgroundColor: '#fff6df', borderWidth: 2, borderColor: '#cbb08a', borderRadius: 10, paddingVertical: 8, paddingHorizontal: 10, outlineStyle: 'none' },
});
