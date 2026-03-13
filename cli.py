import sys

from logging_config import configure_logging
from orders import place_futures_order
from validators import validate_order_params


def main() -> None:
    configure_logging()

    print("=== Binance Futures Testnet CLI Bot ===")

    try:
        symbol_input = input("Symbol (e.g. BTCUSDT): ").strip()
        side_input = input("Side (BUY/SELL): ").strip()
        order_type_input = input("Order type (MARKET/LIMIT): ").strip()
        quantity_input = input("Quantity: ").strip()

        price_input = None
        if order_type_input.upper() == "LIMIT":
            price_input = input("Price: ").strip()

        symbol, side, order_type, quantity, price = validate_order_params(
            symbol_input,
            side_input,
            order_type_input,
            quantity_input,
            price_input,
        )

        print("\nPlacing order...")
        order = place_futures_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
        )

        print("\n=== Order Summary ===")
        print(f"Symbol      : {symbol}")
        print(f"Side        : {side}")
        print(f"Type        : {order_type}")
        print(f"Quantity    : {quantity}")
        if price is not None:
            print(f"Price       : {price}")

        print("\n=== Order Response ===")
        print(f"orderId     : {order.get('orderId')}")
        print(f"status      : {order.get('status')}")
        print(f"executedQty : {order.get('executedQty')}")
        print(f"avgPrice    : {order.get('avgPrice', 'N/A')}")

    except KeyboardInterrupt:
        print("\nCancelled by user.")
        sys.exit(1)
    except Exception as exc:
        print(f"\nError: {exc}")
        sys.exit(1)


if __name__ == "__main__":
    main()
