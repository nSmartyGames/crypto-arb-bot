# Setup Guide: Continue on Your Desktop

This guide helps you transfer the project from this conversation to your iMac and continue development.

## Prerequisites

- macOS (your iMac)
- Python 3.9 or higher
- Git installed
- GitHub account
- Cursor IDE (already installed)

---

## Step 1: Create GitHub Repository

### Option A: Via GitHub Website

1. Go to https://github.com/new
2. Repository name: `crypto-arb-bot`
3. Description: "Telegram-driven cryptocurrency arbitrage bot"
4. Visibility: **Private** (recommended - keeps API keys safe)
5. ✅ Add README (already included in project)
6. Click "Create repository"

### Option B: Via GitHub CLI (if installed)

```bash
gh repo create crypto-arb-bot --private --description "Crypto arbitrage bot"
```

---

## Step 2: Download Files from This Conversation

1. I'll package all files into `/mnt/user-data/outputs/`
2. Download the files from the chat interface
3. Extract to a temporary location on your iMac

---

## Step 3: Initialize Git Repository

Open Terminal on your iMac:

```bash
# Navigate to the extracted project folder
cd /path/to/crypto-arb-bot

# Initialize git
git init

# Add all files
git add .

# Make first commit
git commit -m "Initial commit: Core bot functionality + marketing materials"

# Connect to your GitHub repo (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/crypto-arb-bot.git

# Push to GitHub
git branch -M main
git push -u origin main
```

---

## Step 4: Set Up Python Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

Expected output:
```
Successfully installed ccxt-4.2.25 telethon-1.34.0 python-dotenv-1.0.0 cryptography-41.0.7
```

---

## Step 5: Configure Environment Variables

```bash
# Copy the example file
cp .env.example .env

# Open in your preferred editor
nano .env
# OR
code .env  # Opens in Cursor
```

Fill in your actual credentials:

```env
# Get from https://my.telegram.org/apps
TELEGRAM_API_ID=12345678
TELEGRAM_API_HASH=abcdef1234567890abcdef1234567890
TELEGRAM_PHONE=+40712345678  # Your Romanian number
TELEGRAM_CHANNEL=@your_signal_channel

# Get from https://www.mexc.com/user/openapi
MEXC_API_KEY=your_actual_key
MEXC_SECRET=your_actual_secret

# Get from https://www.coinex.com/account/api
COINEX_API_KEY=your_actual_key
COINEX_SECRET=your_actual_secret

# Bot settings (safe defaults)
AUTO_EXECUTE=False
MIN_SPREAD_PERCENT=2.0
MAX_TRADE_USD=50
DAILY_LOSS_LIMIT=20
```

**IMPORTANT**: Never commit the `.env` file. It's already in `.gitignore`.

---

## Step 6: Get Telegram API Credentials

1. Go to https://my.telegram.org/apps
2. Log in with your phone number
3. Click "API development tools"
4. Fill in:
   - App title: "Crypto Arb Bot"
   - Short name: "arb_bot"
   - Platform: Desktop
5. Copy `api_id` and `api_hash` to your `.env` file

---

## Step 7: Get Exchange API Keys

### MEXC:
1. Go to https://www.mexc.com/user/openapi
2. Create new API key
3. **Permissions**: Enable "Spot Trading" only (NO withdrawals)
4. **IP Restriction**: Add your home IP for extra security
5. Copy API Key and Secret to `.env`

### CoinEx:
1. Go to https://www.coinex.com/account/api
2. Create API key
3. **Permissions**: Enable "Trade" only (NO withdrawals)
4. Copy API Key and Secret to `.env`

---

## Step 8: First Run (Test Mode)

```bash
# Make sure you're in the project directory
cd crypto-arb-bot

# Activate virtual environment
source venv/bin/activate

# Run the bot
python arb_bot.py
```

**First time only**: Telegram will send a verification code to your phone. Enter it when prompted.

Expected output:
```
✅ Connected to Telegram as +40712345678
👀 Monitoring channel: @cryptosignals
⚙️  Auto-execute: False
⚙️  Min spread: 2.0%
⚙️  Max trade: $50

==================================================

🤖 Bot is running... Press Ctrl+C to stop
```

---

## Step 9: Test the Bot

1. Have the bot running
2. Post a test message in your Telegram channel (or wait for a real signal)
3. Watch the console for:
   - Signal detection
   - Price fetching
   - Spread calculation
   - Opportunity alerts

Example test message in Telegram:
```
BUY BTC/USDT - Testing my bot
```

---

## Step 10: Open in Cursor IDE

```bash
# Open the entire project in Cursor
cursor .
```

Now you can:
- Edit `arb_bot.py` with AI assistance
- Use Cursor's chat to ask questions about the code
- Reference `claude.md` for project context

