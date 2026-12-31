# Tastique source code

© 2026 naumovskimm-stack. All rights reserved. This code is published so people can read it.
It is not open source: see [LICENSE](../LICENSE).

## How it is put together

- `web/`: the app's pages and logic.
  - `rb.js`: reads recipes from links and text, converts units to metric, and stores recipes and the shopping list.
  - `ingart.py`: draws the painted ingredient pictures and writes `ingart.js`.
  - `build.py`: shared design pieces, such as the paper look, buttons and painted animations.
  - `build_app.py`: writes the screens into `screens/`.
  - `build_index.py`: bundles everything into the single `index.html` the app loads.
  - `runtime.js`: the small screen runtime.
  - `design/`: the original screen designs.
- `android/`: the Android app.
  - `MainActivity.java`: a WebView that shows `index.html`. It also handles links shared from other apps, in-app logins, and reading pages and posts.

## Building

Requirements: Python 3, JDK 17, Android SDK 36 and Gradle 8.14.

```
cd source/web
python3 ingart.py
python3 build_app.py
python3 build_index.py ../android/app/src/main/assets/index.html

cd ../android
echo "sdk.dir=/path/to/android-sdk" > local.properties
gradle assembleRelease
```

A signed release build needs your own key, listed in `android/keystore.properties`; see `app/build.gradle`.
Never commit that file or the key.
