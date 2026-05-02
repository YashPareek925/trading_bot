from typing import Optional

VALID_SIDES       = ["BUY", "SELL"]
VALID_ORDER_TYPES = ["MARKET", "LIMIT", "STOP_MARKET"]

def validate_symbol(symbol: str) -> str:
    symbol = symbol.upper().strip()
    if not symbol or len(symbol) < 3:
        raise ValueError(f"Invalid symbol: '{symbol}'. Example: BTCUSDT")
    return symbol

def validate_side(side: str) -> str:
    side = side.upper().strip()
    if side not in VALID_SIDES:
        raise ValueError(f"Invalid side: '{side}'. Must be one of: {VALID_SIDES}")
    return side

def validate_order_type(order_type: str) -> str:
    order_type = order_type.upper().strip()
    if order_type not in VALID_ORDER_TYPES:
        raise ValueError(f"Invalid order type: '{order_type}'. Must be one of: {VALID_ORDER_TYPES}")
    return order_type

def validate_quantity(quantity: float) -> float:
    if quantity <= 0:
        raise ValueError(f"Quantity must be greater than 0. Got: {quantity}")
    return quantity

def validate_price(price: Optional[float], order_type: str) -> Optional[float]:
    if order_type == "LIMIT":
        if price is None or price <= 0:
            raise ValueError("Price is required and must be > 0 for LIMIT orders.")
    if order_type == "MARKET" and price is not None:
        raise ValueError("Price should NOT be provided for MARKET orders.")
    return price

def validate_stop_price(stop_price: Optional[float], order_type: str) -> Optional[float]:
    if order_type == "STOP_MARKET":
        if stop_price is None or stop_price <= 0:
            raise ValueError("Stop price is required and must be > 0 for STOP_MARKET orders.")
    return stop_price
