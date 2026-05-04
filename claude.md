# Project Context: Crypto Arbitrage Bot

**Last Updated**: 2026-05-04  
**Owner**: Lucky (Romania, iMac + Cursor)  
**Status**: Active Development → Marketing Phase

**⚠️ IMPORTANT**: This is a STANDALONE project, completely separate from the yoga teacher training course subscription tracker (nicolaecatrina.com). Do not mix emails, users, or any data between these two projects.

---

## What This Project Is

A **Telegram-signal-driven cryptocurrency arbitrage bot** that:
1. Monitors a Telegram channel for buy signals (e.g., "BUY BTC/USDT")
2. Fetches real-time prices from MEXC (buy side) and CoinEx (sell side)
3. Calculates spread percentage and potential profit
4. Either alerts the user OR auto-executes trades (toggle-controlled)

**Current use case**: Personal trading tool → transitioning to **SaaS product** ($29/mo subscription)

---

## Technical Architecture

### Core Stack
- **Language**: Python 3.9+
- **Telegram**: `telethon` library for monitoring channels
- **Exchanges**: `ccxt` library (supports MEXC, CoinEx, and 100+ exchanges)
- **Deployment**: Replit (using Replit Secrets for API keys)

### Key Files
```
arb_bot.py          # Main bot logic (300 lines)
.env                # API credentials (NEVER commit this)
requirements.txt    # Python dependencies
claude.md          # This file - project memory
```

### Data Flow
```
Telegram Signal
    ↓
Parse symbol (e.g., BTC/USDT)
    ↓
Fetch MEXC price (buy) + CoinEx price (sell)
    ↓
Calculate spread % and profit $
    ↓
IF spread > MIN_SPREAD_PERCENT (default 2%):
    ├─ AUTO_EXECUTE=False → Show alert in console
    └─ AUTO_EXECUTE=True → Execute trade (buy MEXC, sell CoinEx)
```

---

## Current Features

✅ **Implemented**:
- Telegram signal monitoring (via `telethon`)
- Multi-exchange price fetching (MEXC + CoinEx via `ccxt`)
- Spread calculation with profit estimation
- Auto-execution toggle (`AUTO_EXECUTE` env var)
- Daily loss limit protection (`DAILY_LOSS_LIMIT`)
- Max trade size control (`MAX_TRADE_USD`)
- Clean console output with emoji indicators

⚠️ **Partially Implemented** (simulation only):
- Trade execution (buy/sell orders) - currently prints instead of executing
- Need to uncomment `create_market_buy_order()` and `create_market_sell_order()` calls

❌ **Not Yet Built**:
- Web dashboard for monitoring
- Trade history database/export
- Multiple exchange pairs (currently hardcoded MEXC/CoinEx)
- Telegram bot commands for control
- Email/Discord notifications

---

## Configuration

All settings via `.env` file:

| Variable | Purpose | Default |
|----------|---------|---------|
| `TELEGRAM_API_ID` | From https://my.telegram.org/apps | Required |
| `TELEGRAM_API_HASH` | From https://my.telegram.org/apps | Required |
| `TELEGRAM_PHONE` | Your phone (+1234567890) | Required |
| `TELEGRAM_CHANNEL` | Channel to monitor (@yourchannel) | Required |
| `MEXC_API_KEY` | MEXC exchange API key | Required |
| `MEXC_SECRET` | MEXC exchange secret | Required |
| `COINEX_API_KEY` | CoinEx exchange API key | Required |
| `COINEX_SECRET` | CoinEx exchange secret | Required |
| `AUTO_EXECUTE` | `True` = auto-trade, `False` = alerts only | `False` |
| `MIN_SPREAD_PERCENT` | Minimum spread to trigger | `2.0` |
| `MAX_TRADE_USD` | Max $ per trade | `50` |
| `DAILY_LOSS_LIMIT` | Stop trading after -$X loss | `20` |

---

## Important Context from Conversations

### Separate Projects
Lucky manages TWO distinct projects:
1. **Yoga Teacher Training Tracker** (nicolaecatrina.com) - Course subscription management
2. **Crypto Arbitrage Bot** (this project) - Trading automation

**These projects are COMPLETELY SEPARATE:**
- Different codebases
- Different users/customers
- Different email lists
- Different business models
- Do NOT mix any data between them

### Why MEXC + CoinEx?
- **Originally Binance**: Lucky's first choice, but Binance restricts Romanian users
- **MEXC**: Replaced Binance as the buy-side exchange (better liquidity)
- **CoinEx**: Kept as sell-side exchange (typically higher prices)

### Security Incident
- Lucky accidentally shared API key in chat during early development
- **Learned**: Always use environment variables, never hardcode keys
- **Action taken**: Revoked compromised key immediately

### Related Work
- Lucky also built a **browser-based crypto price comparison chart** using Claude in Chrome MCP
- Fetched BTC/USDT kline data from Asterdex + Binance simultaneously
- Rendered overlay comparison with spread bars
- Interest in auto-refresh + data persistence

