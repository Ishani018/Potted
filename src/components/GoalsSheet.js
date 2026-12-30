import React from 'react';
import { View, Image, Pressable, Animated } from 'react-native';
import { useGame } from '../context/GameContext';
import { UI } from '../engine/ui';
import { SFX } from '../engine/assets';
import { playSfx } from '../engine/audio';
import { DECOR } from '../engine/decor';
import { openGoals, progress, isDone, waiting, GOALS, claimed } from '../engine/goals';
import { nameOf } from '../engine/house';
import { careImage } from './PetCare';
import Sheet, { T, Coins, SOFT } from './Sheet';
import PaintedButton from './PaintedButton';

const Gift = ({ g }) => (g.piece && DECOR[g.piece] ? <Image accessibilityLabel={nameOf(DECOR[g.piece])} source={DECOR[g.piece].views[0][0]} style={{ width: 50, height: 46 }} resizeMode="contain" /> : g.food ? <Image source={careImage(g.food)} style={{ width: 42, height: 44 }} resizeMode="contain" /> : <Coins n={g.coins} size={17} />);

// Three things to aim for, each with a present.
export default function GoalsSheet({ onClose }) {
  const { state, dispatch } = useGame(), p = state.player, list = openGoals(p), done = GOALS.filter((g) => claimed(p, g)).length;
  return (
    <Sheet title="Little plans" width={500} onClose={onClose} right={<T size={13} color={SOFT}>{`${done} of ${GOALS.length} done`}</T>}>
      {list.length === 0 && <T size={16} color={SOFT} style={{ paddingVertical: 20, textAlign: 'center' }}>You have done everything on the list. The town is lucky to have you.</T>}
      {list.map((g, i) => {
        const ok = isDone(p, g), n = progress(p, g);
        return (
          <View key={g.id} style={{ flexDirection: 'row', alignItems: 'center', gap: 12, paddingVertical: 9, borderTopWidth: i ? 1 : 0, borderTopColor: '#e6d0a6' }}>
            <View style={{ flex: 1 }}>
              <T size={16.5}>{g.text}</T>
              <T size={12.5} body color={SOFT}>{ok ? 'All done. Your present is ready!' : g.need > 1 ? `${g.hint} ${n} of ${g.need} so far.` : g.hint}</T>
            </View>
            <View style={{ width: 62, alignItems: 'center' }}><Gift g={g.gift} /></View>
            {ok && <PaintedButton label="Collect" tone="green" h={34} fontSize={13} onPress={() => { dispatch({ type: 'CLAIM_GOAL', id: g.id }); playSfx(SFX.coin, 0.9); }} />}
          </View>
        );
      })}
    </Sheet>
  );
}

// The button that opens it. It hops when a present is waiting.
export function GoalsButton({ style, onPress }) {
  const { state } = useGame(), n = waiting(state.player), a = React.useRef(new Animated.Value(0)).current;
  React.useEffect(() => {
    if (!n) { a.setValue(0); return undefined; }
    const loop = Animated.loop(Animated.sequence([Animated.timing(a, { toValue: 1, duration: 200, useNativeDriver: true }), Animated.timing(a, { toValue: 0, duration: 240, useNativeDriver: true }), Animated.delay(2600)]));
    loop.start(); return () => loop.stop();
  }, [n > 0]);
  return (
    <Pressable accessibilityLabel="Little plans" onPress={onPress} style={style}>
      <Animated.View style={{ flex: 1, transform: [{ translateY: a.interpolate({ inputRange: [0, 1], outputRange: [0, -7] }) }] }}>
        <Image source={UI.i_check.src} style={{ width: '100%', height: '100%' }} resizeMode="contain" />
        {n > 0 && <View style={{ position: 'absolute', right: -1, top: -1, minWidth: 18, height: 18, borderRadius: 9, backgroundColor: '#c9503f', alignItems: 'center', justifyContent: 'center' }}><T size={12} color="#fff3d8">{n}</T></View>}
      </Animated.View>
    </Pressable>
  );
}
