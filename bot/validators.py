def validate_side(side: str):
    if side.upper() not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL.")


def validate_order_type(order_type: str):
    if order_type.upper() not in ["MARKET", "LIMIT", "STOP_MARKET"]:
        raise ValueError("Order type must be MARKET, LIMIT, or STOP_MARKET.")


def validate_quantity(quantity: float):
    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")


def validate_price(price: float, order_type: str):
    if order_type.upper() == "LIMIT" and (price is None or price <= 0):
        raise ValueError("Valid price is required for LIMIT order.")
    
def validate_stop_price(stop_price: float, order_type: str):
    if order_type.upper() == "STOP_MARKET" and (stop_price is None or stop_price <= 0):
        raise ValueError("Valid stop price is required for STOP_MARKET order.")