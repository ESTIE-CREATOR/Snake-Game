# 🚀 Step-by-Step Deployment Guide

## Quick Deployment (Choose ONE Method)

---

## Method 1: Netlify (Easiest - 5 Minutes) ⭐ RECOMMENDED

### Step 1: Prepare Files
1. Go to your `web` folder
2. Make sure these files are ready:
   - `index.html`
   - `game.js`
   - `styles.css`
   - `telegram-integration.js`

### Step 2: Deploy to Netlify
1. Go to **https://www.netlify.com**
2. Click **"Sign up"** (use GitHub, Google, or Email - FREE)
3. Once logged in, click **"Add new site"** → **"Deploy manually"**
4. Drag and drop your entire `web` folder into the box
5. Wait for upload (about 10 seconds)
6. **Copy your URL** - it will look like: `https://random-name-12345.netlify.app`

### Step 3: Create Telegram Bot
1. Open Telegram app
2. Search for **@BotFather**
3. Send: `/newbot`
4. Follow instructions:
   - Bot name: `Snake Game Bot` (or any name)
   - Bot username: `your_snake_game_bot` (must end with `bot`, must be unique)
5. **Save your Bot Token** (looks like: `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`)

### Step 4: Create Mini App
1. Still in @BotFather, send: `/newapp`
2. Select your bot from the list
3. Fill in the details:
   - **Title**: `Snake Game`
   - **Short name**: `snakegame` (lowercase, no spaces, must be unique)
   - **Description**: `Classic Snake Game - Play on any device!`
   - **Photo**: (Optional - upload a game icon)
   - **Web App URL**: Paste your Netlify URL from Step 2
   - **GIF**: (Optional - skip)
   - **Short name**: Same as above
4. BotFather will give you a link like: `https://t.me/your_bot/snakegame`

### Step 5: Test!
1. Click the link BotFather gave you
2. Your game should open in Telegram!
3. Share with friends: `https://t.me/your_bot_name`

**✅ DONE! Your game is live!**

---

## Method 2: GitHub Pages (Free - 10 Minutes)

### Step 1: Create GitHub Account
1. Go to **https://github.com**
2. Sign up for free account

### Step 2: Create Repository
1. Click **"New repository"** (green button)
2. Repository name: `snake-game` (or any name)
3. Make it **Public** (required for free Pages)
4. Click **"Create repository"**

### Step 3: Upload Files
1. Click **"uploading an existing file"**
2. Drag and drop all files from your `web` folder:
   - `index.html`
   - `game.js`
   - `styles.css`
   - `telegram-integration.js`
3. Scroll down, click **"Commit changes"**

### Step 4: Enable GitHub Pages
1. Go to your repository
2. Click **Settings** (top menu)
3. Scroll to **Pages** (left sidebar)
4. Under **Source**, select **"main"** branch
5. Select **"/ (root)"** folder
6. Click **Save**
7. Wait 1-2 minutes
8. Your URL will be: `https://yourusername.github.io/snake-game`

### Step 5: Create Telegram Bot & Mini App
Follow **Step 3 & 4** from Method 1 above, but use your GitHub Pages URL instead.

**✅ DONE!**

---

## Method 3: Vercel (Free - 5 Minutes)

### Step 1: Deploy
1. Go to **https://vercel.com**
2. Sign up (use GitHub - easiest)
3. Click **"Add New Project"**
4. Click **"Browse"** and select your `web` folder
5. Click **"Deploy"**
6. Wait 30 seconds
7. Get your URL: `https://your-project.vercel.app`

### Step 2: Create Telegram Bot & Mini App
Follow **Step 3 & 4** from Method 1 above, but use your Vercel URL.

**✅ DONE!**

---

## 📱 Adding Menu Button (Optional)

To add a button in your bot:

1. In @BotFather, send: `/mybots`
2. Select your bot
3. Choose **"Edit Bot"**
4. Choose **"Edit Menu Button"**
5. Button text: `🎮 Play Snake Game`
6. URL: Your Mini App URL (from Step 4 above)

Now users can click the button in your bot to play!

---

## 🔧 Troubleshooting

### Game doesn't load?
- ✅ Check URL uses **HTTPS** (not HTTP)
- ✅ Open URL directly in browser first to test
- ✅ Check browser console (F12) for errors
- ✅ Make sure all 4 files are uploaded

### Telegram Mini App not working?
- ✅ URL must be **HTTPS**
- ✅ URL must be **accessible** (try opening in browser)
- ✅ Check Telegram app is updated
- ✅ Try clearing Telegram cache

### Bot not responding?
- ✅ Make sure you're using @BotFather (not your bot)
- ✅ Check you have the correct bot token
- ✅ Bot must be created before Mini App

---

## ✅ Final Checklist

Before sharing:
- [ ] Game works when opening URL directly in browser
- [ ] Game opens in Telegram Mini App
- [ ] Swipe controls work on mobile
- [ ] Settings menu works
- [ ] High score saves
- [ ] No console errors (F12)

---

## 🎉 You're Live!

Share your bot: `https://t.me/your_bot_name`

**Congratulations! Your Snake Game is now live on Telegram! 🐍🎮**

