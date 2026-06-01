# Binance Futures Testnet Trading Bot

A simplified Python trading bot that places Market and Limit orders on the Binance Futures Testnet (USDT-M). Built with a clean, modular architecture, strict input validation, and secure credential management.

## 🚀 Features
* **Core API Wrapper:** Secure HMAC-SHA256 request signing and error handling.
* **CLI Interface:** Built with `Typer` and `Rich` for clean, colorful terminal execution.
* **Streamlit UI (Bonus):** A lightweight web dashboard for interactive trading.
* **Input Validation:** Catches bad inputs (e.g., negative prices, invalid symbols) before API dispatch.
* **Robust Logging:** Captures all API requests, responses, and errors to local files.

---

## 🛠️ Setup Instructions

### 1. Prerequisites
* Python 3.10+
* A [Binance Futures Testnet](https://testnet.binancefuture.com/) account.

### 2. Installation
Clone or extract the repository, then set up your virtual environment:

```bash
# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # Mac/Linux
# venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt