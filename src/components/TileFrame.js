import React from 'react';
import { Image, StyleSheet } from 'react-native';
import { BOOK_ART } from '../engine/flowers';

// What stands behind a picture on a book page: nothing, except a soft watercolour wash under the chosen one.
export default function TileFrame({ state = 'empty' }) {
  if (state !== 'selected') return null;
  return <Image source={BOOK_ART.wash} style={[StyleSheet.absoluteFill, { width: '100%', height: '100%' }]} resizeMode="contain" />;
}
