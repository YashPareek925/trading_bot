# 🤖 Binance Futures Testnet Trading Bot

A Python CLI application to place **Market**, **Limit**, and **Stop-Market** orders on **Binance Futures Testnet (USDT-M)** with structured logging and error handling.

---

## 🚀 Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.x | Core language |
| requests | REST API calls to Binance |
| argparse | CLI argument parsing |
| python-dotenv | API key management via .env |
| logging | Structured log file output |

---

## 📁 Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py          # Binance API wrapper (signing, POST requests)
│   ├── orders.py          # Order placement + response formatting
│   ├── validators.py      # Input validation logic
│   └── logging_config.py  # Logging setup (file + console)
├── cli.py                 # CLI entry point (argparse)
├── logs/                  # Auto-created log files
├── requirements.txt
├── .env.example
└── README.md
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/trading-bot.git
cd trading_bot
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Linux/Mac
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Get Binance Testnet API Credentials
1. Go to: https://testnet.binancefuture.com
2. Register / Login
3. Generate API Key and Secret

### 5. Setup .env file
```bash
cp .env.example .env
# Edit .env and add your API key and secret
```

---

## ▶️ How to Run

### MARKET Order (BUY)
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### LIMIT Order (SELL)
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 95000
```

### STOP_MARKET Order (Bonus) — BUY when price hits 3200
```bash
python cli.py --symbol ETHUSDT --side BUY --type STOP_MARKET --quantity 0.1 --stop-price 3200
```

---

## 📤 Sample Output

```
==================================================
         ORDER REQUEST SUMMARY
==================================================
  Symbol     : BTCUSDT
  Side       : BUY
  Order Type : MARKET
  Quantity   : 0.01
==================================================

==================================================
         ORDER RESPONSE
==================================================
  Order ID     : 3274651892
  Status       : FILLED
  Symbol       : BTCUSDT
  Side         : BUY
  Type         : MARKET
  Executed Qty : 0.01
  Avg Price    : 93450.10
==================================================
  ✅ ORDER PLACED SUCCESSFULLY!
==================================================
```

---

## ✅ Features Implemented

- ✅ Market and Limit orders
- ✅ BUY and SELL support
- ✅ CLI with argparse (symbol, side, type, quantity, price)
- ✅ Input validation with clear error messages
- ✅ Structured logging to file (logs/ directory)
- ✅ Exception handling (API errors, network failures, invalid input)
- ✅ Separate client/API layer and CLI layer
- ✅ **Bonus:** STOP_MARKET order type

---

## 📋 Assumptions

- Uses Binance Futures Testnet only (https://testnet.binancefuture.com)
- Quantities and prices are passed as floats
- API credentials are stored in `.env` file (never hardcoded)
- Log files are stored in `logs/` directory, named by date

---

## 👨‍💻 Author

**Your Name** | Python Developer  
[GitHub](https://github.com/yourusername)
