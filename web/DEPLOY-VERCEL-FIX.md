# 🔧 Fix Vercel NOT_FOUND Error

## Problem
Vercel shows `NOT_FOUND` error - can't find your files.

## ✅ Solution

### Option 1: Fix Deployment Settings (Recommended)

1. **Go to Vercel Dashboard**
   - Open your project
   - Click **Settings** → **General**

2. **Check Root Directory**
   - Scroll to **Root Directory**
   - If deploying from GitHub repo root:
     - Set to: `web`
   - If deploying `web` folder directly:
     - Leave empty or set to: `.`

3. **Check Build Settings**
   - Go to **Settings** → **Build & Development Settings**
   - **Framework Preset**: Select **"Other"** or **"Vite"**
   - **Build Command**: (leave empty)
   - **Output Directory**: (leave empty or `.`)
   - **Install Command**: (leave empty)

4. **Redeploy**
   - Go to **Deployments** tab
   - Click **"..."** on latest deployment
   - Click **"Redeploy"**

### Option 2: Deploy Correctly

**If deploying from GitHub:**

1. Make sure your repo structure is:
   ```
   your-repo/
   └── web/
       ├── index.html
       ├── game.js
       ├── styles.css
       └── telegram-integration.js
   ```

2. In Vercel:
   - **Root Directory**: `web`
   - **Framework Preset**: `Other`
   - **Build Command**: (empty)
   - **Output Directory**: (empty)

**If drag & dropping:**

1. Make sure you're dragging the `web` folder contents
2. Or drag the entire `web` folder
3. Vercel should auto-detect it's static

### Option 3: Simple vercel.json (Already Fixed!)

I've updated `vercel.json` to be simpler. Just redeploy!

---

## ✅ Quick Fix Steps:

1. **Go to Vercel Dashboard**
2. **Settings** → **General** → **Root Directory**
3. Set to: `web` (if deploying from repo root)
4. Or leave empty (if deploying web folder directly)
5. **Settings** → **Build & Development Settings**
6. **Framework Preset**: `Other`
7. **Build Command**: (delete everything)
8. **Output Directory**: (delete everything)
9. **Save**
10. **Redeploy**

---

## 📋 What Should Work:

After fix, your URL should show:
- ✅ Game loads
- ✅ No 404 errors
- ✅ All files accessible

---

## 🚀 Test:

1. Open your Vercel URL
2. Should see Snake Game menu
3. Click "Play Game" - should work
4. Then add to Telegram!

---

**The vercel.json is fixed - just update settings and redeploy!** ✅

