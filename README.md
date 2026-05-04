# Crypto Arbitrage Bot

Automated cryptocurrency arbitrage bot that monitors Telegram channels for buy signals and calculates profit opportunities between MEXC and CoinEx exchanges.

## Features

- 📨 **Telegram Signal Monitoring** - Automatically detects buy signals from channels
- 📊 **Real-time Spread Calculation** - Compares prices between MEXC (buy) and CoinEx (sell)
- 💰 **Profit Tracking** - Calculates potential and actual P&L
- ⚡ **Auto-execution Toggle** - Manual approval or fully automated trading
- 🛡️ **Risk Management** - Daily loss limits and max trade size controls
- 📈 **Console Dashboard** - Clean output showing opportunities and results

## Quick Start

### 1. Clone Repository

```bash
git clone <your-repo-url>
cd crypto-arb-bot
```

### 2. Install Dependencies

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure Environment

```bash
cp .env.example .env
```

Edit `.env` with your credentials:

```env
# Get from https://my.telegram.org/apps
TELEGRAM_API_ID=12345678
TELEGRAM_API_HASH=abcdef1234567890abcdef1234567890
TELEGRAM_PHONE=+1234567890
TELEGRAM_CHANNEL=@yourchannel

# MEXC API keys from https://www.mexc.com/user/openapi
MEXC_API_KEY=mx0vgl...
MEXC_SECRET=abc123...

# CoinEx API keys from https://www.coinex.com/account/api
COINEX_API_KEY=your_key
COINEX_SECRET=your_secret

# Bot settings
AUTO_EXECUTE=False  # Start with False for safety
MIN_SPREAD_PERCENT=2.0
MAX_TRADE_USD=50
DAILY_LOSS_LIMIT=20
```

### 4. Run the Bot

```bash
python arb_bot.py
```

First run will ask for Telegram verification code sent to your phone.

## How It Works

```
Telegram Signal → Parse Symbol → Fetch Prices → Calculate Spread → Alert/Execute
```

1. **Monitor**: Bot listens to your configured Telegram channel
2. **Detect**: Identifies buy signals (e.g., "BUY BTC/USDT")
3. **Fetch**: Gets current prices from MEXC and CoinEx
4. **Calculate**: Computes spread percentage and potential profit
5. **Decision**: 
   - If `AUTO_EXECUTE=False`: Shows alert, waits for manual action
   - If `AUTO_EXECUTE=True`: Executes trade if spread > minimum

## Configuration Options

| Variable | Description | Default |
|----------|-------------|---------|
| `AUTO_EXECUTE` | Enable automatic trade execution | `False` |
| `MIN_SPREAD_PERCENT` | Minimum spread to trigger alert/trade | `2.0` |
| `MAX_TRADE_USD` | Maximum USD per trade | `50` |
| `DAILY_LOSS_LIMIT` | Stop trading after this daily loss | `20` |

## Safety Features

- ✅ Daily loss limit stops trading automatically
- ✅ Max trade size prevents large losses
- ✅ Manual approval mode for testing
- ✅ Dry-run simulation before real execution
- ✅ Clear console logging of all actions

## Output Example

```
✅ Connected to Telegram as +1234567890
👀 Monitoring channel: @cryptosignals
⚙️  Auto-execute: False
⚙️  Min spread: 2.0%
⚙️  Max trade: $50

==================================================

📨 [2026-05-04 10:30:15] New message received:
📝 🚨 BUY BTC/USDT - Entry: $65,000...
🎯 Buy signal detected: BTC/USDT

🔍 Checking BTC/USDT...
📊 MEXC: $64,980.00 | CoinEx: $66,789.00
📈 Spread: 2.78%
💰 Potential Profit: $1.39

🚨 ARBITRAGE OPPORTUNITY DETECTED!
Symbol: BTC/USDT
Spread: 2.78%
Profit: $1.39
⚠️  Auto-execution disabled - Manual approval required
```

## Roadmap

- [ ] Multi-exchange support (Binance, KuCoin, etc.)
- [ ] Web dashboard for monitoring
- [ ] Telegram bot commands for control
- [ ] Trade history export (CSV)
- [ ] Advanced signal parsing (TA indicators)
- [ ] Webhook notifications (Discord, Email)

## Project Structure

```
crypto-arb-bot/
├── arb_bot.py          # Main bot logic
├── requirements.txt    # Python dependencies
├── .env.example        # Environment template
├── .env               # Your credentials (gitignored)
├── README.md          # This file
├── marketing/         # Marketing materials
│   ├── landing-page.html
│   ├── twitter-threads.md
│   └── email-templates.md
└── claude.md          # Project context for AI assistants
```

## Security Notes

⚠️ **NEVER commit `.env` file to git** - it contains your API keys  
⚠️ **Start with small amounts** - Test with minimum trade sizes first  
⚠️ **Use API restrictions** - Limit withdrawal permissions on exchange APIs  
⚠️ **Revoke compromised keys immediately** - If you accidentally expose them

## Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

MIT License - see LICENSE file for details

## Support

- 📧 Email: your-email@example.com
- 💬 Telegram: @yourusername
- 🐛 Issues: [GitHub Issues](your-repo-url/issues)

## Disclaimer

This bot is for educational purposes. Cryptocurrency trading involves substantial risk. Use at your own risk. The authors are not responsible for any financial losses.
