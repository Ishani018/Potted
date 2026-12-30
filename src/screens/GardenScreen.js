import { useGame } from '../context/GameContext';
import { GARDEN_BASE } from '../engine/gardens';
import Room1Screen from './Room1Screen';
import Room2Screen from './Room2Screen';
import Room3Screen from './Room3Screen';

const LAYOUT = { 1: Room1Screen, 2: Room2Screen, 3: Room3Screen };

export default function GardenScreen({ navigation }) {
  const { state } = useGame();
  const room = GARDEN_BASE[state.player.currentRoom] ? state.player.currentRoom : 1;
  const Layout = LAYOUT[GARDEN_BASE[room]];
  return <Layout key={room} navigation={navigation} room={room} />;
}
