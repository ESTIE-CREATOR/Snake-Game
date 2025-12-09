# 🐍 Snake Game - Web Version

A classic Snake game built for Telegram Mini Apps, Android, iOS, and Desktop browsers.

## 🎮 Features

- ✅ Works on **all devices** (phone, tablet, laptop)
- ✅ **Touch controls** for mobile
- ✅ **Keyboard controls** for desktop
- ✅ **Special food** every 5th item (worth 50 points!)
- ✅ **Multiple difficulty levels** (Easy, Moderate, Hard)
- ✅ **Sound effects** with volume control
- ✅ **Dark/Light themes**
- ✅ **High score tracking**
- ✅ **Telegram Mini App** ready

## 🚀 Quick Start

### View Locally

1. **Simple Method**: Double-click `index.html` to open in browser
2. **Server Method**: Run `python -m http.server 8000` in this folder, then visit `http://localhost:8000`

### Deploy to Telegram

See **[DEPLOYMENT.md](./DEPLOYMENT.md)** for complete deployment instructions!

**Quick Steps:**
1. Host files online (GitHub Pages, Netlify, etc.)
2. Create bot with @BotFather
3. Create Mini App and link to your URL
4. Share with friends!

## 📁 File Structure

```
web/
├── index.html              # Main game HTML
├── game.js                # Game logic
├── styles.css             # Styling
├── telegram-integration.js # Telegram SDK integration
├── DEPLOYMENT.md          # Deployment guide
├── README.md              # This file
└── test-local.html        # Local test launcher
```

## 🎯 Controls

### Desktop
- **Arrow Keys** or **WASD** - Move snake
- **P** - Pause/Resume
- **ESC** - Return to menu

### Mobile
- **Swipe** in any direction - Move snake
- **Direction buttons** - Tap to move
- **Pause button** - Pause/Resume

## 🎨 Gameplay

- Eat **red circles** = 10 points
- Eat **white circles** (every 5th) = 50 points!
- Avoid walls and your tail
- Snake grows with each food

## 📱 Telegram Mini App

The game is fully integrated with Telegram's WebApp SDK:
- Automatic theme detection
- Back button support
- Haptic feedback
- Viewport optimization

## 🔧 Customization

All game settings are in `game.js`:
- Grid size
- Game speed
- Colors
- Sound settings

## 📄 License

Free to use and modify!

## 🆘 Support

See DEPLOYMENT.md for troubleshooting and setup help.

---

**Enjoy playing! 🐍**

