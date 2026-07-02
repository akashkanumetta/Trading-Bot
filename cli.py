import argparse
import sys
from binance.exceptions import BinanceAPIException

from bot.client import BinanceClient
from bot.orders import OrderManager
from bot.validators import (
    val_side,
    val_type,
    val_quantity,
    val_price,
)
from bot.logging_config import setup_logging


def main():
    logger = setup_logging()

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True, help="Trading symbol (e.g. BTCUSDT)")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Price (required for LIMIT orders)")
    parser.add_argument("--api_key", required=True)
    parser.add_argument("--api_secret", required=True)

    args = parser.parse_args()

    try:
        side = val_side(args.side)
        order_type = val_type(args.type)
        quantity = val_quantity(args.quantity)
        price = val_price(args.price, order_type)

        print("\n========== ORDER REQUEST ==========")
        print(f"Symbol      : {args.symbol}")
        print(f"Side        : {side}")
        print(f"Order Type  : {order_type}")
        print(f"Quantity    : {quantity}")

        if order_type == "LIMIT":
            print(f"Price       : {price}")

        logger.info(
            f"Order Request | Symbol={args.symbol}, "
            f"Side={side}, Type={order_type}, "
            f"Quantity={quantity}, Price={price}"
        )

        client = BinanceClient(args.api_key, args.api_secret).get_client()
        order_manager = OrderManager(client)

        if order_type == "MARKET":
            response = order_manager.place_market_order(args.symbol, side, quantity)
        else:
            response = order_manager.place_limit_order(args.symbol, side, quantity, price)

        print("\n========== ORDER RESPONSE ==========")
        print(f"Order ID      : {response.get('orderId', 'N/A')}")
        print(f"Status        : {response.get('status', 'N/A')}")
        print(f"Executed Qty  : {response.get('executedQty', 'N/A')}")
        # Futures API returns avgPrice or price fields depending on execution state
        print(f"Average Price : {response.get('avgPrice', response.get('price', 'N/A'))}")

        print("\n Order placed successfully.")

        logger.info(f"Order Response | {response}")
        logger.info("Order placed successfully.")

    except ValueError as e:
        print(f"\n Validation Error: {e}")
        logger.error(f"Validation Error: {e}")
        sys.exit(1)

    except BinanceAPIException as e:
        print(f"\n Binance API Error: {e}")
        logger.error(f"Binance API Error: {e}")
        sys.exit(1)

    except Exception as e:
        print(f"\n Unexpected Error: {e}")
        logger.exception("Unexpected Error")
        sys.exit(1)


if __name__ == "__main__":
    main()