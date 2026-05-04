"""
Crypto Arbitrage Bot - Telegram Signal Monitoring
Monitors Telegram channel for buy signals and calculates arbitrage opportunities
between MEXC and CoinEx exchanges.
"""

import asyncio
import ccxt
from telethon import TelegramClient, events
from datetime import datetime
import os
from typing import Dict, Optional

# Configuration from environment variables
API_ID = os.getenv('TELEGRAM_API_ID')
API_HASH = os.getenv('TELEGRAM_API_HASH')
PHONE = os.getenv('TELEGRAM_PHONE')
CHANNEL_USERNAME = os.getenv('TELEGRAM_CHANNEL')  # e.g., '@yourchannel'

# Exchange API credentials
MEXC_API_KEY = os.getenv('MEXC_API_KEY')
MEXC_SECRET = os.getenv('MEXC_SECRET')
COINEX_API_KEY = os.getenv('COINEX_API_KEY')
COINEX_SECRET = os.getenv('COINEX_SECRET')

# Bot settings
AUTO_EXECUTE = os.getenv('AUTO_EXECUTE', 'False').lower() == 'true'
MIN_SPREAD_PERCENT = float(os.getenv('MIN_SPREAD_PERCENT', '2.0'))
MAX_TRADE_USD = float(os.getenv('MAX_TRADE_USD', '50'))
DAILY_LOSS_LIMIT = float(os.getenv('DAILY_LOSS_LIMIT', '20'))


