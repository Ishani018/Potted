import React, { useState, useEffect, useCallback, useRef } from 'react';
import { View, Image, TouchableOpacity, StyleSheet, Text } from 'react-native';
import { useLayout } from '../context/LayoutContext';
import { GestureHandlerRootView } from 'react-native-gesture-handler';

import { playSfx } from '../engine/audio';
import { SFX } from '../engine/assets';
import { useGame } from '../context/GameContext';
import { ROOM_BGS, UI_IMAGES, PAINTING_IMAGES, PET_IMAGES, HANGING_PLANT_IMAGES, HPOT_META, POTTED_PLANT_IMAGES, SEED_IMAGES } from '../engine/assets';
import { getSnapPoints, hungPoint, WATERING_CAN_POSITIONS, DECOR_POSITIONS, POT_SOURCE_POSITIONS, scalePoint } from '../engine/snapPoints';
import { seedType, heldSeedHint, PETS, pestInfo } from '../constants/gameData';
import { useToast } from '../components/Toast';
import { projectSize, projectPoint } from '../engine/project';

import CoinHUD from '../components/CoinHUD';
import GoInside from '../components/GoInside';
import HungPot from '../components/HungPot';
import PlantSlot from '../components/PlantSlot';
import HeldSeedBanner from '../components/HeldSeedBanner';
import RemedyBar, { useRemedyUse } from '../components/RemedyBar';
import DraggableHangingPot from '../components/DraggableHangingPot';
import SupplyTile, { supplySlot } from '../components/SupplyTile';
import RoomPets from '../components/RoomPets';
import PetCare from '../components/PetCare';
import ScreenHud from '../components/ScreenHud';
import WateringCan from '../components/WateringCan';
import PlantPopup from '../components/PlantPopup';
import PotShelf from '../components/PotShelf';
import InventoryOverlay from '../components/InventoryOverlay';

// Pot types in this room (Balcony: hanging pots only) — seeds of another type can't be planted here.
const ROOM_TYPES = ['hanging'];

// height of a hanging pot in the room, in base pixels (the PlantSlot default is the same)
const HANG_POT_H = 186;

