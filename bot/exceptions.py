"""
Custom exception classes for the Trading Bot.

These exceptions provide meaningful error handling throughout the
application and make debugging easier.
"""


class TradingBotError(Exception):
    """
    Base exception class for all Trading Bot errors.
    """

    def __init__(self, message: str):
        super().__init__(message)


class ValidationError(TradingBotError):
    """
    Raised when user input validation fails.
    """


class ConfigurationError(TradingBotError):
    """
    Raised when application configuration is invalid.
    """


class AuthenticationError(TradingBotError):
    """
    Raised when Binance API authentication fails.
    """


class BinanceConnectionError(TradingBotError):
    """
    Raised when the application cannot connect to Binance.
    """


class OrderPlacementError(TradingBotError):
    """
    Raised when an order cannot be placed.
    """


class APIRequestError(TradingBotError):
    """
    Raised when Binance returns an API-related error.
    """


class NetworkError(TradingBotError):
    """
    Raised for network issues such as timeouts or connection failures.
    """