class ArbitrageBot:
    def __init__(self):
        self.client = TelegramClient('session_name', API_ID, API_HASH)
        
        # Initialize exchanges
        self.mexc = ccxt.mexc({
            'apiKey': MEXC_API_KEY,
            'secret': MEXC_SECRET,
        })
        
        self.coinex = ccxt.coinex({
            'apiKey': COINEX_API_KEY,
            'secret': COINEX_SECRET,
        })
        
        self.daily_pnl = 0.0
        self.trade_count = 0
        
    async def get_price(self, exchange: ccxt.Exchange, symbol: str) -> Optional[float]:
        """Fetch current price from exchange"""
        try:
            ticker = exchange.fetch_ticker(symbol)
            return ticker['last']
        except Exception as e:
            print(f"❌ Error fetching {symbol} from {exchange.id}: {e}")
            return None
    
    def calculate_spread(self, buy_price: float, sell_price: float) -> Dict:
        """Calculate arbitrage spread and potential profit"""
        spread_percent = ((sell_price - buy_price) / buy_price) * 100
        
        # Calculate profit for MAX_TRADE_USD
        buy_amount = MAX_TRADE_USD / buy_price
        revenue = buy_amount * sell_price
        profit = revenue - MAX_TRADE_USD
        
        return {
            'spread_percent': spread_percent,
            'profit_usd': profit,
            'buy_price': buy_price,
            'sell_price': sell_price,
            'amount': buy_amount
        }
    
    async def check_arbitrage(self, symbol: str):
        """Check for arbitrage opportunity between MEXC and CoinEx"""
        print(f"\n🔍 Checking {symbol}...")
        
        # Fetch prices
        mexc_price = await self.get_price(self.mexc, symbol)
        coinex_price = await self.get_price(self.coinex, symbol)
        
        if not mexc_price or not coinex_price:
            return
        
        # Calculate spread (buy MEXC, sell CoinEx)
        spread = self.calculate_spread(mexc_price, coinex_price)
        
        print(f"📊 MEXC: ${mexc_price:.4f} | CoinEx: ${coinex_price:.4f}")
        print(f"📈 Spread: {spread['spread_percent']:.2f}%")
        print(f"💰 Potential Profit: ${spread['profit_usd']:.2f}")
        
        # Check if opportunity meets criteria
        if spread['spread_percent'] >= MIN_SPREAD_PERCENT:
            await self.handle_opportunity(symbol, spread)
        else:
            print(f"⏸️  Spread too low (minimum: {MIN_SPREAD_PERCENT}%)")
    
    async def handle_opportunity(self, symbol: str, spread: Dict):
        """Handle arbitrage opportunity - alert or execute"""
        print(f"\n🚨 ARBITRAGE OPPORTUNITY DETECTED!")
        print(f"Symbol: {symbol}")
        print(f"Spread: {spread['spread_percent']:.2f}%")
        print(f"Profit: ${spread['profit_usd']:.2f}")
        
        if AUTO_EXECUTE and self.daily_pnl > -DAILY_LOSS_LIMIT:
            await self.execute_trade(symbol, spread)
        else:
            if not AUTO_EXECUTE:
                print(f"⚠️  Auto-execution disabled - Manual approval required")
            else:
                print(f"⚠️  Daily loss limit reached (${self.daily_pnl:.2f})")
    
    async def execute_trade(self, symbol: str, spread: Dict):
        """Execute arbitrage trade (buy MEXC, sell CoinEx)"""
        try:
            print(f"\n⚡ EXECUTING TRADE...")
            
            # TODO: Implement actual trade execution
            # 1. Place market buy order on MEXC
            # buy_order = self.mexc.create_market_buy_order(symbol, spread['amount'])
            
            # 2. Place market sell order on CoinEx
            # sell_order = self.coinex.create_market_sell_order(symbol, spread['amount'])
            
            # For now, just simulate
            print(f"✅ BUY {spread['amount']:.6f} on MEXC @ ${spread['buy_price']:.4f}")
            print(f"✅ SELL {spread['amount']:.6f} on CoinEx @ ${spread['sell_price']:.4f}")
            
            self.daily_pnl += spread['profit_usd']
            self.trade_count += 1
            
            print(f"📊 Trade #{self.trade_count} | Daily P&L: ${self.daily_pnl:.2f}")
            
        except Exception as e:
            print(f"❌ Trade execution failed: {e}")
    
    async def parse_signal(self, message_text: str) -> Optional[str]:
        """Parse Telegram message for buy signal and extract symbol"""
        # Example: "BUY BTC/USDT" or "Signal: ETH/USDT"
        message_upper = message_text.upper()
        
        # Look for common patterns
        if 'BUY' in message_upper or 'SIGNAL' in message_upper:
            # Extract symbol (e.g., BTC/USDT, ETH/USDT)
            words = message_text.split()
            for word in words:
                if '/' in word and 'USDT' in word.upper():
                    return word.upper()
        
        return None
    
    async def start(self):
        """Start the bot and monitor Telegram channel"""
        await self.client.start(phone=PHONE)
        print(f"✅ Connected to Telegram as {PHONE}")
        print(f"👀 Monitoring channel: {CHANNEL_USERNAME}")
        print(f"⚙️  Auto-execute: {AUTO_EXECUTE}")
        print(f"⚙️  Min spread: {MIN_SPREAD_PERCENT}%")
        print(f"⚙️  Max trade: ${MAX_TRADE_USD}")
        print(f"\n{'='*50}\n")
        
        @self.client.on(events.NewMessage(chats=CHANNEL_USERNAME))
        async def handler(event):
            message = event.message.message
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
            print(f"\n📨 [{timestamp}] New message received:")
            print(f"📝 {message[:100]}...")
            
            symbol = await self.parse_signal(message)
            
            if symbol:
                print(f"🎯 Buy signal detected: {symbol}")
                await self.check_arbitrage(symbol)
            else:
                print(f"⏭️  No buy signal found")
        
        print("🤖 Bot is running... Press Ctrl+C to stop\n")
        await self.client.run_until_disconnected()


async def main():
    """Main entry point"""
    # Check required environment variables
    required_vars = ['TELEGRAM_API_ID', 'TELEGRAM_API_HASH', 'TELEGRAM_PHONE', 'TELEGRAM_CHANNEL']
    missing = [var for var in required_vars if not os.getenv(var)]
    
    if missing:
        print(f"❌ Missing required environment variables: {', '.join(missing)}")
        print(f"💡 Copy .env.example to .env and fill in your credentials")
        return
    
    bot = ArbitrageBot()
    await bot.start()


if __name__ == '__main__':
    asyncio.run(main())
