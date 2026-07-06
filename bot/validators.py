"""
Validation module for the Trading Bot.

Validates all user inputs before sending requests to Binance.
"""

from __future__ import annotations

import re

from bot.config import VALID_ORDER_TYPES, VALID_SIDES
from bot.exceptions import ValidationError
from bot.logging_config import logger


SYMBOL_PATTERN = re.compile(r"^[A-Z0-9]{5,20}$")


def validate_symbol(symbol: str) -> str:
    """
    Validate trading symbol.

    Example:
        BTCUSDT
        ETHUSDT
    """

    if not symbol:
        logger.error("Trading symbol is empty.")
        raise ValidationError("Trading symbol cannot be empty.")

    symbol = symbol.strip().upper()

    if not SYMBOL_PATTERN.fullmatch(symbol):
        logger.error("Invalid trading symbol: %s", symbol)
        raise ValidationError(
            "Invalid symbol. Example: BTCUSDT"
        )

    return symbol


def validate_side(side: str) -> str:
    """
    Validate order side.
    """

    if not side:
        raise ValidationError("Order side cannot be empty.")

    side = side.strip().upper()

    if side not in VALID_SIDES:
        logger.error("Invalid side: %s", side)
        raise ValidationError(
            f"Side must be one of {', '.join(sorted(VALID_SIDES))}."
        )

    return side


def validate_order_type(order_type: str) -> str:
    """
    Validate order type.
    """

    if not order_type:
        raise ValidationError("Order type cannot be empty.")

    order_type = order_type.strip().upper()

    if order_type not in VALID_ORDER_TYPES:
        logger.error("Invalid order type: %s", order_type)
        raise ValidationError(
            f"Order type must be one of {', '.join(sorted(VALID_ORDER_TYPES))}."
        )

    return order_type


def validate_quantity(quantity: float) -> float:
    """
    Validate order quantity.
    """

    try:
        quantity = float(quantity)
    except (TypeError, ValueError) as exc:
        logger.error("Invalid quantity: %s", quantity)
        raise ValidationError("Quantity must be a valid number.") from exc

    if quantity <= 0:
        logger.error("Quantity must be greater than zero.")
        raise ValidationError("Quantity must be greater than zero.")

    return quantity


def validate_price(
    price: float | None,
    order_type: str,
) -> float | None:
    """
    Validate LIMIT order price.
    """

    if order_type == "MARKET":
        return None

    if price is None:
        raise ValidationError(
            "Price is required for LIMIT orders."
        )

    try:
        price = float(price)
    except (TypeError, ValueError) as exc:
        logger.error("Invalid price: %s", price)
        raise ValidationError("Price must be numeric.") from exc

    if price <= 0:
        raise ValidationError(
            "Price must be greater than zero."
        )

    return price


def validate_inputs(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float | None,
) -> tuple[str, str, str, float, float | None]:
    """
    Validate all user inputs.
    """

    symbol = validate_symbol(symbol)
    side = validate_side(side)
    order_type = validate_order_type(order_type)
    quantity = validate_quantity(quantity)
    price = validate_price(price, order_type)

    logger.info("Input validation successful.")

    return (
        symbol,
        side,
        order_type,
        quantity,
        price,
    )