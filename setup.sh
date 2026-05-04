#!/bin/bash

# Crypto Arbitrage Bot - Quick Start Script
# Run this after cloning the repository

echo "🤖 Crypto Arbitrage Bot - Setup"
echo "================================"
echo ""

# Check Python version
echo "📋 Checking Python version..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo "✅ Found: $PYTHON_VERSION"
else
    echo "❌ Python 3 not found. Please install Python 3.9 or higher."
    exit 1
fi

# Create virtual environment
echo ""
echo "📦 Creating virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✅ Virtual environment created"
else
    echo "⚠️  Virtual environment already exists"
fi

# Activate virtual environment
echo ""
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo ""
echo "📥 Installing dependencies..."
pip install -q --upgrade pip
pip install -q -r requirements.txt
echo "✅ Dependencies installed"

# Create .env file if it doesn't exist
echo ""
if [ ! -f ".env" ]; then
    echo "📝 Creating .env file from template..."
    cp .env.example .env
    echo "✅ .env file created"
    echo ""
    echo "⚠️  IMPORTANT: Edit .env file with your API credentials before running the bot!"
    echo ""
    echo "You need to add:"
    echo "  - Telegram API credentials (from https://my.telegram.org/apps)"
    echo "  - MEXC API keys (from https://www.mexc.com/user/openapi)"
    echo "  - CoinEx API keys (from https://www.coinex.com/account/api)"
    echo ""
else
    echo "✅ .env file already exists"
fi

# Summary
echo ""
echo "================================"
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Edit .env file with your API credentials"
echo "2. Run: source venv/bin/activate"
echo "3. Run: python arb_bot.py"
echo ""
echo "For detailed instructions, see SETUP.md"
echo "================================"
