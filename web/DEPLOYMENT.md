# 🐍 Snake Game - Deployment Guide

## 🚀 Quick Start - View Your Game Locally

### Option 1: Simple File Opening (Easiest)
1. Navigate to the `web` folder
2. Double-click `index.html` to open it in your browser
3. The game will run locally!

### Option 2: Using Python HTTP Server (Recommended)
1. Open terminal/command prompt in the `web` folder
2. Run one of these commands:

**Python 3:**
```bash
python -m http.server 8000
```

**Python 2:**
```bash
python -m SimpleHTTPServer 8000
```

3. Open your browser and go to: `http://localhost:8000`

### Option 3: Using Node.js (if you have it)
```bash
npx http-server -p 8000
```

Then open: `http://localhost:8000`

---

## 📱 Deploying to Telegram Mini App

### Step 1: Host Your Game Online

You need to host your game files on a web server. Here are free options:

#### Option A: GitHub Pages (Free & Easy)
1. Create a GitHub account at https://github.com
2. Create a new repository (make it public)
3. Upload all files from the `web` folder to the repository
4. Go to Settings → Pages
5. Select your branch (usually `main`) and `/root` folder
6. Click Save - GitHub will give you a URL like: `https://yourusername.github.io/repository-name`
7. Your game is now live!

#### Option B: Netlify (Free & Fast)
1. Go to https://www.netlify.com
2. Sign up for free
3. Drag and drop your `web` folder
4. Get instant URL: `https://your-game-name.netlify.app`

#### Option C: Vercel (Free)
1. Go to https://vercel.com
2. Sign up for free
3. Import your repository or upload files
4. Get instant URL

#### Option D: Telegram Web Hosting (Free for Telegram Bots)
- Telegram provides free hosting for Mini Apps
- See Step 2 below

### Step 2: Create Telegram Bot

1. Open Telegram and search for **@BotFather**
2. Send `/newbot` command
3. Follow instructions to name your bot
4. BotFather will give you a **Bot Token** (save this!)

### Step 3: Set Up Mini App

1. In BotFather, send `/newapp`
2. Select your bot
3. Fill in the details:
   - **Title**: Snake Game
   - **Short name**: snakegame (must be unique, lowercase, no spaces)
   - **Description**: Classic Snake Game - Play on any device!
   - **Photo**: Upload a game icon (optional)
   - **Web App URL**: Your hosted game URL (from Step 1)
   - **GIF**: Optional animation
   - **Short name**: Same as above

4. BotFather will give you a link like: `https://t.me/yourbot/snakegame`

### Step 4: Test Your Mini App

1. Click the link BotFather provided
2. Or add a menu button to your bot:
   - Send `/mybots` to BotFather
   - Select your bot
   - Choose "Edit Bot" → "Edit Menu Button"
   - Set button text: "Play Game"
   - Set URL: Your Mini App URL

### Step 5: Share Your Game

Share the bot link with friends:
- `https://t.me/yourbotname`
- Or the direct Mini App link: `https://t.me/yourbot/snakegame`

---

## 🔧 Configuration for Telegram

### Required Files Structure
```
web/
├── index.html          (Main game file)
├── game.js            (Game logic)
├── styles.css         (Styling)
└── telegram-integration.js  (Telegram SDK)
```

### Important Notes

1. **HTTPS Required**: Telegram Mini Apps require HTTPS. Free hosting services provide this automatically.

2. **Viewport Meta Tag**: Already included in `index.html` for mobile optimization.

3. **Telegram WebApp SDK**: Already integrated in `telegram-integration.js`

4. **Testing**: You can test locally, but some Telegram features only work when deployed.

---

## 📋 Checklist Before Launch

- [ ] Game works locally in browser
- [ ] All files uploaded to hosting service
- [ ] HTTPS URL obtained (not http://)
- [ ] Bot created with BotFather
- [ ] Mini App created and linked to your URL
- [ ] Tested on mobile device
- [ ] Tested on desktop
- [ ] High score saving works (localStorage)

---

## 🎮 Testing Checklist

### Desktop Testing
- [ ] Game starts correctly
- [ ] Arrow keys work
- [ ] WASD keys work
- [ ] Pause works (P key)
- [ ] Settings menu works
- [ ] Sound toggle works

### Mobile Testing
- [ ] Touch controls appear
- [ ] Swipe gestures work
- [ ] Direction buttons work
- [ ] Game fits screen properly
- [ ] No horizontal scrolling
- [ ] Settings accessible

### Telegram Testing
- [ ] Opens in Telegram app
- [ ] Fills screen properly
- [ ] Back button works
- [ ] Haptic feedback works (if enabled)
- [ ] Theme adapts to Telegram theme

---

## 🐛 Troubleshooting

### Game doesn't load
- Check browser console for errors (F12)
- Ensure all files are in same folder
- Check file paths are correct

### Telegram Mini App not working
- Verify URL uses HTTPS
- Check URL is accessible from internet
- Ensure no CORS errors in console
- Try opening URL directly in browser first

### Touch controls not showing
- Check screen width is < 768px
- Verify CSS is loaded correctly
- Check browser supports touch events

### High scores not saving
- Check browser allows localStorage
- Try in incognito/private mode
- Clear browser cache

---

## 📞 Need Help?

1. Check browser console (F12) for errors
2. Test in different browsers
3. Verify all files are uploaded correctly
4. Check Telegram Bot API documentation: https://core.telegram.org/bots/webapps

---

## 🎉 You're Ready!

Once deployed, your game will be accessible:
- On any device (phone, tablet, laptop)
- Through Telegram
- As a standalone web app
- With automatic mobile optimization

**Enjoy your Snake Game! 🐍**

