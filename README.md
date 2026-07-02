# Trading-Bot

```markdown
# Binance Futures Testnet Trading Bot

A modular, structured Python 3.x trading application built to place Market and Limit orders on the Binance Futures Testnet (USDT-M) platform. This project features strong input validation, comprehensive logging, and robust exception handling.

---

## 📂 Project Structure

```text
trading_bot/
│   cli.py              # Application entry point and CLI layer
│   README.md           # Documentation and setup instructions
│   requirements.txt    # Third-party dependency declarations
│   bot.log             # Execution trails and API payload histories
└───bot/
        client.py       # Binance API connection config (Testnet enabled)
        logging_config.py# Structured logger configurations
        orders.py       # Trading engine / order execution routines
        validators.py   # Data sanitize and criteria validation layer
        __init__.py

```

---

## 🛠️ Setup Instructions

### 1. Clone or Download the Project

Extract the zip archive or clone this repository to your local system, then navigate to the directory:

```bash
cd trading_bot

```

### 2. Create and Activate a Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate

```

### 3. Install Required Dependencies

Install the `python-binance` module using the provided requirements file:

```bash
pip install -r requirements.txt

```

### 4. Fetching Testnet Credentials

1. Log into your account on the [Binance Futures Demo Trading Platform](https://testnet.binancefuture.com/).
2. Locate the user profile dropdown icon at the top-right corner of the interface and click **API Management**.
3. Generate a Testnet API Key and copy both the **API Key** and the **Secret Key** (keep them secure!).

---

## 🚀 Execution Examples

You can run the bot directly using standard command line flags. Replace `YOUR_API_KEY` and `YOUR_API_SECRET` with your generated credentials.

### Example 1: Placing a MARKET Order

Market orders execute immediately at the current prevailing spot book index rate.

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002 --api_key YOUR_API_KEY --api_secret YOUR_API_SECRET

```

**Terminal Output:**

```text
========== ORDER REQUEST ==========
Symbol      : BTCUSDT
Side        : BUY
Order Type  : MARKET
Quantity    : 0.002

========== ORDER RESPONSE ==========
Order ID      : 18454583514
Status        : NEW
Executed Qty  : 0.0020
Average Price : 60868.00

✅ Order placed successfully.

```

### Example 2: Placing a LIMIT Order

Limit orders rest on the order book. Note that a **BUY LIMIT** order must be placed **below** the current market price to avoid immediate execution or price-band rejection.

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.002 --price 55000 --api_key YOUR_API_KEY --api_secret YOUR_API_SECRET

```

**Terminal Output:**

```text
========== ORDER REQUEST ==========
Symbol      : BTCUSDT
Side        : BUY
Order Type  : LIMIT
Quantity    : 0.002
Price       : 55000.0

========== ORDER RESPONSE ==========
Order ID      : 18454591024
Status        : NEW
Executed Qty  : 0.0000
Average Price : 55000.00

✅ Order placed successfully.

```

---

## 📝 Logging and Error Tracking

All operations (requests, raw API payloads, and handled error track traces) are neatly timestamped and stored inside a structured persistent storage file named `bot.log`.

If a system sync discrepancy occurs (such as an operating system timestamp falling outside the target receiving windows) or if an input violates standard pricing structures, the exceptions are caught gracefully, printed securely, and captured directly inside the logs via standard logging hooks.

---

```
