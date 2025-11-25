import argparse
import time
import requests
import os
from dotenv import load_dotenv
from utils import get_rsi, get_ema, log

load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
BASE_URL = "https://api.binance.com"

# -------------------- BASIC FUNCTIONS --------------------

def get_balance():
    """Mock balance (replace with real API if needed)"""
    log("Checking balance...")
    # Example static balance for demo
    return {"USDT": 1000, "BTC": 0.01}


def get_positions(symbol):
    """Mock positions"""
    log(f"Checking positions for {symbol}...")
    return {symbol: "No open positions"}


def get_price(symbol):
    """Get current price of a symbol"""
    url = f"{BASE_URL}/api/v3/ticker/price?symbol={symbol}"
    response = requests.get(url)
    data = response.json()
    return float(data["price"])


def place_order(symbol, side, qty):
    """Mock order placement"""
    price = get_price(symbol)
    log(f"{side} order placed: {qty} {symbol} at {price}")
    return {
        "symbol": symbol,
        "side": side,
        "qty": qty,
        "price": price,
        "status": "FILLED"
    }


# -------------------- AUTO TRADING --------------------

def auto_trade(symbol, qty):
    log(f"AUTO TRADING STARTED for {symbol} with quantity {qty}...")

    while True:
        try:
            price = get_price(symbol)
            rsi = get_rsi(symbol)
            ema = get_ema(symbol)

            print("\n------------------------")
            print(f"Symbol: {symbol}")
            print(f"Price : {price}")
            print(f"RSI   : {rsi}")
            print(f"EMA   : {ema}")

            # Trading logic
            if rsi < 30 and price > ema:
                print("✅ BUY signal")
                place_order(symbol, "BUY", qty)

            elif rsi > 70 and price < ema:
                print("❌ SELL signal")
                place_order(symbol, "SELL", qty)

            else:
                print("⏸ No trade condition met")

            time.sleep(15)  # 15 seconds delay

        except Exception as e:
            log(f"ERROR: {str(e)}")
            print("Error:", e)
            time.sleep(10)


# -------------------- CLI --------------------

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--symbol", default="BTCUSDT")   # ✅ NOT REQUIRED
    parser.add_argument("--qty", type=float, help="Trade quantity")
    parser.add_argument("--balance", action="store_true")
    parser.add_argument("--positions", action="store_true")
    parser.add_argument("--auto", action="store_true")

    args = parser.parse_args()

    # ✅ SAFETY CHECK
    if args.auto and not args.qty:
        print("ERROR: --qty is required for auto trading")
        return

    if args.balance:
        balance = get_balance()
        print("\n💰 BALANCE")
        for k, v in balance.items():
            print(f"{k}: {v}")

    elif args.positions:
        pos = get_positions(args.symbol)
        print("\n📊 POSITIONS")
        print(pos)

    elif args.auto:
        auto_trade(args.symbol, args.qty)

    else:
        print("\nNo option selected.\nUse one of:")
        print("--balance")
        print("--positions")
        print("--auto --qty <amount>")


if __name__ == "__main__":
    main()
