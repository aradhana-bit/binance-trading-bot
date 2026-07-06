"""
Command Line Interface (CLI) for the Binance Futures Trading Bot.
"""

from __future__ import annotations

import argparse
import sys

from bot.logging_config import logger
from bot.orders import OrderManager
from bot.utils import error, success


def create_parser() -> argparse.ArgumentParser:
    """
    Create and configure the CLI argument parser.

    Returns:
        argparse.ArgumentParser
    """

    parser = argparse.ArgumentParser(
        prog="Trading Bot",
        description="Binance Futures Testnet Trading Bot",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )

    parser.add_argument(
        "--symbol",
        required=True,
        help="Trading symbol (Example: BTCUSDT)",
    )

    parser.add_argument(
        "--side",
        required=True,
        choices=["BUY", "SELL"],
        help="Order side",
    )

    parser.add_argument(
        "--type",
        required=True,
        choices=["MARKET", "LIMIT"],
        help="Order type",
    )

    parser.add_argument(
        "--quantity",
        required=True,
        type=float,
        help="Order quantity",
    )

    parser.add_argument(
        "--price",
        type=float,
        default=None,
        help="Limit order price (Required only for LIMIT orders)",
    )

    return parser


def run() -> None:
    """
    Execute the Trading Bot.
    """

    parser = create_parser()
    args = parser.parse_args()

    # LIMIT orders require price
    if args.type == "LIMIT" and args.price is None:
        parser.error("--price is required when order type is LIMIT.")

    logger.info("Trading Bot started.")

    try:
        manager = OrderManager()

        manager.place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price,
        )

        success("Trade execution completed successfully.")

    except Exception as exc:
        logger.exception("Trading Bot execution failed.")
        error(str(exc))
        sys.exit(1)