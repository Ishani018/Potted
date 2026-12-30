import React, { useState, useEffect, useCallback, useRef } from 'react';
import { View, Image, TouchableOpacity, StyleSheet, Text } from 'react-native';
import { useLayout } from '../context/LayoutContext';
import { GestureHandlerRootView } from 'react-native-gesture-handler';

import { playSfx } from '../engine/audio';
import { SFX } from '../engine/assets';
import { useGame } from '../context/GameContext';
import { ROOM_BGS, UI_IMAGES, POTTED_PLANT_IMAGES, PPOT_META, SEED_IMAGES } from '../engine/assets';
import { getSnapPoints, WATERING_CAN_POSITIONS, POT_SOURCE_POSITIONS, scalePoint } from '../engine/snapPoints';
import { seedType, heldSeedHint, PETS, pestInfo } from '../constants/gameData';
import { useToast } from '../components/Toast';
import { projectSize, projectPoint } from '../engine/project';

import PottedArt, { pottedLayout } from '../components/PottedArt';
import PlantSlot from '../components/PlantSlot';
import Hint from '../components/Hint';
import HeldSeedBanner from '../components/HeldSeedBanner';
import RemedyBar, { useRemedyUse } from '../components/RemedyBar';
import DraggablePot from '../components/DraggablePot';
import CupboardPots from '../components/CupboardPots';
import SupplyTile, { supplySlot } from '../components/SupplyTile';
import RoomPets from '../components/RoomPets';
import PetCare from '../components/PetCare';
import CoinHUD from '../components/CoinHUD';
import GoInside from '../components/GoInside';
import ScreenHud from '../components/ScreenHud';
import WateringCan from '../components/WateringCan';
import PlantPopup from '../components/PlantPopup';
import PotShelf from '../components/PotShelf';
import InventoryOverlay from '../components/InventoryOverlay';

// Pot types in this room (Greenhouse: shelf pots only) — seeds of another type can't be planted here.
const ROOM_TYPES = ['potted'];

