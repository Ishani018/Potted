import React, { useState, useEffect, useCallback, useRef } from 'react';
import { View, Image, TouchableOpacity, StyleSheet, Text } from 'react-native';
import { useLayout } from '../context/LayoutContext';
import { GestureHandlerRootView } from 'react-native-gesture-handler';

import { playSfx } from '../engine/audio';
import { SFX } from '../engine/assets';
import { useGame } from '../context/GameContext';
import { ROOM_BGS, SEED_IMAGES, POTTED_PLANT_IMAGES, PPOT_META, HANGING_PLANT_IMAGES, HPOT_META } from '../engine/assets';
import { getSnapPoints, hungPoint, WATERING_CAN_POSITIONS, POT_SOURCE_POSITIONS, HANGING_POT_SOURCE_POSITIONS, scalePoint } from '../engine/snapPoints';
import { seedType, heldSeedHint, PETS, pestInfo } from '../constants/gameData';
import { useToast } from '../components/Toast';
import { projectSize, projectPoint } from '../engine/project';

import CoinHUD from '../components/CoinHUD';
import GoInside from '../components/GoInside';
import HungPot from '../components/HungPot';
import PottedArt from '../components/PottedArt';
import PlantSlot from '../components/PlantSlot';
import HeldSeedBanner from '../components/HeldSeedBanner';
import RemedyBar, { useRemedyUse } from '../components/RemedyBar';
import DraggablePot from '../components/DraggablePot';
import DraggableHangingPot from '../components/DraggableHangingPot';
import RoomPets from '../components/RoomPets';
import PetCare from '../components/PetCare';
import ScreenHud from '../components/ScreenHud';
import WateringCan from '../components/WateringCan';
import PlantPopup from '../components/PlantPopup';
import PotShelf from '../components/PotShelf';
import InventoryOverlay from '../components/InventoryOverlay';
import SupplyTile, { supplySlot } from '../components/SupplyTile';

// Pot types in this room — seeds of any other type can't be planted here.
const ROOM_TYPES = ['potted', 'hanging'];

// Sunroom pots/can are drawn a bit smaller than the Greenhouse's (90 / 200).
const SUN_POT_W = 78;
const SUN_CAN = 104;
const SUN_HANG_W = 205;   // hanging plant/pot canvas width (image has lots of padding)

