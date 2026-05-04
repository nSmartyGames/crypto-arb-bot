# Git Workflow Guide

Your repository is initialized and ready to push to GitHub!

## Current Status

✅ Git repository initialized  
✅ Initial commit created (13 files, 2840+ lines)  
✅ Branch renamed to `main`  
✅ .gitignore configured (protects .env file)

---

## Push to GitHub (First Time)

### Step 1: Create GitHub Repository

Go to https://github.com/new and create a new repository:
- **Name**: `crypto-arb-bot`
- **Description**: "Telegram-driven cryptocurrency arbitrage bot"
- **Visibility**: **Private** (recommended - keeps your code private)
- **Do NOT initialize** with README (you already have one)

### Step 2: Connect Your Local Repo

After creating the GitHub repo, run these commands on your iMac:

```bash
cd crypto-arb-bot

# Add GitHub as remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/crypto-arb-bot.git

# Push your code to GitHub
git push -u origin main
```

You'll be asked for GitHub credentials:
- **Username**: Your GitHub username
- **Password**: Use a Personal Access Token (not your GitHub password)

### Step 3: Create GitHub Personal Access Token (if needed)

If you don't have a token:
1. Go to https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Give it a name: "crypto-arb-bot"
4. Select scopes: ✅ `repo` (all)
5. Click "Generate token"
6. **Copy the token** (you won't see it again!)
7. Use this as your password when pushing

---

## Daily Git Workflow

### When you make changes:

```bash
# 1. Check what changed
git status

# 2. Stage your changes
git add .
# OR stage specific files:
# git add arb_bot.py

# 3. Commit with a message
git commit -m "Add feature X"

# 4. Push to GitHub
git push origin main
```

### Example commit messages:
```bash
git commit -m "Add auto-execution toggle feature"
git commit -m "Fix MEXC API rate limit handling"
git commit -m "Update marketing landing page"
git commit -m "Add database for trade history"
```

---

## Pulling Latest Code (from another machine)

If you work on multiple devices:

```bash
# Before starting work, pull latest changes
git pull origin main

# Make your changes...

# Then commit and push
git add .
git commit -m "Your message"
git push origin main
```

---

## Working with Branches (Optional)

For bigger features, use branches:

```bash
# Create a new branch for a feature
git checkout -b feature/web-dashboard

# Make changes...
git add .
git commit -m "Build web dashboard"

# Push branch to GitHub
git push origin feature/web-dashboard

# When done, merge back to main:
git checkout main
git merge feature/web-dashboard
git push origin main
```

---

## View Your Code on GitHub

After pushing, visit:
```
https://github.com/YOUR_USERNAME/crypto-arb-bot
```

You'll see:
- All your code
- Commit history
- README.md rendered nicely

---

## Clone on Another Machine

To download your repo on a different computer:

```bash
git clone https://github.com/YOUR_USERNAME/crypto-arb-bot.git
cd crypto-arb-bot
./setup.sh
```

---

## Important Reminders

🔒 **.env is gitignored** - your API keys will NEVER be committed  
📝 **Write clear commit messages** - helps you track changes  
🔄 **Commit often** - small commits are better than big ones  
⬆️ **Push regularly** - backs up your work to GitHub

---

## Common Commands Cheat Sheet

| Command | What it does |
|---------|--------------|
| `git status` | Show what files changed |
| `git add .` | Stage all changes |
| `git add file.py` | Stage specific file |
| `git commit -m "msg"` | Commit staged changes |
| `git push` | Upload commits to GitHub |
| `git pull` | Download latest from GitHub |
| `git log` | Show commit history |
| `git diff` | Show what changed |
| `git checkout file.py` | Undo changes to file |

---

## Troubleshooting

### "Permission denied (publickey)"
**Fix**: Use HTTPS instead of SSH, or set up SSH keys:
```bash
# Use HTTPS (easier)
git remote set-url origin https://github.com/YOUR_USERNAME/crypto-arb-bot.git
```

### "Your branch is behind origin/main"
**Fix**: Pull changes first:
```bash
git pull origin main
```

### "Merge conflict"
**Fix**: Edit conflicted files, then:
```bash
git add .
git commit -m "Resolve merge conflict"
git push
```

### "fatal: not a git repository"
**Fix**: Make sure you're in the project directory:
```bash
cd crypto-arb-bot
```

---

## Next Steps

1. Create GitHub repository
2. Push your code: `git push -u origin main`
3. Start making improvements
4. Commit and push regularly

Your code is backed up and version-controlled! 🎉
