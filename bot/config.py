"""
Configuration module for the Trading Bot.

Loads environment variables and defines application-wide constants.
"""

from pathlib import Path
import importlib
import os

try:
    dotenv = importlib.import_module("dotenv")
    load_dotenv = dotenv.load_dotenv
except ImportError:
    def load_dotenv(path=None):
        """Fallback if dotenv is not installed."""
        pass

# -------------------------------------------------
# Base Directory
# -------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

# -------------------------------------------------
# Load Environment Variables
# -------------------------------------------------

load_dotenv(BASE_DIR / ".env")

# -------------------------------------------------
# Binance Futures Testnet
# -------------------------------------------------

BINANCE_TESTNET_URL = "https://testnet.binancefuture.com"

# -------------------------------------------------
# API Credentials
# -------------------------------------------------

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")

# -------------------------------------------------
# Logging Configuration
# -------------------------------------------------

LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "trading.log"

# -------------------------------------------------
# Request Settings
# -------------------------------------------------

REQUEST_TIMEOUT = 20
MAX_RETRIES = 3
RECV_WINDOW = 5000

# -------------------------------------------------
# Supported Values
# -------------------------------------------------

VALID_ORDER_TYPES = {
    "MARKET",
    "LIMIT",
}

VALID_SIDES = {
    "BUY",
    "SELL",
}

# -------------------------------------------------
# Check API Credentials
# -------------------------------------------------

if not API_KEY or not API_SECRET:
    print(
        "\nWARNING: Binance API credentials not found."
    )
    print("Create a .env file in the project root.")
    print("Example:")
    print("BINANCE_API_KEY=your_api_key")
    print("BINANCE_API_SECRET=your_api_secret\n")