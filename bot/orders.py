"""
Order management module.

Handles Market and Limit order placement for Binance Futures Testnet.
"""

from __future__ import annotations

from typing import Any

from binance.enums import (
    ORDER_TYPE_LIMIT,
    ORDER_TYPE_MARKET,
    SIDE_BUY,
    SIDE_SELL,
    TIME_IN_FORCE_GTC,
)

from bot.client import BinanceClient
from bot.exceptions import OrderPlacementError
from bot.logging_config import logger
from bot.utils import (
    print_order_summary,
    show_spinner,
    success,
)
from bot.validators import validate_inputs


class OrderManager:
    """
    Handles all Binance Futures order operations.
    """

    def __init__(self) -> None:
        self.client = BinanceClient()

    @staticmethod
    def _convert_side(side: str) -> str:
        """
        Convert BUY/SELL string into Binance enum.
        """
        return SIDE_BUY if side.upper() == "BUY" else SIDE_SELL

    def place_market_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
    ) -> dict[str, Any]:
        """
        Place a MARKET order.
        """

        logger.info("Preparing MARKET order.")

        response = self.client.place_order(
            symbol=symbol,
            side=self._convert_side(side),
            type=ORDER_TYPE_MARKET,
            quantity=quantity,
        )

        return response

    def place_limit_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        price: float,
    ) -> dict[str, Any]:
        """
        Place a LIMIT order.
        """

        logger.info("Preparing LIMIT order.")

        response = self.client.place_order(
            symbol=symbol,
            side=self._convert_side(side),
            type=ORDER_TYPE_LIMIT,
            quantity=quantity,
            price=price,
            timeInForce=TIME_IN_FORCE_GTC,
        )

        return response

    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: float | None = None,
    ) -> dict[str, Any]:
        """
        Validate user input and place an order.

        Returns:
            Binance API response.
        """

        symbol, side, order_type, quantity, price = validate_inputs(
            symbol,
            side,
            order_type,
            quantity,
            price,
        )

        show_spinner("Submitting order to Binance Futures...")

        try:

            if order_type == "MARKET":

                response = self.place_market_order(
                    symbol=symbol,
                    side=side,
                    quantity=quantity,
                )

            else:

                response = self.place_limit_order(
                    symbol=symbol,
                    side=side,
                    quantity=quantity,
                    price=price,
                )

            logger.info("Order successfully placed.")

            print_order_summary(response)

            success("Order placed successfully!")

            return response

        except Exception as exc:

            logger.exception("Order placement failed.")

            raise OrderPlacementError(
                f"Failed to place order: {exc}"
            ) from exc