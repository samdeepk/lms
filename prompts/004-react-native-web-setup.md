# Prompt: Set up environment for React Native web development with common component libraries
**Date:** 2025-08-06
**Prompt:**
set up environment to react native web devlopment with libraries for most common components

**Generated Code/Changes:**

## 1. Initialize React Native project (if not already present)
```zsh
npx react-native init mobile
```

## 2. Add React Native Web support
```zsh
cd mobile
npm install react-native-web
```

## 3. Install common component libraries
```zsh
npm install @react-navigation/native @react-navigation/stack
npm install react-native-paper
npm install react-native-vector-icons
npm install react-native-safe-area-context
npm install react-native-gesture-handler
npm install react-native-reanimated
npm install react-native-screens
```

## 4. (Optional) Install Expo for easier cross-platform development
```zsh
npm install -g expo-cli
expo init mobile-expo
```

## 5. Add web entry point (if not using Expo)
Create or update `mobile/index.web.js`:
```js
import App from './App';
import { AppRegistry } from 'react-native';

AppRegistry.registerComponent('main', () => App);
AppRegistry.runApplication('main', {
  rootTag: document.getElementById('app-root'),
});
```

## 6. Add scripts to `mobile/package.json` for web
```json
"scripts": {
  "web": "react-scripts start"
}
```

## 7. You are now ready to develop React Native apps for web and mobile with common UI libraries.
