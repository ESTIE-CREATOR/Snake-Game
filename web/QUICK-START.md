# ⚡ QUICK START GUIDE

## 🎮 View Your Game RIGHT NOW

### Method 1: Direct File (Easiest)
1. Go to the `web` folder
2. **Double-click `index.html`**
3. Game opens in your browser! 🎉

### Method 2: Local Server (Recommended)
1. Go to the `web` folder
2. **Double-click `start-local.bat`** (Windows) or `start-local.sh` (Mac/Linux)
3. Open browser to: **http://localhost:8000**

### Method 3: Manual Server
Open terminal in `web` folder and run:
```bash
python -m http.server 8000
```
Then visit: **http://localhost:8000**

---

## 📱 Deploy to Telegram (5 Steps)

### Step 1: Host Online (Choose ONE)

**Option A - GitHub Pages (Free)**
1. Go to https://github.com → Create account
2. Create new repository (make it public)
3. Upload all files from `web` folder
4. Settings → Pages → Select branch → Save
5. Get URL: `https://yourname.github.io/repo-name`

**Option B - Netlify (Easiest)**
1. Go to https://netlify.com → Sign up free
2. Drag & drop `web` folder
3. Get instant URL: `https://your-game.netlify.app`

### Step 2: Create Telegram Bot
1. Open Telegram → Search **@BotFather**
2. Send: `/newbot`
3. Follow instructions → Get **Bot Token**

### Step 3: Create Mini App
1. In BotFather, send: `/newapp`
2. Select your bot
3. Fill in:
   - **Title**: Snake Game
   - **Short name**: snakegame
   - **Web App URL**: Your URL from Step 1
4. Get link: `https://t.me/yourbot/snakegame`

### Step 4: Test
Click the link BotFather gave you!

### Step 5: Share
Share your bot: `https://t.me/yourbotname`

---

## ✅ That's It!

Your game is now:
- ✅ Playable locally
- ✅ Ready for Telegram
- ✅ Works on all devices

**Need more details?** See `DEPLOYMENT.md` for full guide!

---

## 🎯 Quick Test Checklist

- [ ] Game opens in browser
- [ ] Can move snake (arrow keys or swipe)
- [ ] Can pause game
- [ ] Settings menu works
- [ ] Sound toggle works
- [ ] High score saves

---

**Happy Gaming! 🐍**

