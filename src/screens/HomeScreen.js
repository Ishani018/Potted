import React, { useMemo } from 'react';
import ApartmentScreen from './ApartmentScreen';

// The first house. It is arranged just like a flat, and has the three garden doors, your pets and the goose.
// Other screens can open it with a pet to be with: navigate('Home', { pet }).
export default function HomeScreen({ navigation, route }) {
  const pet = route?.params?.pet;
  const r = useMemo(() => ({ params: { aptId: 'home', pet } }), [pet]);
  return <ApartmentScreen navigation={navigation} route={r} />;
}
