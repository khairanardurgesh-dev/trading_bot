# Python Binance Futures Testnet Trading Bot

### Project overview

This project is a minimal command‑line trading bot for the **Binance USDT‑M Futures Testnet** built with `python-binance`.  
It includes:

- **API client** for Binance Futures Testnet (`client.py`)
- **Order placement helpers** for MARKET and LIMIT orders (`orders.py`)
- **Input validation** for CLI parameters (`validators.py`)
- **Centralized logging** to `bot.log` (`logging_config.py`)
- **Interactive CLI program** to place a single test order (`cli.py`)

Everything runs against the **Binance Futures Testnet**, so you can experiment safely with paper trading.

---

### Installation

1. **Clone or download** this project into a directory, e.g.:
   - `c:\Users\Quick\Desktop\trading_bot`

2. **Create and activate a virtual environment** (recommended):

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

This installs:

- `python-binance` – Binance API client
- `python-dotenv` – for loading environment variables from `.env`

---

### Setup

1. **Create a Binance Futures Testnet account**  
   Sign up for a Futures Testnet account and generate an **API key** and **secret** with futures trading permissions.

2. **Create a `.env` file** in the project root (same folder as `client.py` and `cli.py`):

   ```env
   BINANCE_API_KEY=your_testnet_api_key_here
   BINANCE_API_SECRET=your_testnet_api_secret_here
   ```

3. **Logging configuration**  
   The bot uses `logging_config.configure_logging()` to:

   - Log at **INFO** level
   - Write logs to **`bot.log`** in the project root
   - Include timestamps, logger name, level, and message

   The CLI (`cli.py`) automatically calls `configure_logging()` at startup.

---

### How to run (CLI example)

1. Make sure your virtual environment is active and dependencies are installed.

2. Run the CLI:

   ```bash
   python cli.py
   ```

3. Follow the prompts:

   - **Symbol**: e.g. `BTCUSDT`
   - **Side**: `BUY` or `SELL`
   - **Order type**: `MARKET` or `LIMIT`
   - **Quantity**: e.g. `0.001`
   - **Price** (only if LIMIT): e.g. `60000`

4. The program will:

   - Validate your inputs (`validators.py`)
   - Place a futures order on the **Binance Futures Testnet** (`orders.py` + `client.py`)
   - Print an **order summary** (symbol, side, type, quantity, price if applicable)
   - Print key **order response fields**:
     - `orderId`
     - `status`
     - `executedQty`
     - `avgPrice`

5. Check `bot.log` for detailed logs of connections and orders.

---

### Notes

- This project is for **educational and testing purposes** on the **Testnet** only.  
- Before using similar logic on Mainnet, carefully review risk management, error handling, and security of your API keys.
