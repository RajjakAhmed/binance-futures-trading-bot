#  Binance Futures Testnet Trading Bot

A structured and modular **Python CLI trading bot** that places `MARKET`, `LIMIT`, and `STOP_MARKET` orders on **Binance USDT-M Futures Testnet** using direct REST API calls with HMAC SHA256 signing.

---

##  Features

- ✅ Place **MARKET** orders  
- ✅ Place **LIMIT** orders  
- ✅ Place **STOP_MARKET** orders *(Bonus)*  
- ✅ Supports both **BUY** and **SELL**  
- ✅ CLI-based interface using `argparse`  
- ✅ Secure HMAC SHA256 request signing  
- ✅ Modular, layered architecture  
- ✅ Structured logging of API requests & responses  
- ✅ Robust exception handling (API + network errors)

---

## 🏗 Project Architecture

The application follows a layered and modular structure to ensure separation of concerns and maintainability.


trading_bot/
│
├── bot/
│ ├── client.py # Binance API communication + signing
│ ├── orders.py # Order business logic
│ ├── validators.py # Input validation layer
│ ├── logging_config.py # Logging configuration
│ └── exceptions.py # Custom exception handling
│
├── cli.py # CLI entry point
├── logs/ # Log output directory
├── requirements.txt
└── README.md


---

##  Architecture Overview

### 1️⃣ Client Layer (`client.py`)
- Handles HMAC SHA256 signing  
- Injects timestamp & recvWindow  
- Sends signed HTTP requests  
- Logs request/response lifecycle  
- Raises structured API exceptions  

This layer abstracts all exchange communication.

---

### 2️⃣ Order Service Layer (`orders.py`)
- Prepares order parameters  
- Supports `MARKET`, `LIMIT`, `STOP_MARKET`  
- Injects required fields like `timeInForce` and `stopPrice`  
- Delegates execution to client layer  

Contains core trading logic.

---

### 3️⃣ Validation Layer (`validators.py`)
Prevents invalid requests by validating:
- Order type  
- Side (BUY/SELL)  
- Positive quantity  
- Required `price` for LIMIT  
- Required `stopPrice` for STOP_MARKET  

---

### 4️⃣ CLI Layer (`cli.py`)
- Accepts user input via argparse  
- Validates inputs  
- Displays formatted success/failure output  
- Acts as application entry point  

---

### 5️⃣ Logging System (`logging_config.py`)
- File-based structured logging  
- Tracks request parameters & responses  
- Enables debugging and audit traceability  

Logs are stored in:


logs/trading_bot.log


---

# ⚙️ Setup Instructions

## 1️⃣ Clone Repository

```
git clone https://github.com/RajjakAhmed/binance-futures-trading-bot
cd binance-futures-trading-bot
```
## 2️⃣ Create Virtual Environment
```
python3 -m venv venv
source venv/bin/activate
```
## 3️⃣ Install Dependencies
```
pip install -r requirements.txt
```
## 4️⃣ Configure Environment Variables
```
Create a .env file:

BINANCE_API_KEY=your_testnet_api_key
BINANCE_SECRET_KEY=your_testnet_secret_key
BASE_URL=https://testnet.binancefuture.com
```


# ⚠️ Important:
Use Binance Futures Testnet API keys (not mainnet).

##  Example Usage
### 📈 MARKET Order
```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002
```
### 📉 LIMIT Order
```
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.002 --price 50000
```
### 🛑 STOP_MARKET Order (Bonus)
```
python cli.py --symbol BTCUSDT --side SELL --type STOP_MARKET --quantity 0.003 --stopPrice 40000
```
## 📊 Logging

All API requests and responses are logged in:
```
logs/trading_bot.log
```

The log file includes:

HTTP method

Endpoint

Request parameters

Response status

Response body

This enables full traceability of order execution.

#  Assumptions

Binance Futures Testnet is used (not mainnet)

Minimum notional requirement (≥ 100 USDT) enforced by exchange

Symbol must be supported by Binance USDT-M Futures

#  Tested Scenarios

✔ MARKET order placement

✔ LIMIT order placement

✔ STOP_MARKET order placement

✔ Validation errors

✔ API permission errors

✔ Notional rule enforcement

# Conclusion

This project demonstrates:

REST API integration

Secure request signing

Modular backend design

Structured logging

Clean CLI implementation

Built with production-oriented practices and clear separation of concerns.




