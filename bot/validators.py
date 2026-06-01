class ValidationError(Exception):
    """Custom exception for user input validation errors."""
    pass

def validate_symbol(symbol: str) -> str:
    """Ensure the symbol is uppercase and trades against USDT."""
    symbol = str(symbol).strip().upper()
    if not symbol.endswith("USDT"):
        raise ValidationError(f"Invalid symbol '{symbol}'. Only USDT-M futures are supported (e.g., BTCUSDT).")
    if len(symbol) < 5:
        raise ValidationError(f"Symbol '{symbol}' looks too short to be valid.")
    return symbol

def validate_side(side: str) -> str:
    """Ensure the trade side is strictly BUY or SELL."""
    side = str(side).strip().upper()
    if side not in ["BUY", "SELL"]:
        raise ValidationError(f"Invalid side '{side}'. Must be exactly 'BUY' or 'SELL'.")
    return side

def validate_order_type(order_type: str) -> str:
    """Ensure the order type is one we support (including the Phase 6 bonus)."""
    order_type = str(order_type).strip().upper()
    valid_types = ["MARKET", "LIMIT", "STOP"]
    if order_type not in valid_types:
        raise ValidationError(f"Invalid order type '{order_type}'. Must be one of: {', '.join(valid_types)}.")
    return order_type

def validate_quantity(quantity) -> float:
    """Ensure quantity is a positive number."""
    try:
        qty = float(quantity)
    except (ValueError, TypeError):
        raise ValidationError(f"Quantity must be a number, got '{quantity}'.")
        
    if qty <= 0:
        raise ValidationError("Quantity must be greater than 0.")
    return qty

def validate_price(order_type: str, price) -> float:
    """Ensure price is provided and positive if the order requires it."""
    order_type = order_type.upper()
    
    # MARKET orders don't need a price
    if order_type == "MARKET":
        if price is not None:
            # Just ignore it silently or you could raise a warning
            pass
        return None
        
    # LIMIT and STOP orders strictly require a valid price
    if order_type in ["LIMIT", "STOP"]:
        if price is None:
            raise ValidationError(f"A price must be provided for {order_type} orders.")
        
        try:
            p = float(price)
        except (ValueError, TypeError):
            raise ValidationError(f"Price must be a number, got '{price}'.")
            
        if p <= 0:
            raise ValidationError("Price must be greater than 0.")
        return p

def validate_stop_price(order_type: str, stop_price) -> float:
    """Ensure stop_price is provided for STOP orders."""
    if order_type.upper() != "STOP":
        return None
        
    if stop_price is None:
        raise ValidationError("A stop_price must be provided for STOP orders.")
        
    try:
        sp = float(stop_price)
    except (ValueError, TypeError):
        raise ValidationError(f"Stop price must be a number, got '{stop_price}'.")
        
    if sp <= 0:
        raise ValidationError("Stop price must be greater than 0.")
    return sp