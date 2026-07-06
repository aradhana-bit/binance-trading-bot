"""
Binance Futures Testnet Client.

Handles:
- Authentication
- Connection
- Order placement
- Logging
- Error handling
"""

from __future__ import annotations

from typing import Any

from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException

from bot.config import (
    API_KEY,
    API_SECRET,
    BINANCE_TESTNET_URL,
)
from bot.exceptions import (
    AuthenticationError,
    BinanceConnectionError,
)
from bot.logging_config import logger
from bot.utils import retry


class BinanceClient:
    """
    Wrapper around python-binance Futures Testnet client.
    """

    def __init__(self) -> None:
        self.client = self._create_client()

    @retry()
    def _create_client(self) -> Client:
        """
        Create and authenticate the Binance client.
        """

        try:
            logger.info("Connecting to Binance Futures Testnet...")

            client = Client(
                api_key=API_KEY,
                api_secret=API_SECRET,
            )

            # Configure Futures Testnet endpoint
            client.FUTURES_URL = BINANCE_TESTNET_URL

            # Verify credentials
            client.futures_account()

            logger.info("Authentication successful.")

            return client

        except BinanceAPIException as exc:
            logger.exception("Authentication failed.")
            raise AuthenticationError(exc.message) from exc

        except BinanceRequestException as exc:
            logger.exception("Unable to connect to Binance.")
            raise BinanceConnectionError(str(exc)) from exc

        except Exception as exc:
            logger.exception("Unexpected connection error.")
            raise BinanceConnectionError(str(exc)) from exc

    @retry()
    def place_order(self, **kwargs: Any) -> dict:
        """
        Place a Futures order.

        Returns:
            Binance API response.
        """

        logger.info("Order Request: %s", kwargs)

        try:
            response = self.client.futures_create_order(**kwargs)

            logger.info("Order Response: %s", response)

            return response

        except BinanceAPIException:
            logger.exception("Binance API returned an error.")
            raise

        except BinanceRequestException:
            logger.exception("Network request failed.")
            raise

    def ping(self) -> bool:
        """
        Check Binance connectivity.
        """

        try:
            self.client.ping()
            return True

        except Exception:
            logger.exception("Ping failed.")
            return False

    def server_time(self) -> dict:
        """
        Return Binance server time.
        """

        return self.client.get_server_time()

    def exchange_info(self) -> dict:
        """
        Return Futures exchange information.
        """

        return self.client.futures_exchange_info()