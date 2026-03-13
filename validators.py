import logging
from typing import Optional

from binance.enums import SIDE_BUY, SIDE_SELL, ORDER_TYPE_MARKET, ORDER_TYPE_LIMIT


logger = logging.getLogger(__name__)


def validate_symbol(symbol: str) -> str:
    if not symbol or not isinstance(symbol, str):
        logger.error("Symbol validation failed: %r", symbol)
        raise ValueError("symbol is required and must be a non-empty string")
    return symbol.upper()


def validate_side(side: str) -> str:
    if not side:
        logger.error("Side validation failed: empty value")
        raise ValueError("side is required (BUY or SELL)")

    normalized = side.upper()
    if normalized not in {SIDE_BUY, SIDE_SELL}:
        logger.error("Side validation failed: %s", side)
        raise ValueError("side must be 'BUY' or 'SELL'")
    return normalized


def validate_order_type(order_type: str) -> str:
    if not order_type:
        logger.error("Order type validation failed: empty value")
        raise ValueError("order_type is required (MARKET or LIMIT)")

    normalized = order_type.upper()
    if normalized not in {ORDER_TYPE_MARKET, ORDER_TYPE_LIMIT}:
        logger.error("Order type validation failed: %s", order_type)
        raise ValueError("order_type must be 'MARKET' or 'LIMIT'")
    return normalized


def validate_quantity(quantity: float) -> float:
    try:
        qty = float(quantity)
    except (TypeError, ValueError):
        logger.error("Quantity validation failed: %r", quantity)
        raise ValueError("quantity must be a number")

    if qty <= 0:
        logger.error("Quantity validation failed (non-positive): %s", qty)
        raise ValueError("quantity must be a positive number")
    return qty


def validate_price_for_order(order_type: str, price: Optional[float]) -> Optional[float]:
    normalized_type = validate_order_type(order_type)

    if normalized_type == ORDER_TYPE_MARKET:
        return None

    if price is None:
        logger.error("Price validation failed: LIMIT order without price")
        raise ValueError("price is required for LIMIT orders")

    try:
        p = float(price)
    except (TypeError, ValueError):
        logger.error("Price validation failed: %r", price)
        raise ValueError("price must be a number")

    if p <= 0:
        logger.error("Price validation failed (non-positive): %s", p)
        raise ValueError("price must be a positive number")
    return p


def validate_order_params(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
):
    validated_symbol = validate_symbol(symbol)
    validated_side = validate_side(side)
    validated_type = validate_order_type(order_type)
    validated_quantity = validate_quantity(quantity)
    validated_price = validate_price_for_order(validated_type, price)

    return (
        validated_symbol,
        validated_side,
        validated_type,
        validated_quantity,
        validated_price,
    )
