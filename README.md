# Binance Futures Testnet Trading Bot

A simplified Python trading application that places orders on the Binance Futures Testnet (USDT-M). This project features a clean, reusable structure with separated API, validation, and CLI layers, alongside a bonus interactive web dashboard.

---

## 🛠️ Setup Steps

### 1. Prerequisites
* Python 3.10 or higher installed.
* A registered [Binance Futures Testnet](https://testnet.binancefuture.com/) account.

### 2. Local Environment Setup
Clone the repository and set up a virtual environment to keep dependencies isolated:

```bash
# Create and activate virtual environment
python3 -m venv venv

# On Mac/Linux:
source venv/bin/activate  
# On Windows:
# venv\Scripts\activate   

# Install required dependencies
pip install -r requirements.txt
```
### 3. API Key Configuration

1. Rename the provided ```.env.example``` file to ```.env```
2. Generate a "System Generated" API Key and Secret from your Binance Testnet dashboard.
3. Add your keys to the ```.env``` file:

```bash 
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_API_SECRET=your_testnet_secret_key_here
BINANCE_BASE_URL=[https://testnet.binancefuture.com](https://testnet.binancefuture.com)
```

## 💻 How to Run Examples
This application offers two ways to run examples: a Command Line Interface (CLI) and an interactive web UI.

### Option 1: CLI Examples (Core Requirement)
The CLI uses positional arguments for fast execution.
Syntax: ```python cli.py <SYMBOL> <SIDE> <TYPE> <QUANTITY> [PRICE] ```
Example 1: Placing a MARKET Order
```bash
python cli.py BTCUSDT BUY MARKET 0.01
```
Example 2: Placing a LIMIT Order
(Note: Price is required at the end of the command for LIMIT orders)
```bash
python cli.py BTCUSDT SELL LIMIT 0.01 65000
```
Example 3: Triggering Input Validation
(This will safely reject the order locally before calling the API)
```bash
python cli.py BTCUSDT JUMP MARKET 0.01
```

### Option 2: Streamlit UI Examples (Bonus)
To view the lightweight user interface, run:
```bash
streamlit run app.py
```
This will open a local browser window where you can visually configure order parameters, submit trades, and view the parsed response table.

## 📂 Assumptions
While building this application, the following assumptions were made:
1. Testnet Exclusivity: The bot is strictly designed for the Binance Futures Testnet. It assumes the user will not attempt to use production/mainnet API keys, as the base URL is hardcoded to the testnet environment in the .env configuration.
2. Contract Lot Sizes: The API wrapper assumes the user understands the minimum contract sizes for specific pairs (e.g., attempting to buy 0.000001 BTC will be rejected by Binance's LOT_SIZE filters). The bot passes these API rejections back to the user cleanly rather than auto-fetching exchange rules to enforce them locally.
3. Limit Order Lifecycle: For LIMIT orders, the timeInForce parameter is hardcoded to GTC (Good Till Cancelled), assuming standard simplified order entry.
4. Log File Location: It is assumed the application has write permissions in its own directory, as it will automatically generate a logs/ folder and write to trading_bot.log upon the first execution.
