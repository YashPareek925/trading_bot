import time
import hmac
import hashlib
import requests
from typing import Optional, Dict, Any
from bot.logging_config import setup_logger

logger = setup_logger("client")

BASE_URL = "https://testnet.binancefuture.com"

class BinanceClient:
    def __init__(self, api_key: str, api_secret: str):
        self.api_key    = api_key
        self.api_secret = api_secret
        self.session    = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key,
            "Content-Type": "application/x-www-form-urlencoded",
        })

    def _sign(self, params: Dict) -> Dict:
        """Add timestamp and HMAC SHA256 signature to params"""
        params["timestamp"] = int(time.time() * 1000)
        query_string        = "&".join([f"{k}={v}" for k, v in params.items()])
        signature           = hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()
        params["signature"] = signature
        return params

    def _post(self, endpoint: str, params: Dict) -> Dict[str, Any]:
        """Send signed POST request to Binance"""
        signed_params = self._sign(params)
        url           = f"{BASE_URL}{endpoint}"

        logger.debug(f"POST {url} | params: { {k: v for k, v in params.items() if k != 'signature'} }")

        try:
            response = self.session.post(url, data=signed_params, timeout=10)
            data     = response.json()
            logger.debug(f"Response [{response.status_code}]: {data}")

            if response.status_code != 200:
                error_msg = data.get("msg", "Unknown API error")
                logger.error(f"API Error {data.get('code')}: {error_msg}")
                raise Exception(f"API Error {data.get('code')}: {error_msg}")

            return data

        except requests.exceptions.ConnectionError:
            logger.error("Network error: Could not connect to Binance Testnet")
            raise Exception("Network error: Could not connect to Binance Testnet. Check your internet connection.")

        except requests.exceptions.Timeout:
            logger.error("Request timed out")
            raise Exception("Request timed out. Try again.")

    def place_order(
        self,
        symbol      : str,
        side        : str,
        order_type  : str,
        quantity    : float,
        price       : Optional[float] = None,
        stop_price  : Optional[float] = None,
    ) -> Dict[str, Any]:
        """Place an order on Binance Futures Testnet"""

        params: Dict[str, Any] = {
            "symbol"   : symbol,
            "side"     : side,
            "type"     : order_type,
            "quantity" : quantity,
        }

        if order_type == "LIMIT":
            params["price"]       = price
            params["timeInForce"] = "GTC"   # Good Till Cancelled

        if order_type == "STOP_MARKET":
            params["stopPrice"] = stop_price

        logger.info(f"Placing {order_type} {side} order | Symbol: {symbol} | Qty: {quantity}" +
                    (f" | Price: {price}" if price else "") +
                    (f" | StopPrice: {stop_price}" if stop_price else ""))

        return self._post("/fapi/v1/order", params)