---

## Development Workflow

### Daily Git Routine

```bash
# Before starting work
git pull origin main

# After making changes
git add .
git commit -m "Descriptive message about what you changed"
git push origin main
```

### Testing Changes

```bash
# Always test with AUTO_EXECUTE=False first
python arb_bot.py

# Watch console output
# Verify signals are detected correctly
# Check spread calculations
```

### Making Improvements

1. Open `claude.md` in Cursor
2. Use Cursor's AI chat with context from claude.md
3. Ask: "Based on claude.md, help me add feature X"
4. Implement changes
5. Test locally
6. Commit to Git

---

## Project Structure Overview

```
crypto-arb-bot/
├── arb_bot.py              # Main bot (this is where you'll spend most time)
├── requirements.txt        # Python dependencies
├── .env                    # Your secrets (NEVER commit this)
├── .env.example            # Template for .env
├── .gitignore              # Files to exclude from git
├── README.md               # Project documentation
├── claude.md               # AI assistant context (update this as project evolves)
└── marketing/              # Marketing materials
    ├── landing-page.html   # Ready-to-deploy landing page
    ├── twitter-threads.md  # Social media content
    └── email-templates.md  # Email nurture sequence
```

---

## Next Steps After Setup

### Immediate (This Week):

1. ✅ Test bot with AUTO_EXECUTE=False
2. ✅ Join 3-5 crypto signal Telegram channels
3. ✅ Run bot for 3 days, observe spreads
4. ✅ Make first manual trade based on bot alert

### Short-term (Next 2 Weeks):

1. Deploy landing page (use Netlify: drag & drop `marketing/landing-page.html`)
2. Create Twitter account, post first result screenshot
3. Enable AUTO_EXECUTE=True with $10 max trade size
4. Track results in a spreadsheet

### Medium-term (Month 1):

1. Add database for trade history (SQLite)
2. Build web dashboard (React + Flask)
3. Launch on ProductHunt
4. Get first 10 paying customers

---

## Troubleshooting

### "ModuleNotFoundError: No module named 'ccxt'"
**Fix**: Activate virtual environment first: `source venv/bin/activate`

### "Telegram authorization failed"
**Fix**: Delete `session_name.session` file and run again. Enter verification code when prompted.

### "Exchange API error: Invalid signature"
**Fix**: Check that API keys in `.env` are correct. No extra spaces or quotes.

### "No signals detected"
**Fix**: 
- Verify TELEGRAM_CHANNEL in .env matches your channel (@username format)
- Check channel actually posts buy signals
- Try a test message yourself

### Bot crashes with "Rate limit exceeded"
**Fix**: 
- MEXC: Max 20 requests/second
- CoinEx: Max 10 requests/second
- Add delay: `time.sleep(0.1)` between API calls

---

## Security Reminders

🔒 **NEVER commit `.env` file**  
🔒 **NEVER share API keys in screenshots**  
🔒 **Always restrict API to "NO withdrawals"**  
🔒 **Use IP restrictions on exchange APIs**  
🔒 **Revoke old keys if you suspect compromise**

---

## Getting Help

### In Cursor IDE:
1. Select `claude.md`
2. Open Cursor chat
3. Ask: "Based on the project context in claude.md, help me with X"

### In This Project:
- Check `README.md` for general documentation
- Check `claude.md` for AI assistant context
- GitHub Issues (once repo is created)

### Community:
- Reddit: r/algotrading
- Discord: (create your own for users)
- Twitter: @CryptoArbBot (once you create it)

---

## Deployment Options (Future)

### Option 1: Replit (Easiest)
- Import GitHub repo
- Add Secrets (environment variables)
- Click "Run"
- Free tier works fine

### Option 2: DigitalOcean Droplet
- $5/month
- More control
- Better uptime
- Setup: https://docs.digitalocean.com/products/droplets/

### Option 3: Heroku
- Easy deployment
- `git push heroku main`
- Free tier available

---

## Success Metrics to Track

**Week 1:**
- [ ] Bot successfully detects signals
- [ ] Spread calculations are accurate
- [ ] At least 5 profitable opportunities identified

**Week 2:**
- [ ] First manual trade executed
- [ ] Landing page live
- [ ] Twitter account created

**Month 1:**
- [ ] Auto-execution tested and working
- [ ] 10+ successful trades
- [ ] First paying customer

**Month 3:**
- [ ] 50+ customers
- [ ] $1,450 MRR ($29 × 50)
- [ ] Break-even on marketing spend

---

**You're all set!** 🚀

Download the files, follow these steps, and you'll be up and running on your iMac in under 30 minutes.

Questions? Update `claude.md` with your specific setup details and ask Cursor's AI for help.
