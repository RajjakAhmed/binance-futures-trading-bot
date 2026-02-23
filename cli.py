import argparse
from bot.orders import OrderService
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
    validate_stop_price,
)


def main():
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")

    parser.add_argument("--symbol", required=True, help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Price (required for LIMIT)")
    parser.add_argument("--stopPrice", type=float, help="Stop price (required for STOP_MARKET)")

    args = parser.parse_args()

    try:
        validate_side(args.side)
        validate_order_type(args.type)
        validate_quantity(args.quantity)
        validate_price(args.price, args.type)
        validate_stop_price(args.stopPrice, args.type)

        order_service = OrderService()

        response = order_service.place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price,
            stop_price=args.stopPrice
        )

        print("\n===== ORDER SUCCESS =====")
        print(f"Order ID: {response.get('orderId')}")
        print(f"Status: {response.get('status')}")
        print(f"Executed Quantity: {response.get('executedQty')}")
        print(f"Avg Price: {response.get('avgPrice')}")
        if response.get("type") == "LIMIT":
            print(f"Price: {response.get('price')}")
        if response.get("type") == "STOP_MARKET":
            print(f"Stop Price: {response.get('stopPrice')}")
        print("=========================\n")

    except Exception as e:
        print("\n===== ORDER FAILED =====")
        print(f"Error: {str(e)}")
        print("========================\n")


if __name__ == "__main__":
    main()