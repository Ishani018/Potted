import React from 'react';
import { View, Image, TouchableOpacity } from 'react-native';
import { isMuddy } from '../engine/care';
import { BOX_IMAGES } from '../engine/assets';
import { useGame } from '../context/GameContext';
import PetSprite from './PetSprite';
import { GARDEN_BASE } from '../engine/gardens';
import { PET_POSITIONS, PET_BASE, PETS, STRAYS } from '../constants/gameData';
import { isOut } from '../engine/adventures';

// Every pet the player has placed in this room, spread over the floor (PET_POSITIONS: where the feet stand, in the 1376x768 picture).
// how tall a pet is when it sits, in the rooms' 768-high picture: big dogs, then cats, then the little ones
const BIG = ['aki', 'storm', 'maple'], SMALL = ['marmalade', 'honey', 'smoky', 'clover', 'mocha'];
const tall = (k) => (BIG.includes(k) ? 150 : SMALL.includes(k) ? 106 : 126);

// onPetPress(petKey) (optional): tapping a pet, e.g. to show what it does.
export default function RoomPets({ room, sw, sh, onPetPress, zOf, perches = [], spots, hide }) {
  const { state } = useGame(), now = Date.now();
  const { ownedPets = [], petPlacements = {} } = state.player;
  const places = spots ? spots.map((q) => [q.x * PET_BASE.w, q.y * PET_BASE.h]) : PET_POSITIONS[GARDEN_BASE[room] ?? room] ?? [];   // spots: open floor, worked out from the furniture
  // pets in this room now (not the ones out exploring), in the order they were adopted: each takes the next free place on the floor
  const here = ownedPets.filter((k) => PETS[k] || STRAYS[k])
    .filter((k) => room === 'home' ? petPlacements[k] == null || petPlacements[k] === 'all' : petPlacements[k] === room || petPlacements[k] === 'all')
        .filter((k) => !isOut(state.player, k))
    .slice(0, places.length);

  return (
    <>
      {here.map((petKey, i) => {
        if (petKey === hide) return null;       // it has come forward to be with you
        const press = (e) => { const t = e?.currentTarget; if (t?.getBoundingClientRect) { const r = t.getBoundingClientRect(); onPetPress(petKey, { x: r.x, y: r.y, w: r.width, h: r.height }); } else if (t?.measureInWindow) t.measureInWindow((x, y, w, h) => onPetPress(petKey, { x, y, w, h })); else onPetPress(petKey, null); };
        // every other pet has found a soft place to curl up
        const bed = i % 2 === 0 && !BIG.includes(petKey) && petKey !== 'ebonyandivory' ? perches[i / 2] : null, muddy = isMuddy(state.player, petKey, now), box2 = state.player.adventures?.[petKey];
        if (bed) {
          const H1 = 0.52 * bed.m * sh, W1 = H1 * 1.5;
          return (
            <TouchableOpacity key={petKey} accessibilityLabel={PETS[petKey]?.name} disabled={!onPetPress} style={{ position: 'absolute', left: bed.x * sw - W1 / 2, top: bed.y * sh - H1, width: W1, height: H1, zIndex: bed.z }} activeOpacity={0.85} onPress={press}>
              <PetSprite petKey={petKey} w={W1} h={H1} size={H1} asleep muddy={muddy} />
              {box2 && <Image source={BOX_IMAGES.iso} resizeMode="contain" style={{ position: 'absolute', right: 0, bottom: 0, width: H1 * 0.4, height: H1 * 0.4 }} />}
            </TouchableOpacity>
          );
        }
        const [x, y] = places[i];
        const size = (tall(petKey) * (room === 'home' ? (y - 300) / 420 : 0.86 + 0.14 * ((y - 650) / 110)) * sh) / PET_BASE.h;   // a touch bigger nearer to us
        const w = size * (petKey === 'ebonyandivory' ? 1.6 : 1), h = size;
        const box = { position: 'absolute', left: (x / PET_BASE.w) * sw - w / 2, top: (y / PET_BASE.h) * sh - h, width: w, height: h, zIndex: zOf ? zOf(y / PET_BASE.h) : 11 + Math.round((y - 600) / 8) };
        const flip = x > PET_BASE.w / 2;   // everyone faces the middle of the room
        if (!onPetPress) {
          return (
            <View key={petKey} pointerEvents="none" style={box}>
              <PetSprite petKey={petKey} w={w} h={h} size={size} flip={flip} shadow roam={size * 0.9} />
            </View>
          );
        }
        return (
          <TouchableOpacity key={petKey} accessibilityLabel={PETS[petKey]?.name} style={box} activeOpacity={0.85} onPress={press}>
            <PetSprite petKey={petKey} w={w} h={h} size={size} flip={flip} shadow roam={size * (spots ? 0.25 : 0.9)} muddy={muddy} />
            {box2 && <Image source={BOX_IMAGES.iso} resizeMode="contain" style={{ position: 'absolute', right: -size * 0.1, bottom: -size * 0.04, width: size * 0.34, height: size * 0.34 }} />}
          </TouchableOpacity>
        );
      })}
    </>
  );
}