export default function Room3Screen({ navigation, room = 3 }) {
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

  const bgSource = room > 3 ? ROOM_BGS.flat3 : ROOM_BGS.room3;

  const pottedPoints = getSnapPoints(room, 'potted', sw, sh);
  const hooks = getSnapPoints(room, 'hanging', sw, sh);
  const hangingPoints = hooks.map((pt) => hungPoint(pt, slots[pt.id]?.drop));   // each pot at the height it was hung
  const freeHooks = hooks.filter((pt) => !slots[pt.id]?.hasPot);
  const hooksFor = (id) => hooks.filter((pt) => pt.id === id || !slots[pt.id]?.hasPot);
  const allSnapPoints = [...pottedPoints, ...hangingPoints];

  const plantedSlots = Object.values(slots).filter((s) => s.room === room && s.flowerKey);

  // Shelf pots are dragged onto free shelf spots (like the Greenhouse).
  const emptyPotTargets = pottedPoints.filter((pt) => !slots[pt.id]);
  // Hooks take a dragged hanging pot too (a hook's slot always exists; hasPot
  // says whether a pot hangs there).

  const rawCan = WATERING_CAN_POSITIONS[3] ?? WATERING_CAN_POSITIONS[1];
  const canPos = scalePoint(rawCan.x, rawCan.y, sw, sh);

  const potH = Math.round(projectSize(SUN_POT_W, sw, sh) * (344 / 347));
  // Watering targets: shelf pots grow upward from pt.y, hanging pots hang below
  // the hook (same offset the Balcony uses).
  const hangingPotH = Math.round(projectSize(SUN_HANG_W, sw, sh) * 0.9);
  const plantedPottedPoints = allSnapPoints
    .filter((pt) => { const s = slots[pt.id]; return s && s.flowerKey; })
    .map((pt) => (pt.id.includes('_h')
      ? { ...pt, y: pt.y + hangingPotH * 0.5 }
      : { ...pt, y: pt.y - potH * 0.5 }));

  const handleSlotPress = useCallback((slot, position) => {
    if (canDragging.current) return;
    if (tryRemedy(slot)) return;   // a remedy is picked up: use it on this plant
    if (slot.flowerKey) setPopup({ slot, position });
  }, [tryRemedy]);

  // Tap an empty pot: plant the held seed (if it fits), else open the popup.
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

  const handlePlacePot = useCallback((pt) => {
    dispatch({ type: 'PLACE_POT', slotId: pt.id, room, drop: pt.drop }); playSfx(SFX.pop, 0.9);
  }, [dispatch]);

  // Hanging pot sizes — same as the Balcony. Stool image sets the drag hitbox;
  // drag/ghost/placed pots share the (square) hanging pot image.
  const hookPotW = Math.round(projectSize(90, sw, sh));
  const hookPotH = Math.round(hookPotW * 0.93);
  const hookDragW = Math.round(projectSize(162, sw, sh));
  const rawHookSrc = HANGING_POT_SOURCE_POSITIONS[3];
  const hookTile = supplySlot(2, sw, sh);
  const hookSrcPos = { x: hookTile.cx, y: hookTile.cy + hookPotH / 2 };

  const handleHang = useCallback((slotId, toId, drop) => dispatch({ type: 'HANG_POT', slotId, toId, drop }), [dispatch]);

  const handlePickSeed = useCallback((item) => {
    dispatch({ type: 'HOLD_SEED', invItemId: item.id, flowerKey: item.flowerKey });
    setInvOpen(false);
    // chosen for a pot you had tapped: it goes straight in
    const s = sow.current; sow.current = null;
    if (s && seedType(item.flowerKey) === s.type) { dispatch({ type: 'PLANT_HELD', slotId: s.slotId }); playSfx(SFX.pop, 0.9); }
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

  const potW = Math.round(projectSize(SUN_POT_W, sw, sh));
  const potHSrc = Math.round(potW * (344 / 347));
  const rawPotSrc = POT_SOURCE_POSITIONS[3];
  const potTile = supplySlot(1, sw, sh);
  const potSrcPos = { x: potTile.cx, y: potTile.cy + potHSrc / 2 };

  const handlePopupHarvest = () => { if (popup) { dispatch({ type: 'HARVEST_PLANT', slotId: popup.slot.slotId }); playSfx(SFX.pop, 0.9); } setPopup(null); };
  const handlePopupRemove = () => { if (popup) dispatch({ type: 'REMOVE_PLANT', slotId: popup.slot.slotId, deletePot: true }); setPopup(null); };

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

        {/* The pots you can drag out sit in the bottom row, next to the bag */}
        <SupplyTile slot={1} sw={sw} sh={sh} source={PPOT_META[player.pottedPot || 4].src} aspect={344 / 347} />
        <SupplyTile slot={2} sw={sw} sh={sh} source={HPOT_META[player.hangingPot || 'macrame'].src} />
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

        {/* Empty placed shelf pots — tap to plant the held seed */}
        {pottedPoints.filter((pt) => {
          const s = slots[pt.id];
          return s && s.hasPot === true && !s.flowerKey;
        }).map((pt) => {
          const s = slots[pt.id];
          return (
            <TouchableOpacity
              key={`emptypot_${pt.id}`}
              style={{ position: 'absolute', left: pt.x - potW / 2, top: pt.y - potHSrc, width: potW, height: potHSrc, zIndex: 5 }}
              activeOpacity={0.85}
              onPress={() => handleEmptyPotPress(pt.id, s, pt)}
            >
              <PottedArt pot={s.pot ?? player.pottedPot ?? 4} potW={potW} />
            </TouchableOpacity>
          );
        })}

        <DraggableHangingPot
          startX={hookSrcPos.x}
          startY={hookSrcPos.y - hookPotH}
          potW={hookPotW}
          potH={hookPotH}
          targets={freeHooks}
          onPlace={handlePlacePot}
          h={hookDragW}
          pot={player.hangingPot || 'macrame'}
          onTap={() => setPots({ type: 'hanging' })}
        />

        {/* Empty hanging pots — tap to plant the held seed */}
        {hangingPoints.filter((pt) => {
          const s = slots[pt.id];
          return s && s.hasPot === true && !s.flowerKey;
        }).map((pt) => {
          const s = slots[pt.id];
          return (
            <HungPot key={`emptyhook_${pt.id}`} slot={s} position={pt} hooks={hooksFor(pt.id)} h={hookDragW} onPress={() => handleEmptyPotPress(pt.id, s, pt)} onHang={handleHang} />
          );
        })}

        {/* Planted slots */}
        {plantedSlots.map((slot) => {
          const pt = allSnapPoints.find((p) => p.id === slot.slotId);
          if (!pt) return null;
          // Hanging pots use the Balcony's sizing (stage 0 image is tall & narrow).
          const hangingSize = slot.type === 'hanging'
            ? { baseWidthOverride: slot.stage === 0 ? 100 : SUN_HANG_W, potHeightOverride: 162 }
            : { baseWidthOverride: SUN_POT_W, potWidthOverride: SUN_POT_W };
          return <PlantSlot key={slot.slotId} slot={slot} position={pt} onPress={handleSlotPress} onPestPress={handlePestPress} hooks={slot.type === 'hanging' ? hooksFor(slot.slotId) : undefined} onHang={handleHang} {...hangingSize} />;
        })}

        <WateringCan
          position={canPos}
          plantedSnapPoints={plantedPottedPoints}
          onWater={handleWater}
          onDragStart={() => { canDragging.current = true; }}
          onDragEnd={() => { canDragging.current = false; }}
          baseCanSize={SUN_CAN}
        />

        <CoinHUD />
        <GoInside room={room} navigation={navigation} />

        {/* Standard HUD — settings (TL) + map (TR) + inventory (BL) */}
        <ScreenHud
          sw={sw} sh={sh}
          onMap={() => navigation.navigate('Map')}
          onInventory={() => setInvOpen(true)}
        />
        <RemedyBar sw={sw} sh={sh} slot0={3} />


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
  nurseryBtn: { position: 'absolute', top: 10, right: 14, width: 52, height: 52, zIndex: 20 },
  nurseryImg: { width: 52, height: 52 },
  inventoryBtn: { position: 'absolute', top: 10, left: 14, width: 52, height: 52, zIndex: 20 },
  inventoryImg: { width: 52, height: 52 },
});
