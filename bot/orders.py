from .client import BinanceFuturesClient
from .exceptions import BinanceAPIException


class OrderService:
    def __init__(self):
        self.client = BinanceFuturesClient()

    def place_order(self, symbol: str, side: str, order_type: str,
                quantity: float, price: float = None, stop_price: float = None):
        endpoint = "/fapi/v1/order"

        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity
        }

        if order_type.upper() == "LIMIT":
            if price is None:
                raise ValueError("Price is required for LIMIT orders.")
            params["price"] = price
            params["timeInForce"] = "GTC"
        
        if order_type.upper() == "STOP_MARKET":
            params["stopPrice"] = stop_price
            params["workingType"] = "CONTRACT_PRICE"

        try:
            response = self.client.send_signed_request(
                http_method="POST",
                endpoint=endpoint,
                params=params
            )
            return response

        except BinanceAPIException as e:
            raise