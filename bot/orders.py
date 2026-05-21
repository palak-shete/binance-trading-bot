from binance.exceptions import BinanceAPIException
from bot.client import get_client
from bot.logging_config import setup_logger

logger = setup_logger()


def place_order(symbol, side, order_type, quantity, price=None):
    client = get_client()

    try:
        logger.info(
            f"Placing order | Symbol={symbol} Side={side} "
            f"Type={order_type} Qty={quantity} Price={price}"
        )

        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        response = client.futures_create_order(**params)

        logger.info(f"API Response: {response}")

        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e}")
        raise

    except Exception as e:
        logger.error(f"Unexpected Error: {e}")
        raise