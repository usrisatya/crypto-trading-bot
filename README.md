# Simplified Trading Bot (Binance Futures Testnet)

## What this does
- Places MARKET, LIMIT and STOP-LIMIT (stop) orders on Binance Futures Testnet (USDT-M).
- CLI program (src/bot.py) that logs requests and responses to logs/bot.log.

## Setup
1. Create Python venv and install:
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

markdown
Copy code
2. Copy `.env.example` to `.env` and fill `BINANCE_API_KEY` / `BINANCE_API_SECRET` from Binance Futures Testnet.
- Testnet: https://testnet.binancefuture.com -> create account / API keys
3. Run CLI examples below.

## Examples
- Place MARKET buy:
python src/bot.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.001

diff
Copy code
- Place LIMIT sell (price required):
python src/bot.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.001 --price 45000

- Place STOP-LIMIT (stop + price):


python src/bot.py --symbol BTCUSDT --side SELL --type STOP --qty 0.001 --stop-price 45000 --price 44950


## Logs
Check `logs/bot.log` for detailed request/response logs.

## Notes & Safety
- This talks to the **Testnet** base URL by default. Do not use real account keys with the testnet base URL.
- Always double-check symbol precision and allowed quantities on Binance; t