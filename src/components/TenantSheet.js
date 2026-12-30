import React from 'react';
import { View, Image, Pressable, ScrollView } from 'react-native';
import { useGame } from '../context/GameContext';
import { CUSTOMERS } from '../constants/gameData';
import { UI } from '../engine/ui';
import { SFX } from '../engine/assets';
import { playSfx } from '../engine/audio';
import { needsOf, lovesOf, lookers, ready, tenantHearts, tenantLine, rentOf, rentDue, rentDays } from '../engine/tenants';
import CustomerSprite from './CustomerSprite';
import Sheet, { T, Hearts, Coins, SOFT } from './Sheet';
import PaintedButton from './PaintedButton';

const Tick = ({ ok, label }) => (
  <View style={{ flexDirection: 'row', alignItems: 'center', gap: 6, paddingVertical: 1.5 }}>
    <Image source={UI[ok ? 'heart' : 'heart_off'].src} style={{ width: 14, height: 13 }} resizeMode="contain" />
    <T size={13.5} color={ok ? '#4a2a10' : '#a0703a'}>{label}</T>
  </View>
);

// Who lives in this flat, what they need, and what would make them happier.
export default function TenantSheet({ home, onClose }) {
  const { state, dispatch } = useGame(), p = state.player, t = p.tenants?.[home], needs = needsOf(p, home), ok = ready(p, home);
  const [pick, setPick] = React.useState(null), [sure, setSure] = React.useState(false);
  const list = t ? [] : lookers(p, home), who = t?.who ?? (list.includes(pick) ? pick : list[0]);
  const now = Date.now(), due = rentDue(p, home, now);
  if (!who) {
    return (
      <Sheet title="Who lives here?" onClose={onClose}>
        <T size={16}>Nobody yet.</T>
        <T size={14} body color={SOFT} style={{ marginTop: 4 }}>People you help at the florist may ask to live in your flat. Serve a few customers, then come back.</T>
      </Sheet>
    );
  }
  const c = CUSTOMERS[who], loves = lovesOf(p, home, who);
  return (
    <Sheet title={t ? `${c.name} lives here` : 'Who would you like to invite?'} width={560} onClose={onClose} right={t ? <Hearts n={tenantHearts(p, home)} size={20} /> : null}>
      <View style={{ flexDirection: 'row', gap: 16 }}>
        <View style={{ width: 118, alignItems: 'center' }}><CustomerSprite customerKey={who} height={172} /></View>
        <View style={{ flex: 1 }}>
          {!t && list.length > 1 && (
            <ScrollView horizontal showsHorizontalScrollIndicator={false} style={{ flexGrow: 0 }} contentContainerStyle={{ gap: 14, paddingBottom: 6 }}>
              {list.map((k) => <Pressable key={k} onPress={() => setPick(k)} style={{ borderBottomWidth: 2.5, borderBottomColor: k === who ? '#7f9f6b' : 'transparent' }}><T size={16} color={k === who ? '#4a2a10' : '#a07c54'}>{CUSTOMERS[k].name}</T></Pressable>)}
            </ScrollView>
          )}
          <T size={14} body color={SOFT}>{t ? `“${tenantLine(p, home)}”` : c.bio}</T>
          <View style={{ flexDirection: 'row', gap: 20, marginTop: 6 }}>
            <View style={{ flex: 1 }}><T size={14.5} style={{ marginBottom: 2 }}>Every home needs</T>{needs.map((n) => <Tick key={n.id} {...n} />)}</View>
            <View style={{ flex: 1 }}><T size={14.5} style={{ marginBottom: 2 }}>{`${c.name} loves`}</T>{loves.map((n) => <Tick key={n.id} {...n} />)}</View>
          </View>
        </View>
      </View>
      <View style={{ flexDirection: 'row', alignItems: 'center', justifyContent: 'flex-end', gap: 10, marginTop: 10 }}>
        <View style={{ flexDirection: 'row', alignItems: 'center', gap: 5, marginRight: 'auto' }}><T size={13} color={SOFT}>Rent each day</T><Coins n={t ? rentOf(p, home) : `up to ${36 + 4 * (Number(home) - 1)}`} size={15} /></View>
        {t ? (
          <>
            <PaintedButton label={sure ? 'Tap again' : 'Say goodbye'} tone="cream" h={34} fontSize={13} onPress={() => { if (!sure) setSure(true); else { dispatch({ type: 'MOVE_OUT', home }); onClose(); } }} />
            <PaintedButton label={due ? `Collect ${rentOf(p, home) * Math.max(1, rentDays(p, home, now))} coins` : 'Rent tomorrow'} tone="green" h={34} fontSize={13} disabled={!due} onPress={() => { dispatch({ type: 'COLLECT_RENT', home, now: Date.now(), seed: Math.random() }); playSfx(SFX.coin, 0.9); }} />
          </>
        ) : <PaintedButton label={ok ? `Invite ${c.name}` : 'Not ready yet'} tone="green" h={36} fontSize={14} disabled={!ok} onPress={() => { dispatch({ type: 'MOVE_IN', home, who, now: Date.now() }); playSfx(SFX.pop, 0.9); }} />}
      </View>
    </Sheet>
  );
}
