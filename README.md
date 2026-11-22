<h1 align="center">Binance Futures Testnet Trading Bot</h1>

<p align="center">
  A Python-based command-line application for placing and managing MARKET and LIMIT orders on the Binance Futures Testnet.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Binance-Futures%20Testnet-F0B90B?style=for-the-badge&logo=binance&logoColor=black" alt="Binance Futures Testnet">
  <img src="https://img.shields.io/badge/Interface-CLI-333333?style=for-the-badge" alt="CLI">
  <img src="https://img.shields.io/badge/Status-Development-blue?style=for-the-badge" alt="Development">
</p>

---

## Overview

The Binance Futures Testnet Trading Bot is a modular Python application that connects to the Binance Futures Testnet and submits cryptocurrency futures orders through a command-line interface.

It supports MARKET and LIMIT orders for both BUY and SELL sides. The application validates user input before submission, handles API and connection errors, and displays order details in a structured terminal table.

The project is designed to demonstrate API integration, modular Python development, command-line argument handling, validation, exception management, and application logging in a test environment.

## Key Features

- **Binance Futures Testnet Integration:** Connects to the Binance Futures Testnet using API credentials.
- **MARKET Orders:** Submit market orders using a trading symbol, side, and quantity.
- **LIMIT Orders:** Submit limit orders with a specified price and Good Till Canceled (GTC) time-in-force.
- **BUY and SELL Support:** Select the order direction through CLI arguments.
- **Input Validation:** Validates symbols, order sides, order types, quantities, and limit prices before submitting requests.
- **Retry Handling:** Includes a configurable retry decorator for selected client operations.
- **Structured Logging:** Records application activity and errors in a rotating log file.
- **Custom Exceptions:** Uses dedicated exception classes for validation, authentication, connection, and order-placement errors.
- **Terminal Output:** Uses Rich to display progress indicators, status messages, and formatted order summaries.
- **Command-Line Interface:** Accepts order parameters through command-line arguments.

## Technology Stack

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/python--binance-F0B90B?style=flat-square&logo=binance&logoColor=black" alt="python-binance">
  <img src="https://img.shields.io/badge/python--dotenv-333333?style=flat-square" alt="python-dotenv">
  <img src="https://img.shields.io/badge/Rich-4B8BBE?style=flat-square" alt="Rich">
  <img src="https://img.shields.io/badge/Requests-2CA5E0?style=flat-square&logo=python&logoColor=white" alt="Requests">
</p>

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| python-binance | Binance Futures API integration |
| python-dotenv | Loading API credentials from environment variables |
| Rich | Formatted terminal output and progress indicators |
| Requests | HTTP client dependency |

## Project Structure

```text
binance-trading-bot/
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
├── .env.example
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `client.py` | Creates the Binance Futures Testnet client and handles API communication |
| `orders.py` | Validates and coordinates MARKET and LIMIT order placement |
| `validators.py` | Validates trading symbols, sides, order types, quantities, and prices |
| `config.py` | Loads environment variables and application configuration |
| `logging_config.py` | Configures console and rotating file logging |
| `exceptions.py` | Defines application-specific exception classes |
| `utils.py` | Provides retry handling, terminal messages, progress display, and order summaries |
| `cli.py` | Defines command-line arguments and runs the trading workflow |
| `main.py` | Application entry point |

## Getting Started

### Prerequisites

- Python 3.10 or later
- A Binance Futures Testnet account
- Binance Futures Testnet API key and secret

### 1. Clone the Repository

```bash
git clone https://github.com/aradhana-bit/binance-trading-bot.git
cd binance-trading-bot
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Credentials

Create a `.env` file in the project root using `.env.example` as a reference.

```env
BINANCE_API_KEY=your_api_key_here
BINANCE_API_SECRET=your_api_secret_here
```

Generate credentials specifically for the Binance Futures Testnet and keep them private. Do not commit your `.env` file or share your API secret.

## Running the Application

Run the application from the project root using `main.py`.

### MARKET Order

Example: submit a BTCUSDT BUY market order.

```bash
python main.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order

Example: submit a BTCUSDT SELL limit order.

```bash
python main.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 105000
```

### Available Arguments

| Argument | Required | Description |
|---|---|---|
| `--symbol` | Yes | Trading pair, such as BTCUSDT |
| `--side` | Yes | Order direction: BUY or SELL |
| `--type` | Yes | Order type: MARKET or LIMIT |
| `--quantity` | Yes | Order quantity |
| `--price` | LIMIT only | Limit order price |

To view the command-line help:

```bash
python main.py --help
```

## Order Execution Workflow

1. The CLI receives the order details.
2. The input validator checks the symbol, side, order type, quantity, and price.
3. The Binance client connects to the Futures Testnet and verifies the credentials.
4. The order manager prepares the requested MARKET or LIMIT order.
5. The client submits the order to the Binance Futures API.
6. The application logs the response and displays an order summary.

## Logging and Error Handling

Application logs are written to:

```text
logs/trading.log
```

The logging system supports console output and rotating file logs. The application also defines custom exceptions for:

- Input validation errors
- Authentication failures
- Binance connection errors
- Order placement failures
- API request errors
- Network errors

## Concepts Implemented

- REST API integration
- Environment-based configuration
- Command-line argument parsing with `argparse`
- Object-oriented programming
- Modular application architecture
- Input validation
- Custom exception handling
- Retry decorators
- Python logging and rotating file handlers
- Terminal formatting with Rich

## Project Scope and Safety

This project is configured to use the **Binance Futures Testnet endpoint**. It is intended for development, experimentation, and testing with testnet credentials.

It is not configured as a live-trading application. Testnet execution does not guarantee that an order or strategy will behave the same way in a live market. Always verify the endpoint and credentials before running the application. Never expose API keys or secrets.

## Future Improvements

- Stop-loss and take-profit order support
- Additional order types
- WebSocket-based market data
- Automated strategy integration
- Unit and integration tests
- Containerization with Docker
- Continuous integration workflow

## Purpose

The project demonstrates how to build a structured Python trading application that communicates with an exchange API, validates user input, submits test orders, and handles application-level errors and logging.

---

<p align="center">
  Built with Python for learning and experimentation.
</p>

<p align="center">
  <b>Developed by Aradhana</b>
</p>
