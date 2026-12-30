import React from 'react';
import { Image, TouchableOpacity } from 'react-native';
import { UI_IMAGES } from '../engine/assets';

// Standard corner HUD, positioned at fixed Plopper coords (1376×768 base, CENTER
// anchor) so the buttons sit in the exact same spot on every screen. Pass the
// measured container size (sw/sh). Each button is optional — pass its handler to
// show it: onSettings (top-left), onMap (top-right), onInventory (bottom-left),
// onBook (top-right, under the map).
const PLOPPER_W = 1376;
const PLOPPER_H = 768;

// { x, y, w, h } centre + size in base px (laid out in Plopper with safe margins).
const HUD = {
  settings:  { x: 62,   y: 56,  w: 88, h: 88 },
  map:       { x: 1306, y: 56,  w: 88, h: 88 },
  inventory: { x: 62,   y: 708, w: 88, h: 88 },
  book:      { x: 1306, y: 158, w: 88, h: 88 }, // under the map button
  bookLow:   { x: 166,  y: 708, w: 88, h: 88 }, // beside the inventory
  bookTop:   { x: 1306, y: 56,  w: 88, h: 88 }, // top-right when there's no map button
};

function place(slot, sw, sh) {
  const w = (slot.w / PLOPPER_W) * sw;
  const h = (slot.h / PLOPPER_H) * sh;
  const cx = (slot.x / PLOPPER_W) * sw;
  const cy = (slot.y / PLOPPER_H) * sh;
  return { position: 'absolute', left: cx - w / 2, top: cy - h / 2, width: w, height: h, zIndex: 30 };
}

export default function ScreenHud({ sw, sh, onSettings, onMap, onInventory, onBook, bookLow }) {
  if (!sw || !sh) return null;
  return (
    <>
      {onSettings && (
        <TouchableOpacity style={place(HUD.settings, sw, sh)} onPress={onSettings} activeOpacity={0.8}>
          <Image source={UI_IMAGES.settingsnobg} style={{ width: '100%', height: '100%' }} resizeMode="contain" />
        </TouchableOpacity>
      )}
      {onMap && (
        <TouchableOpacity style={place(HUD.map, sw, sh)} onPress={onMap} activeOpacity={0.8}>
          <Image source={UI_IMAGES.mapicon} style={{ width: '100%', height: '100%' }} resizeMode="contain" />
        </TouchableOpacity>
      )}
      {onInventory && (
        <TouchableOpacity style={place(HUD.inventory, sw, sh)} onPress={onInventory} activeOpacity={0.8}>
          <Image source={UI_IMAGES.inventorybtn} style={{ width: '100%', height: '100%' }} resizeMode="contain" />
        </TouchableOpacity>
      )}
      {onBook && (
        <TouchableOpacity style={place(bookLow ? HUD.bookLow : onMap ? HUD.book : HUD.bookTop, sw, sh)} onPress={onBook} activeOpacity={0.8}>
          <Image source={UI_IMAGES.flowerbook} style={{ width: '100%', height: '100%' }} resizeMode="contain" />
        </TouchableOpacity>
      )}
    </>
  );
}