export default function Room2Screen({ navigation, room = 2 }) {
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

  const bgSource = room > 3 ? ROOM_BGS.flat2 : ROOM_BGS.room2;

  const hooks = getSnapPoints(room, 'hanging', sw, sh);
  const hangingPoints = hooks.map((pt) => hungPoint(pt, slots[pt.id]?.drop));   // each pot at the height it was hung
  const freeHooks = hooks.filter((pt) => !slots[pt.id]?.hasPot);
  const hooksFor = (id) => hooks.filter((pt) => pt.id === id || !slots[pt.id]?.hasPot);
  const allSnapPoints = hangingPoints;

  const plantedSlots = Object.values(slots).filter((s) => s.room === room && s.flowerKey);


  const rawCan = WATERING_CAN_POSITIONS[2];
  const canPos = scalePoint(rawCan.x, rawCan.y, sw, sh);

  // Hanging plants hang DOWN from the rod snap point; the waterable point must
  // sit at the plant's visual center (~half the displayed plant height below the
  // rod) so the watering-can spout actually hovers over the plant.
  const hangingDisplayH = projectSize(HANG_POT_H, sw, sh);
  const plantedHangingPoints = hangingPoints
    .filter((pt) => { const s = slots[pt.id]; return s && s.flowerKey; })
    .map((pt) => ({ ...pt, y: pt.y + hangingDisplayH * 0.45 }));

  const handleSlotPress = useCallback((slot, position) => {
    if (canDragging.current) return;
    if (tryRemedy(slot)) return;   // a remedy is picked up: use it on this plant
    if (slot.flowerKey) setPopup({ slot, position });
  }, [tryRemedy]);

  // Tap an empty hanging pot: plant the held seed, or open the popup.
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

  const handleHang = useCallback((slotId, toId, drop) => dispatch({ type: 'HANG_POT', slotId, toId, drop }), [dispatch]);

  const handlePickSeed = useCallback((item) => {
    dispatch({ type: 'HOLD_SEED', invItemId: item.id, flowerKey: item.flowerKey });
    setInvOpen(false);
    // chosen for a pot you had tapped: it goes straight in
    const s = sow.current; sow.current = null;
    if (s && seedType(item.flowerKey) === s.type) { dispatch({ type: 'PLANT_HELD', slotId: s.slotId }); playSfx(SFX.pop, 0.9); }
  }, [dispatch]);

  const handlePlacePot = useCallback((pt) => {
    dispatch({ type: 'PLACE_POT', slotId: pt.id, room, drop: pt.drop }); playSfx(SFX.pop, 0.9);
  }, [dispatch, room]);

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
  const handlePopupRemove = () => { if (popup) dispatch({ type: 'REMOVE_PLANT', slotId: popup.slot.slotId, deletePot: true }); setPopup(null); };

  const photoFrameKey = player.placedDecor?.room2?.photoFrame ?? null;
  const petKey = player.placedDecor?.room2?.pet ?? null;

  // stool image size (potonstool) — sets the hitbox and rest display
  const potW = Math.round(projectSize(100, sw, sh));
  const potH = Math.round(potW * 0.93);
  // drag + ghost + placed empty pot share the same image (emptyhangingpotwithseed)
  // and size so they all match. Bump this number to resize all three together.
  const dragW = Math.round(projectSize(HANG_POT_H, sw, sh));
  const rawPos2 = POT_SOURCE_POSITIONS[2];
  const potTile = supplySlot(1, sw, sh);
  const potSrcPos = { x: potTile.cx, y: potTile.cy + potH / 2 };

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
        <SupplyTile slot={1} sw={sw} sh={sh} source={HPOT_META[player.hangingPot || 'macrame'].src} />
        <DraggableHangingPot
          startX={potSrcPos.x}
          startY={potSrcPos.y - potH}
          potW={potW}
          potH={potH}
          targets={freeHooks}
          onPlace={handlePlacePot}
          h={dragW}
          pot={player.hangingPot || 'macrame'}
          onTap={() => setPots({ type: 'hanging' })}
        />

        {/* Empty placed hanging pots — pot dragged onto a rod, no seed yet */}
        {hangingPoints.filter((pt) => {
          const s = slots[pt.id];
          return s && s.hasPot === true && !s.flowerKey;
        }).map((pt) => {
          const s = slots[pt.id];
          return (
            <HungPot key={`emptypot_${pt.id}`} slot={s} position={pt} hooks={hooksFor(pt.id)} h={dragW} onPress={() => handleEmptyPotPress(pt.id, s, pt)} onHang={handleHang} />
          );
        })}

        {/* Planted slots — room 2 hanging pots sized to match the empty pot (170) */}
        {plantedSlots.map((slot) => {
          const pt = allSnapPoints.find((p) => p.id === slot.slotId);
          if (!pt) return null;
          // Stage 0 (hangingpotwithseedvisible 367×891) = tall narrow frame.
          // Grown stages (1024×1024) have a lot of transparent padding around the
          // plant, so the VISIBLE plant is smaller than the canvas width suggests.
          // ~200 makes the bloom's pot match the empty hanging pot's size.
          const isSeedVisible = slot.stage === 0;
          return (
            <PlantSlot
              key={slot.slotId}
              slot={slot}
              position={pt}
              onPress={handleSlotPress}
              onPestPress={handlePestPress} hooks={slot.type === 'hanging' ? hooksFor(slot.slotId) : undefined} onHang={handleHang}
              baseWidthOverride={isSeedVisible ? 85 : 200}
            />
          );
        })}

        <WateringCan
          position={canPos}
          plantedSnapPoints={plantedHangingPoints}
          onWater={handleWater}
          onDragStart={() => { canDragging.current = true; }}
          onDragEnd={() => { canDragging.current = false; }}
          baseCanSize={125}
        />

        <CoinHUD />
        <GoInside room={room} navigation={navigation} />

        {/* Standard HUD — settings (TL) + map (TR) + inventory (BL) */}
        <ScreenHud
          sw={sw} sh={sh}
          onMap={() => navigation.navigate('Map')}
          onInventory={() => setInvOpen(true)}
        />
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

        {heldSeed && !invOpen && (
          <HeldSeedBanner flowerKey={heldSeed.flowerKey} hint={heldSeedHint(heldSeed.flowerKey, ROOM_TYPES)} onCancel={() => dispatch({ type: 'CLEAR_HELD' })} />
        )}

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
