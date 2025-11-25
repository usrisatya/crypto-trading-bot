import random
import datetime
import os

# Ensure log folder exists
if not os.path.exists("logs"):
    os.makedirs("logs")

LOG_FILE = "logs/bot.log"

def log(message):
    with open(LOG_FILE, "a") as f:
        f.write(f"{datetime.datetime.now()} - {message}\n")


# Fake RSI & EMA (for learning/testing)
def get_rsi(symbol):
    return round(random.uniform(20, 80), 2)

def get_ema(symbol):
    return round(random.uniform(25000, 27000), 2)

