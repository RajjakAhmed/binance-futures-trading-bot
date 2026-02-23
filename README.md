# Binance Futures Testnet Trading Bot

A structured Python CLI application to place MARKET, LIMIT, and STOP_MARKET orders on Binance USDT-M Futures Testnet.

## Features

- Place MARKET orders
- Place LIMIT orders
- Place STOP_MARKET orders (Bonus)
- Supports BUY and SELL
- CLI-based input using argparse
- HMAC SHA256 request signing
- Structured project architecture
- Logging of requests and responses
- Exception handling for API and network errors

---

## Project Structure

trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│   └── exceptions.py
│
├── cli.py
├── logs/
├── requirements.txt
└── README.md

---

## Setup Instructions

1. Clone the repository
2. Create virtual environment:

This layer abstracts all exchange-specific communication.

---

### 2. Order Service Layer (`orders.py`)
Responsible for:
- Preparing order parameters
- Supporting MARKET, LIMIT, and STOP_MARKET orders
- Injecting required fields such as `timeInForce` or `stopPrice`
- Calling the client layer to execute signed requests

This layer contains business logic for order creation.

---

### 3. Validation Layer (`validators.py`)
Ensures:
- Valid order types
- Valid sides (BUY/SELL)
- Positive quantity
- Price required for LIMIT orders
- stopPrice required for STOP_MARKET orders

This prevents invalid requests from reaching the API.

---

### 4. CLI Layer (`cli.py`)
Handles:
- User input via argparse
- Input validation
- Displaying formatted output
- Handling success and failure responses

This layer acts as the entry point for the application.

---

### 5. Logging System (`logging_config.py`)
Provides:
- Structured logging
- File-based logs for API requests and responses
- Debug traceability for order lifecycle

Logs are stored in `logs/trading_bot.log`.

```bash
python3 -m venv venv
source venv/bin/activate

Install dependencies:

pip install -r requirements.txt

Create a .env file:

BINANCE_API_KEY=your_testnet_api_key
BINANCE_SECRET_KEY=your_testnet_secret_key
BASE_URL=https://testnet.binancefuture.com

Example Usage

MARKET Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002

LIMIT Order
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.002 --price 50000

STOP_MARKET Order (Bonus)
python cli.py --symbol BTCUSDT --side SELL --type STOP_MARKET --quantity 0.003 --stopPrice 40000

Logging

All API requests and responses are logged in:

logs/trading_bot.log