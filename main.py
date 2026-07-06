"""
Main entry point for the Binance Futures Trading Bot.
"""

from __future__ import annotations

import sys

from bot.cli import run
from bot.logging_config import logger


def main() -> None:
    """
    Start the Trading Bot application.
    """

    logger.info("=" * 60)
    logger.info("Starting Binance Futures Trading Bot")

    try:
        run()

    except KeyboardInterrupt:
        logger.warning("Application interrupted by user.")
        print("\nApplication terminated by user.")
        sys.exit(0)

    except Exception as exc:
        logger.exception("Unexpected application error.")
        print(f"\nUnexpected Error: {exc}")
        sys.exit(1)

    finally:
        logger.info("Application closed.")
        logger.info("=" * 60)


if __name__ == "__main__":
    main()