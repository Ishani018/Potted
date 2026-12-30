# Publishing Potted, step by step

Done: game, icon, store pictures, listing words, privacy page, trailer, reels, posts, build settings for Android and iPhone/iPad.

## Before anything public
1. **Music.** Check the licence of "Sunlight on the Sprouts". It is in the game and in every video. You need the right to use it in an app and in promotion.
2. Read the listing once and change anything that does not sound like you.

## Android
1. In the project folder: `npm install`
2. `npx eas-cli login` (your Expo account)
3. `npx eas-cli build --platform android --profile preview` gives a file you can put on a real phone. Play for ten minutes with the sound on.
4. `npx eas-cli build --platform android --profile production` gives the file for the Play Store.
5. Play Console: create the app, paste `store/PLAY_LISTING.md`, answer the forms with `store/PLAY_FORMS.md`, upload the pictures.
6. If yours is a newer personal developer account, Google asks for a closed test with real testers before release. Play Console shows how many and for how long.

## iPhone and iPad
1. Needs a paid Apple Developer account.
2. `npx eas-cli build --platform ios --profile production`
3. App Store Connect: create the app with `com.ishani.potted`, paste `store/APP_STORE_LISTING.md`, upload the pictures.
4. Try it with TestFlight on a real iPhone and iPad first. It has not been run on either yet.

## Launch day
Change "Coming soon" to the store link in the captions (`potted_marketing_kit/words`).