### Development Environment
- **Primary**: iMac with Cursor IDE
- **Deployment**: Replit (free tier, using Replit Secrets)
- **Local Testing**: Python venv on macOS

---

## Marketing Strategy (In Progress)

### Phase 1: Proof of Concept ($0-50)
✅ **Twitter Results Thread**: Daily screenshot posts of arbitrage opportunities  
✅ **Reddit Organic Posts**: r/CryptoTechnology, r/algotrading (share journey, not sales)  
⏳ **YouTube Demo Video**: Screen record bot in action (10-15 min)

### Phase 2: Validation ($50-150)
⏳ **Landing Page**: Carrd.co or Namecheap domain ($12/year)  
⏳ **Discord Infiltration**: Join trading communities, be helpful, mention bot naturally  
⏳ **Paid Ads**: Twitter ($50), Reddit ($50) targeting crypto trader keywords

### Phase 3: Scale ($150-300)
⏳ **Affiliate Program**: 30% recurring commission to influencers  
⏳ **Case Study**: "30 Days of Arbitrage: $X Profit, Y Trades"  
⏳ **Telegram Channel**: Free alerts → upgrade to premium for auto-trading

### Pricing Model
- **$29/mo** for bot access (hosted on user's Replit)
- **OR 20% profit share** (more aligned with success)

---

## Next Steps (Priority Order)

1. **Finish Trade Execution** (1 day)
   - Uncomment actual buy/sell order calls in `execute_trade()`
   - Test with $10 trades on testnet/small amounts
   - Add error handling for failed orders

2. **Create Landing Page** (2 days)
   - Use `/marketing/landing-page.html` template
   - Deploy to Netlify/Vercel (free tier)
   - Add waitlist email capture

3. **Launch Twitter Account** (1 day)
   - Post first result screenshot
   - Schedule daily updates (manual for now)

4. **Build SaaS Wrapper** (1 week)
   - User dashboard (view bot status, P&L, settings)
   - Payment integration (Stripe)
   - Multi-user support (separate bot instances)

5. **Add Database** (3 days)
   - SQLite or PostgreSQL
   - Store: trades, P&L history, user settings
   - Export to CSV for tax reporting

---

## Code Patterns to Maintain

### Clean Console Output
```python
print(f"✅ Success message")
print(f"❌ Error message")
print(f"📊 Data display")
print(f"🎯 Signal detected")
print(f"💰 Profit calculation")
```

### Error Handling
Always wrap exchange calls in try/except:
```python
try:
    ticker = exchange.fetch_ticker(symbol)
    return ticker['last']
except Exception as e:
    print(f"❌ Error fetching {symbol}: {e}")
    return None
```

### Environment Variables
Never hardcode credentials:
```python
API_KEY = os.getenv('MEXC_API_KEY')
# NOT: API_KEY = "mx0vgl..."
```

---

## Known Issues & Gotchas

1. **Telegram First-Run**: Requires phone verification code (one-time)
2. **Rate Limits**: MEXC allows ~20 requests/sec, CoinEx ~10 requests/sec
3. **Network Latency**: Prices can change between fetch and execution (slippage)
4. **Symbol Format**: Some exchanges use `BTC/USDT`, others `BTCUSDT` (ccxt normalizes)
5. **Minimum Order Size**: MEXC has $5 minimum, CoinEx has $10 minimum

---

## Resources & Links

- **CCXT Docs**: https://docs.ccxt.com/
- **Telethon Docs**: https://docs.telethon.dev/
- **MEXC API**: https://mexcdevelop.github.io/apidocs/spot_v3_en/
- **CoinEx API**: https://docs.coinex.com/api/v2/
- **Replit Secrets**: https://docs.replit.com/programming-ide/workspace-features/secrets

---

## For Future AI Assistants

When Lucky asks for help on this project:

1. **Check this file first** for current state
2. **Preserve existing patterns** (console emojis, error handling style)
3. **Update this file** when making significant changes
4. **Ask about production deployment** before suggesting code that won't work on Replit
5. **Security first**: Always use env vars, never expose keys

**Common requests**:
- "Add feature X" → Check if it conflicts with SaaS monetization plans
- "Fix bug Y" → Reproduce locally before suggesting, check rate limits
- "Deploy to Z" → Verify platform supports Python 3.9+ and ccxt library

---

## Business Context

Lucky is exploring **digital product niches for 2026** with limited budget:
- **$200 budget** for micro-SaaS tools
- **$500 budget** for crypto space investment

This bot straddles both:
- **Product**: Sell bot access as SaaS ($29/mo)
- **Investment**: Use bot for personal trading (keep edge private)

**Decision pending**: Open-source the "lite" version (alerts only) to build trust, keep premium (auto-execution) paid.

---

**End of Context File**  
*Update this file whenever project direction or architecture changes significantly.*
