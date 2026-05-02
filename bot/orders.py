from typing import Optional, Dict, Any
from bot.client import BinanceClient
from bot.logging_config import setup_logger

logger = setup_logger("orders")

def place_order(
    client     : BinanceClient,
    symbol     : str,
    side       : str,
    order_type : str,
    quantity   : float,
    price      : Optional[float] = None,
    stop_price : Optional[float] = None,
) -> Dict[str, Any]:
    """Place order and return formatted result"""

    # Print order summary before placing
    print("\n" + "="*50)
    print("         ORDER REQUEST SUMMARY")
    print("="*50)
    print(f"  Symbol     : {symbol}")
    print(f"  Side       : {side}")
    print(f"  Order Type : {order_type}")
    print(f"  Quantity   : {quantity}")
    if price:
        print(f"  Price      : {price}")
    if stop_price:
        print(f"  Stop Price : {stop_price}")
    print("="*50)

    try:
        response = client.place_order(
            symbol     = symbol,
            side       = side,
            order_type = order_type,
            quantity   = quantity,
            price      = price,
            stop_price = stop_price,
        )

        # Print response details
        print("\n" + "="*50)
        print("         ORDER RESPONSE")
        print("="*50)
        print(f"  Order ID     : {response.get('orderId', 'N/A')}")
        print(f"  Status       : {response.get('status', 'N/A')}")
        print(f"  Symbol       : {response.get('symbol', 'N/A')}")
        print(f"  Side         : {response.get('side', 'N/A')}")
        print(f"  Type         : {response.get('type', 'N/A')}")
        print(f"  Executed Qty : {response.get('executedQty', '0')}")
        print(f"  Avg Price    : {response.get('avgPrice', 'N/A')}")
        print(f"  Price        : {response.get('price', 'N/A')}")
        print("="*50)
        print("  ✅ ORDER PLACED SUCCESSFULLY!")
        print("="*50 + "\n")

        logger.info(f"Order placed successfully | OrderID: {response.get('orderId')} | Status: {response.get('status')}")
        return response

    except Exception as e:
        print("\n" + "="*50)
        print("  ❌ ORDER FAILED!")
        print(f"  Reason: {str(e)}")
        print("="*50 + "\n")
        logger.error(f"Order failed: {str(e)}")
        raise
