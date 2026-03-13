import logging
from typing import Any, Dict, Optional

from binance.client import Client
from binance.enums import SIDE_BUY, SIDE_SELL, ORDER_TYPE_MARKET, ORDER_TYPE_LIMIT, TIME_IN_FORCE_GTC
from binance.exceptions import BinanceAPIException, BinanceRequestException

from client import get_futures_testnet_client


logger = logging.getLogger(__name__)


def _get_client(client: Optional[Client] = None) -> Client:
    """
    Return an existing client or create a new Binance Futures Testnet client.
    """
    if client is not None:
        return client
    return get_futures_testnet_client()


def place_futures_order(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
    client: Optional[Client] = None,
) -> Dict[str, Any]:
    """
    Place a MARKET or LIMIT order on Binance USDT-M Futures Testnet.

    Parameters
    ----------
    symbol : str
        Trading pair, e.g. "BTCUSDT".
    side : str
        Order side, "BUY" or "SELL".
    order_type : str
        "MARKET" or "LIMIT".
    quantity : float
        Order quantity.
    price : float, optional
        Required for LIMIT orders, ignored for MARKET orders.
    client : Client, optional
        Existing Binance client; if omitted a new testnet client is created.

    Returns
    -------
    dict
        The order response from Binance.

    Raises
    ------
    RuntimeError
        If the order fails to be placed.
    """
    client = _get_client(client)

    normalized_side = side.upper()
    normalized_type = order_type.upper()

    if normalized_side not in {SIDE_BUY, SIDE_SELL}:
        logger.error("Invalid order side: %s", side)
        raise ValueError("side must be 'BUY' or 'SELL'")

    if normalized_type not in {ORDER_TYPE_MARKET, ORDER_TYPE_LIMIT}:
        logger.error("Invalid order type: %s", order_type)
        raise ValueError("order_type must be 'MARKET' or 'LIMIT'")

    if normalized_type == ORDER_TYPE_LIMIT and price is None:
        logger.error("LIMIT order requires a price.")
        raise ValueError("price is required for LIMIT orders")

    logger.info(
        "Placing %s %s order on %s: quantity=%s, price=%s",
        normalized_type,
        normalized_side,
        symbol,
        quantity,
        price,
    )

    try:
        if normalized_type == ORDER_TYPE_MARKET:
            order = client.futures_create_order(
                symbol=symbol,
                side=normalized_side,
                type=ORDER_TYPE_MARKET,
                quantity=quantity,
            )
        else:  # LIMIT
            order = client.futures_create_order(
                symbol=symbol,
                side=normalized_side,
                type=ORDER_TYPE_LIMIT,
                timeInForce=TIME_IN_FORCE_GTC,
                quantity=quantity,
                price=str(price),
            )

        logger.info("Order placed successfully. Order ID: %s", order.get("orderId"))
        return order

    except (BinanceAPIException, BinanceRequestException) as exc:
        logger.exception("Failed to place order: %s", exc)
        raise RuntimeError(f"Failed to place futures order: {exc}") from exc
