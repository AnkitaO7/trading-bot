from bot.client import client
from bot.logging_config import logger

def place_market_order(symbol, side, quantity):
    try:
        logger.info(f"MARKET ORDER REQUEST: {symbol} {side} {quantity}")

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        logger.info(f"MARKET ORDER RESPONSE: {order}")

        print("MARKET Order Placed")
        print(order)

    except Exception as e:
        logger.error(f"MARKET ORDER ERROR: {e}")
        print("Error ", e)


def place_limit_order(symbol, side, quantity, price):
    try:
        logger.info(f"LIMIT ORDER REQUEST: {symbol} {side} {quantity} @ {price}")

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            timeInForce="GTC",
            quantity=quantity,
            price=price
        )

        logger.info(f"LIMIT ORDER RESPONSE: {order}")

        print("LIMIT Order Placed ")
        print(order)

    except Exception as e:
        logger.error(f"LIMIT ORDER ERROR: {e}")
        print("Error ", e)