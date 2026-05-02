import argparse
import os
import sys
from dotenv import load_dotenv

from bot.client     import BinanceClient
from bot.orders     import place_order
from bot.validators import (
    validate_symbol, validate_side, validate_order_type,
    validate_quantity, validate_price, validate_stop_price
)
from bot.logging_config import setup_logger

load_dotenv()
logger = setup_logger("cli")

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="🤖 Binance Futures Testnet Trading Bot",
        formatter_class=argparse.RawTextHelpFormatter,
    )
    parser.add_argument("--symbol",     required=True,  help="Trading pair, e.g. BTCUSDT")
    parser.add_argument("--side",       required=True,  help="BUY or SELL")
    parser.add_argument("--type",       required=True,  dest="order_type", help="MARKET, LIMIT, or STOP_MARKET")
    parser.add_argument("--quantity",   required=True,  type=float, help="Order quantity, e.g. 0.01")
    parser.add_argument("--price",      required=False, type=float, default=None, help="Price (required for LIMIT orders)")
    parser.add_argument("--stop-price", required=False, type=float, default=None, dest="stop_price",
                        help="Stop price (required for STOP_MARKET orders)")
    return parser

def main():
    parser = build_parser()
    args   = parser.parse_args()

    # Load API credentials from .env
    api_key    = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        print("❌ ERROR: BINANCE_API_KEY and BINANCE_API_SECRET not found in .env file.")
        print("   Copy .env.example to .env and add your Binance Testnet credentials.")
        sys.exit(1)

    try:
        # Validate all inputs
        symbol     = validate_symbol(args.symbol)
        side       = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        quantity   = validate_quantity(args.quantity)
        price      = validate_price(args.price, order_type)
        stop_price = validate_stop_price(args.stop_price, order_type)

    except ValueError as e:
        print(f"\n❌ Validation Error: {e}\n")
        logger.error(f"Validation error: {e}")
        sys.exit(1)

    # Create client and place order
    client = BinanceClient(api_key, api_secret)

    try:
        place_order(
            client     = client,
            symbol     = symbol,
            side       = side,
            order_type = order_type,
            quantity   = quantity,
            price      = price,
            stop_price = stop_price,
        )
    except Exception as e:
        logger.error(f"Unhandled error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