export default function Room1Screen({ navigation, room = 1 }) {
  const { width: sw, height: sh } = useLayout();
  const { state, dispatch } = useGame();
  const { player, slots, heldSeed } = state;

  const [popup, setPopup] = useState(null);
  const [pots, setPots] = useState(null);   // the row of pots to choose from: { type, slotId }
  const [invOpen, setInvOpen] = useState(false);
  const canDragging = useRef(false), sow = useRef(null);      // sow = the empty pot you are choosing a seed for
  const [toast, showToast] = useToast();
  const tryRemedy = useRemedyUse(showToast);

  useEffect(() => {
    if (state.initialized) {
      dispatch({ type: 'INIT_SLOTS', screenWidth: sw, screenHeight: sh });
    }
  }, [state.initialized, sw, sh]);

  const bgSource = room > 3 ? ROOM_BGS.flat1 : ROOM_BGS.room1;

  const pottedPoints = getSnapPoints(room, 'potted', sw, sh);
  const allSnapPoints = pottedPoints;

  const plantedSlots = Object.values(slots).filter((s) => s.room === room && s.flowerKey);

  const emptyPotTargets = pottedPoints.filter((pt) => !slots[pt.id]);

  const rawCan = WATERING_CAN_POSITIONS[1];
  const canPos = scalePoint(rawCan.x, rawCan.y, sw, sh);

  const potH = Math.round(projectSize(90, sw, sh) * (344 / 347));
  const plantedPottedPoints = pottedPoints
    .filter((pt) => { const s = slots[pt.id]; return s && s.flowerKey; })
    .map((pt) => ({ ...pt, y: pt.y - potH * 0.5 }));

  const handleSlotPress = useCallback((slot, position) => {
    if (canDragging.current) return;
    if (tryRemedy(slot)) return;   // a remedy is picked up: use it on this plant
    if (slot.flowerKey) setPopup({ slot, position });
  }, [tryRemedy]);

  // Tap an empty pot: if holding a seed, plant it; otherwise open the empty-pot popup.
  const handleEmptyPotPress = useCallback((slotId, slotObj, position) => {
    if (heldSeed) {
      if (seedType(heldSeed.flowerKey) !== slotObj.type) {
        showToast(slotObj.type === 'hanging' ? 'Only hanging plants grow here' : 'Only shelf flowers grow here');
        return;
      }
      dispatch({ type: 'PLANT_HELD', slotId }); playSfx(SFX.pop, 0.9);
    } else {
      setPopup({ slot: slotObj, position });
    }
  }, [heldSeed, dispatch, showToast]);

  const handlePickSeed = useCallback((item) => {
    dispatch({ type: 'HOLD_SEED', invItemId: item.id, flowerKey: item.flowerKey });
    setInvOpen(false);
    // chosen for a pot you had tapped: it goes straight in
    const s = sow.current; sow.current = null;
    if (s && seedType(item.flowerKey) === s.type) { dispatch({ type: 'PLANT_HELD', slotId: s.slotId }); playSfx(SFX.pop, 0.9); }
  }, [dispatch]);

  const handlePlacePot = useCallback((pt, pot) => {
    dispatch({ type: 'PLACE_POT', slotId: pt.id, room, pot });
  }, [dispatch]);
  const handlePickPot = useCallback((pot) => { dispatch({ type: 'PICK_PPOT', pot }); playSfx(SFX.pop, 0.9); }, [dispatch]);

  const handleWater = useCallback((slotId) => {
    if (slots[slotId]?.pest) { showToast(`${pestInfo(slots[slotId].pest).name} on that plant! Clear it first`); return; }
    dispatch({ type: 'WATER_PLANT', slotId });
  }, [dispatch, slots, showToast]);

  const handlePestPress = useCallback((slot) => {
    dispatch({ type: 'REMOVE_PEST', slotId: slot.slotId });
  }, [dispatch, showToast, player]);

  // Tap a pet → what it does for this room.
  const [petOpen, setPetOpen] = useState(null);
  const handlePetPress = useCallback((petKey, at) => setPetOpen({ petKey, at }), []);

  const handleBlockedSeed = useCallback((item) => {
    showToast(seedType(item.flowerKey) === 'hanging'
      ? 'Hanging plant · plant it in a hanging pot'
      : 'Shelf flower · plant it in a shelf pot');
  }, [showToast]);

  const handlePopupHarvest = () => { if (popup) { dispatch({ type: 'HARVEST_PLANT', slotId: popup.slot.slotId }); playSfx(SFX.pop, 0.9); } setPopup(null); };
  const handlePopupRemove = () => { if (popup) dispatch({ type: 'REMOVE_PLANT', slotId: popup.slot.slotId }); setPopup(null); };

  const potW = Math.round(projectSize(90, sw, sh));
  const potHSrc = Math.round(potW * (344 / 347));
  const rawPos1 = POT_SOURCE_POSITIONS[1];
  const potTile = supplySlot(1, sw, sh);
  const onPlantAt = (s) => { const q = allSnapPoints.find((t) => t.id === s.slotId); return q && { x: q.x, y: q.y - 34, r: 44 }; };
  const potSrcPos = { x: potTile.cx, y: potTile.cy + potHSrc / 2 };

  return (
    <GestureHandlerRootView style={styles.root}>
      <View style={styles.root}>
        <Image
          source={bgSource}
          style={{ position: 'absolute', top: 0, left: 0, right: 0, bottom: 0, width: '100%', height: '100%' }}
          resizeMode="cover"
        />

        {/* Placed pets */}
        <RoomPets room={room} sw={sw} sh={sh} onPetPress={handlePetPress} hide={petOpen?.petKey} />

        {/* The pot you can drag out sits in the bottom row, next to the bag */}
        <SupplyTile slot={1} sw={sw} sh={sh} source={PPOT_META[player.pottedPot || 4].src} aspect={344 / 347} />
        <DraggablePot
          startX={potSrcPos.x}
          startY={potSrcPos.y}
          potW={potW}
          potH={potHSrc}
          targets={emptyPotTargets}
          onPlace={handlePlacePot}
          onTap={() => setPots({ type: 'potted' })}
          source={PPOT_META[player.pottedPot || 4].src}
          dragSource={PPOT_META[player.pottedPot || 4].src}
          ghostSource={PPOT_META[player.pottedPot || 4].src}
        />

        {/* The pots you own stand in the open cupboard */}
        <CupboardPots sw={sw} sh={sh} owned={player.ownedPPots ?? [4]} selected={player.pottedPot || 4} potW={potW} targets={emptyPotTargets} onPick={handlePickPot} onPlace={handlePlacePot} />

        {/* Empty placed pots */}
        {pottedPoints.filter((pt) => {
          const s = slots[pt.id];
          return s && s.hasPot === true && !s.flowerKey;
        }).map((pt) => {
          const s = slots[pt.id];
          const pw = Math.round(projectSize(90, sw, sh));
          const ph = pottedLayout(s.pot ?? player.pottedPot ?? 4, null, 0, pw).potH;
          return (
            <TouchableOpacity
              key={`emptypot_${pt.id}`}
              style={{ position: 'absolute', left: pt.x - pw / 2, top: pt.y - ph, width: pw, height: ph, zIndex: 5 }}
              activeOpacity={0.85}
              onPress={() => handleEmptyPotPress(pt.id, s, pt)}
            >
              <PottedArt pot={s.pot ?? player.pottedPot ?? 4} potW={pw} />
            </TouchableOpacity>
          );
        })}

        {/* Planted slots */}
        {plantedSlots.map((slot) => {
          const pt = allSnapPoints.find((p) => p.id === slot.slotId);
          if (!pt) return null;
          return <PlantSlot key={slot.slotId} slot={slot} position={pt} onPress={handleSlotPress} onPestPress={handlePestPress} />;
        })}

        <WateringCan
          position={canPos}
          plantedSnapPoints={plantedPottedPoints}
          onWater={handleWater}
          onDragStart={() => { canDragging.current = true; }}
          onDragEnd={() => { canDragging.current = false; }}
          baseCanSize={116}
        />

        {/* Standard HUD — settings (TL) + map (TR) + inventory (BL) */}
        <ScreenHud
          sw={sw} sh={sh}
          onMap={() => navigation.navigate('Map')}
          onInventory={() => setInvOpen(true)}
        />
        <CoinHUD />
        <GoInside room={room} navigation={navigation} />
        <RemedyBar sw={sw} sh={sh} slot0={2} />



        {popup && (
          <PlantPopup
            slot={popup.slot}
            position={popup.position}
            onHarvest={handlePopupHarvest}
            onRemove={handlePopupRemove}
            onClose={() => setPopup(null)}
            onPlant={(s) => { sow.current = s; setPopup(null); setInvOpen(true); }}
            onPots={(s) => { setPopup(null); setPots({ type: s.type, slotId: s.slotId }); }}
          />
        )}
        {pots && <PotShelf {...pots} onClose={() => setPots(null)} />}

        {/* Held-seed banner — tap a pot to plant, or tap to cancel */}
        {heldSeed && !invOpen && (
          <HeldSeedBanner flowerKey={heldSeed.flowerKey} hint={heldSeedHint(heldSeed.flowerKey, ROOM_TYPES)} onCancel={() => dispatch({ type: 'CLEAR_HELD' })} />
        )}

        {!invOpen && !popup && <Hint screen="garden" spots={{ pot: { x: potTile.cx, y: potTile.cy, r: 40 }, seed: onPlantAt, sow: onPlantAt, pick: onPlantAt, water: { x: canPos.x, y: canPos.y, r: 52 }, deliver: { x: (1306 / 1376) * sw, y: (56 / 768) * sh, r: 32 } }} />}
        {toast}
        {petOpen && <PetCare {...petOpen} onClose={() => setPetOpen(null)} />}

        {invOpen && (
          <InventoryOverlay onClose={() => { sow.current = null; setInvOpen(false); }} onPick={handlePickSeed} roomTypes={ROOM_TYPES} onBlocked={handleBlockedSeed} />
        )}
      </View>
    </GestureHandlerRootView>
  );
}

const styles = StyleSheet.create({
  root: { flex: 1, backgroundColor: '#000', overflow: 'hidden' },
  // Standard HUD
  hudTL: { position: 'absolute', top: 10, left: 14,   width: 48, height: 48, zIndex: 20 },
  hudTR: { position: 'absolute', top: 10, right: 14,  width: 48, height: 48, zIndex: 20 },
  hudBL: { position: 'absolute', bottom: 14, left: 14, width: 48, height: 48, zIndex: 20 },
  hudImg: { width: '100%', height: '100%' },
});
