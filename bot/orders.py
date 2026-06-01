import logging
from .client import BinanceClient, BinanceAPIException
from .validators import (
    validate_symbol, validate_side, validate_quantity, 
    validate_price, ValidationError
)

# Initialize logger
logger = logging.getLogger("trading_bot.orders")

def _parse_order_response(response: dict) -> dict:
    """Extract only the essential fields from the Binance API response."""
    return {
        "orderId": response.get("orderId"),
        "symbol": response.get("symbol"),
        "status": response.get("status"),
        "type": response.get("type"),
        "side": response.get("side"),
        "executedQty": response.get("executedQty"),
        "avgPrice": response.get("avgPrice", "0.0") # Note: some endpoints return this, some don't
    }

def place_market_order(symbol: str, side: str, quantity: float) -> dict:
    """Validates inputs and places a MARKET order."""
    try:
        # 1. Validate
        clean_symbol = validate_symbol(symbol)
        clean_side = validate_side(side)
        clean_qty = validate_quantity(quantity)
        
        # 2. Execute
        client = BinanceClient()
        raw_response = client.place_order(
            symbol=clean_symbol,
            side=clean_side,
            order_type="MARKET",
            quantity=clean_qty
        )
        
        # 3. Parse and Log
        parsed = _parse_order_response(raw_response)
        logger.info(f"✅ MARKET Order Success: {parsed}")
        return parsed
        
    except (ValidationError, BinanceAPIException) as e:
        logger.error(f"❌ MARKET Order Failed: {str(e)}")
        raise

def place_limit_order(symbol: str, side: str, quantity: float, price: float) -> dict:
    """Validates inputs and places a LIMIT order."""
    try:
        # 1. Validate
        clean_symbol = validate_symbol(symbol)
        clean_side = validate_side(side)
        clean_qty = validate_quantity(quantity)
        clean_price = validate_price("LIMIT", price)
        
        # 2. Execute
        client = BinanceClient()
        raw_response = client.place_order(
            symbol=clean_symbol,
            side=clean_side,
            order_type="LIMIT",
            quantity=clean_qty,
            price=clean_price
        )
        
        # 3. Parse and Log
        parsed = _parse_order_response(raw_response)
        logger.info(f"✅ LIMIT Order Success: {parsed}")
        return parsed
        
    except (ValidationError, BinanceAPIException) as e:
        logger.error(f"❌ LIMIT Order Failed: {str(e)}")
        raise