import os
import time
import hmac
import hashlib
import logging
from urllib.parse import urlencode
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize logger (we set this up in Phase 1)
logger = logging.getLogger("trading_bot.client")

class BinanceAPIException(Exception):
    """Custom exception for Binance API errors."""
    pass

class BinanceClient:
    def __init__(self):
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")
        self.base_url = os.getenv("BINANCE_BASE_URL", "https://testnet.binancefuture.com")
        
        if not self.api_key or not self.api_secret:
            logger.error("API credentials missing. Please check your .env file.")
            raise ValueError("BINANCE_API_KEY and BINANCE_API_SECRET must be set.")
            
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key,
            "Content-Type": "application/x-www-form-urlencoded"
        })

    def _generate_signature(self, query_string: str) -> str:
        """Create HMAC-SHA256 signature."""
        return hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()

    def _request(self, method: str, endpoint: str, signed: bool = False, params: dict = None):
        """Base method for making API requests."""
        if params is None:
            params = {}
            
        # Add timestamp for signed endpoints
        if signed:
            params["timestamp"] = int(time.time() * 1000)
            
        # URL encode parameters
        query_string = urlencode(params)
        
        # Add signature if required
        if signed:
            signature = self._generate_signature(query_string)
            query_string += f"&signature={signature}"
            
        # Construct full URL. Binance accepts params in the URL for both GET and POST.
        url = f"{self.base_url}{endpoint}?{query_string}" if query_string else f"{self.base_url}{endpoint}"
        
        try:
            logger.debug(f"Sending {method} request to {endpoint}")
            response = self.session.request(method, url, timeout=10)
            
            # If the request fails, extract the Binance specific error message
            if not response.ok:
                error_data = response.json()
                error_msg = f"API Error {error_data.get('code')}: {error_data.get('msg')}"
                logger.error(error_msg)
                raise BinanceAPIException(error_msg)
                
            return response.json()
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Network error: {e}")
            raise BinanceAPIException(f"Network error: {e}")

    def get_exchange_info(self):
        """Fetch valid symbols and exchange rules."""
        logger.info("Fetching exchange info...")
        return self._request("GET", "/fapi/v1/exchangeInfo", signed=False)

    def get_account_info(self):
        """Verify connectivity by fetching account info."""
        logger.info("Fetching account info...")
        return self._request("GET", "/fapi/v2/account", signed=True)

    def place_order(self, symbol: str, side: str, order_type: str, quantity: float, price: float = None, **kwargs):
        """Place an order (MARKET or LIMIT)."""
        logger.info(f"Placing {order_type} {side} order for {quantity} {symbol}...")
        
        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }
        
        if order_type == "LIMIT":
            if price is None:
                raise ValueError("Price is required for LIMIT orders")
            params["price"] = price
            params["timeInForce"] = "GTC"  # Good Till Cancelled is required for LIMIT
            
        # Allow passing extra parameters (like stopPrice for later)
        params.update(kwargs)
        
        return self._request("POST", "/fapi/v1/order", signed=True, params=params)