import './imports';
import 'react-native-gesture-handler';
import React, { useState, useCallback } from 'react';
import { View } from 'react-native';
import { useFonts } from 'expo-font';
import { NavigationContainer, createNavigationContainerRef } from '@react-navigation/native';
import { createStackNavigator } from '@react-navigation/stack';
import { StatusBar } from 'expo-status-bar';
import { SafeAreaProvider } from 'react-native-safe-area-context';
import { GestureHandlerRootView } from 'react-native-gesture-handler';

import { GameProvider } from './src/context/GameContext';
import { LayoutContext } from './src/context/LayoutContext';
import { fitStage } from './src/engine/stage';
import SideFrames from './src/components/SideFrames';
import LoadingScreen from './src/screens/LoadingScreen';
import MainScreen from './src/screens/MainScreen';
import MapScreen from './src/screens/MapScreen';
import HomeScreen from './src/screens/HomeScreen';
import ApartmentScreen from './src/screens/ApartmentScreen';
import GardenScreen from './src/screens/GardenScreen';
import NurseryScreen from './src/screens/NurseryScreen';
import PetShopScreen from './src/screens/PetShopScreen';
import PetFoodScreen from './src/screens/PetFoodScreen';
import FosterScreen from './src/screens/FosterScreen';
import CounterScreen from './src/screens/CounterScreen';
import TradeScreen from './src/screens/TradeScreen';
import TradingScreen from './src/screens/TradingScreen';
import GalleryScreen from './src/screens/GalleryScreen';
import PostOfficeScreen from './src/screens/PostOfficeScreen';
import BuildingScreen from './src/screens/BuildingScreen';
import LobbyScreen from './src/screens/LobbyScreen';
import PlotScreen from './src/screens/PlotScreen';
import SettingsScreen from './src/screens/SettingsScreen';
import FlowerBookScreen from './src/screens/FlowerBookScreen';
import BouquetScreen from './src/screens/BouquetScreen';
import CatchUpSummary from './src/components/CatchUpSummary';
import NoticeToast from './src/components/NoticeToast';
import AdventureResult from './src/components/AdventureResult';

const Stack = createStackNavigator();

const navRef = createNavigationContainerRef();
// Development only: lets the screenshot script jump straight to a screen.
if (__DEV__) globalThis.__pottedNav = navRef;

export default function App() {
  const [layout, setLayout] = useState(() => fitStage(854, 480));
  // Current screen — the catch-up summary waits until you're past the title.
  const [route, setRoute] = useState('Main');
  // Load the pixel font used by the trade screen. Don't block the whole app on
  // it — if loading hangs or errors, render anyway (the font applies once ready,
  // and falls back to system font otherwise) instead of showing a black screen.
  useFonts({
    PottedSerif: require('./assets/fonts/PottedSerif.ttf'),   // titles and buttons (SIL Open Font License)
    Nunito: require('./assets/fonts/Nunito_700Bold.ttf'),           // everything you read (SIL Open Font License)
  });

  const onLayout = useCallback((e) => {
    const { width, height } = e.nativeEvent.layout;
    if (width > 0 && height > 0) setLayout(fitStage(width, height));
  }, []);

  return (
    <GestureHandlerRootView style={{ flex: 1, overflow: 'hidden' }}>
      <SafeAreaProvider style={{ flex: 1 }}>
        <GameProvider>
          <LayoutContext.Provider value={layout}>
            <View style={{ flex: 1, backgroundColor: '#24140b', overflow: 'hidden' }} onLayout={onLayout}>
            <SideFrames w={layout.sideW} h={layout.barH} />
            <View style={{ position: 'absolute', left: layout.left, top: layout.top, width: layout.width, height: layout.height, overflow: 'hidden', transform: [{ scale: layout.scale }] }}>
              <NavigationContainer ref={navRef} onStateChange={(nav) => nav && setRoute(nav.routes[nav.index]?.name)}>
                <StatusBar hidden />
                <Stack.Navigator
                  initialRouteName="Main"
                  screenOptions={{
                    headerShown: false,
                    gestureEnabled: false,
                    animationEnabled: true,
                    cardStyle: { backgroundColor: '#000' },
                  }}
                >
                  <Stack.Screen name="Loading" component={LoadingScreen} />
                  <Stack.Screen name="Main" component={MainScreen} />
                  <Stack.Screen name="Map" component={MapScreen} />
                  <Stack.Screen name="Home" component={HomeScreen} />
                  <Stack.Screen name="Garden" component={GardenScreen} />
                  <Stack.Screen name="Nursery" component={NurseryScreen} />
                  <Stack.Screen name="PetShop" component={PetShopScreen} />
                  <Stack.Screen name="PetFood" component={PetFoodScreen} />
                  <Stack.Screen name="Foster" component={FosterScreen} />
                  <Stack.Screen name="Counter" component={CounterScreen} />
                  <Stack.Screen name="Trade" component={TradeScreen} />
                  <Stack.Screen name="Trading" component={TradingScreen} />
                  <Stack.Screen name="Gallery" component={GalleryScreen} />
                  <Stack.Screen name="PostOffice" component={PostOfficeScreen} />
                  <Stack.Screen name="Lobby" component={LobbyScreen} />
                  <Stack.Screen name="Building" component={BuildingScreen} />
                  <Stack.Screen name="Plot" component={PlotScreen} />
                  <Stack.Screen name="Flat" getId={({ params }) => String(params?.flat)}>
                    {({ navigation, route }) => <ApartmentScreen navigation={navigation} route={{ params: { aptId: route.params?.flat } }} />}
                  </Stack.Screen>
                  <Stack.Screen name="Settings" component={SettingsScreen} />
                  <Stack.Screen name="FlowerBook" component={FlowerBookScreen} />
                  <Stack.Screen name="Bouquet" component={BouquetScreen} />
                </Stack.Navigator>
              </NavigationContainer>
              <AdventureResult />
              <CatchUpSummary hidden={route === 'Main' || route === 'Loading'} />
              {/* Pet notices wait until the welcome-back card is closed */}
              <NoticeToast route={route} hidden={route === 'Main' || route === 'Loading'} onVisit={() => navRef.isReady() && navRef.navigate('Foster')} />
            </View>
            </View>
          </LayoutContext.Provider>
        </GameProvider>
      </SafeAreaProvider>
    </GestureHandlerRootView>
  );
}
