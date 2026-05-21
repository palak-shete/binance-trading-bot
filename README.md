# Binance Futures Testnet Trading Bot

## Features

- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- CLI-based interaction
- Logging support
- Error handling
- Binance Futures Testnet integration

## Setup

### Clone Repository

git clone <repo_url>

### Install Dependencies

pip install -r requirements.txt

### Add API Keys

Create a `.env` file:

BINANCE_API_KEY=your_key
BINANCE_API_SECRET=your_secret

## Usage

### MARKET Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### LIMIT Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 120000

## Logs

Logs are stored in:

logs/trading_bot.log

## Assumptions

- Binance Futures Testnet account is active
- Sufficient testnet balance exists