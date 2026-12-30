import React from 'react';
import { View, Image, ScrollView, Pressable } from 'react-native';
import { useGame } from '../context/GameContext';
import { getDailyTrades, TRADE_FLOWERS } from '../constants/gameData';
import { TRADE_IMAGES, SFX, PET_IMAGES } from '../engine/assets';
import { playSfx } from '../engine/audio';
import { itemOf, WHAT } from '../engine/care';
import { careImage } from './PetCare';
import Sheet, { T, Coins, SOFT } from './Sheet';
import { PETS } from '../constants/gameData';

// What opens when you use the desk, the stove or the pet cupboard at home.
export function PricesSheet({ onClose }) {
  const { state } = useGame(), own = state.player.harvestedFlowers ?? {}, list = getDailyTrades(own, Date.now() + 86400000);
  return (
    <Sheet title="The market tomorrow" width={520} onClose={onClose}>
      <T size={13.5} body color={SOFT}>A note from the flower trader. Worth waiting for a good price?</T>
      <View style={{ flexDirection: 'row', flexWrap: 'wrap', justifyContent: 'center', gap: 14, marginTop: 10 }}>
        {list.map((f) => { const up = f.price > TRADE_FLOWERS[f.key].base * 1.12; return (
          <View key={f.key} style={{ width: 70, alignItems: 'center' }}><Image source={TRADE_IMAGES[f.img]} style={{ width: 48, height: 48 }} resizeMode="contain" /><T size={12} lines={1}>{f.name}</T><Coins n={f.price} size={14} color={up ? '#3f7a2e' : '#8a5a10'} /></View>); })}
      </View>
    </Sheet>
  );
}
export function BakeSheet({ onClose }) {
  const { state, dispatch } = useGame(), own = state.player.harvestedFlowers ?? {}, keys = Object.keys(own).filter((k) => own[k] > 0 && TRADE_FLOWERS[k]);
  return (
    <Sheet title="Bake a pet treat" width={500} onClose={onClose}>
      <T size={13.5} body color={SOFT}>{`One flower makes one treat, and every pet loves them. You have ${state.player.pantry?.homemade ?? 0}.`}</T>
      {keys.length === 0 ? <T size={15} color={SOFT} style={{ textAlign: 'center', padding: 16 }}>No flowers in your bag. Pick some in the gardens first.</T> : (
        <ScrollView horizontal showsHorizontalScrollIndicator={false} contentContainerStyle={{ gap: 12, paddingTop: 10, flexGrow: 1, justifyContent: 'center' }}>
          {keys.map((k) => <Pressable key={k} accessibilityLabel={`Bake with ${TRADE_FLOWERS[k].name}`} onPress={() => { dispatch({ type: 'BAKE', flowerKey: k }); playSfx(SFX.pop, 0.8); }} style={({ pressed }) => ({ width: 66, alignItems: 'center', transform: [{ scale: pressed ? 0.93 : 1 }] })}><Image source={TRADE_IMAGES[TRADE_FLOWERS[k].img]} style={{ width: 48, height: 48 }} resizeMode="contain" /><T size={12} lines={1}>{TRADE_FLOWERS[k].name}</T><T size={11.5} color={SOFT}>{own[k]}</T></Pressable>)}
        </ScrollView>
      )}
    </Sheet>
  );
}
export function CupboardSheet({ onClose, onPet }) {
  const { state } = useGame(), p = state.player, keys = Object.keys(p.pantry ?? {}).filter((k) => p.pantry[k] > 0), pets = (p.ownedPets ?? []).filter((k) => PETS[k]);
  return (
    <Sheet title="Pet cupboard" width={540} onClose={onClose}>
      {keys.length === 0 ? <T size={15} color={SOFT} style={{ textAlign: 'center', padding: 12 }}>Empty. The pet shop has a pantry full of good things.</T> : (
        <ScrollView horizontal showsHorizontalScrollIndicator={false} contentContainerStyle={{ gap: 10, flexGrow: 1, justifyContent: 'center' }}>
          {keys.map((k) => <View key={k} style={{ width: 84, alignItems: 'center' }}><Image source={careImage(k)} style={{ width: 48, height: 52 }} resizeMode="contain" /><T size={12} lines={1}>{itemOf(k).name}</T><T size={11.5} color={SOFT}>{`${p.pantry[k]} left`}</T></View>)}
        </ScrollView>
      )}
      {pets.length > 0 && <T size={14.5} style={{ marginTop: 10, textAlign: 'center' }}>Who is it for?</T>}
      <ScrollView horizontal showsHorizontalScrollIndicator={false} contentContainerStyle={{ gap: 10, flexGrow: 1, justifyContent: 'center' }}>
        {pets.map((k) => <Pressable key={k} accessibilityLabel={PETS[k].name} onPress={() => onPet(k)} style={{ width: 70, alignItems: 'center' }}><Image source={PET_IMAGES[k]} style={{ width: 54, height: 48 }} resizeMode="contain" /><T size={12.5} lines={1}>{p.petNames?.[k] ?? PETS[k].name}</T></Pressable>)}
      </ScrollView>
    </Sheet>
  );
}
export { WHAT };
