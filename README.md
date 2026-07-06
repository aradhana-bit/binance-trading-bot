# Binance Futures Testnet Trading Bot

A professional Python CLI application that connects to the Binance Futures Testnet and allows users to place Market and Limit orders.

---

## Features

- Binance Futures Testnet connection
- Environment variable configuration
- Place MARKET orders
- Place LIMIT orders
- BUY / SELL support
- Command-line interface using argparse
- Input validation
- Rich terminal output
- Colored success and error messages
- Retry mechanism
- Professional logging
- Exception handling
- Modular architecture

---

## Project Structure

```text
trading-bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│   ├── config.py
│   ├── exceptions.py
│   ├── utils.py
│   └── cli.py
│
├── logs/
│   └── trading.log
│
├── .env
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
└── main.py
```

---

## Requirements

- Python 3.12+
- Binance Futures Testnet account
- API Key
- API Secret

---

## Installation

Clone the repository.

```bash
git clone <repository-url>
cd trading-bot
```

Create a virtual environment.

```bash
python -m venv venv
```

Activate it.

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies.

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file.

```env
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret
```

---

## Binance Testnet API Keys

1. Visit the Binance Futures Testnet.
2. Sign in.
3. Generate API Key.
4. Enable Futures Trading.
5. Copy API Key and Secret into `.env`.

---

## Usage

### Market Order

```bash
python main.py \
--symbol BTCUSDT \
--side BUY \
--type MARKET \
--quantity 0.001
```

### Limit Order

```bash
python main.py \
--symbol BTCUSDT \
--side SELL \
--type LIMIT \
--quantity 0.001 \
--price 105000
```

---

## Sample Output

```
Order Summary

Symbol : BTCUSDT
Side : BUY
Order Type : MARKET
Quantity : 0.001
Price : MARKET
Status : FILLED
Order ID : 123456789
Executed Qty : 0.001
Average Price : 103250
Timestamp : 2026-07-04 19:25:31

Order placed successfully.
```

---

## Logging

Logs are stored in

```
logs/trading.log
```

Logged events include:

- API Requests
- API Responses
- Validation Errors
- Network Errors
- Authentication Errors
- Unexpected Exceptions

---

## Error Handling

The application gracefully handles:

- Invalid API Keys
- Authentication Errors
- Network Failures
- Binance API Errors
- Invalid User Input
- Connection Timeouts
- Unexpected Exceptions

---

## Future Improvements

- Stop Loss Orders
- Take Profit Orders
- OCO Orders
- WebSocket Support
- Portfolio Dashboard
- Docker Support
- Unit Tests
- CI/CD Pipeline

---

## Author

Python Backend Internship Assignment

Built with Python ❤️