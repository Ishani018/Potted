import React from 'react';
import PaintedButton from './PaintedButton';
import { gardenFlat } from '../engine/gardens';

// Back through the garden door, into the home this garden belongs to.
export default function GoInside({ room, navigation }) {
  const flat = gardenFlat(room);
  return (
    <PaintedButton label="Go inside" h={34} fontSize={14} style={{ position: 'absolute', top: 10, left: 128, zIndex: 20 }}
      onPress={() => (flat ? navigation.navigate('Flat', { flat }) : navigation.navigate('Home'))} />
  );
}
