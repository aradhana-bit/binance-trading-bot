"""
Utility functions for the Trading Bot.
"""

from __future__ import annotations

import time
from datetime import datetime
from functools import wraps
from typing import Any, Callable

from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.table import Table

from bot.config import MAX_RETRIES

console = Console()


def retry(max_retries: int = MAX_RETRIES, delay: int = 2):
    """
    Retry a function if it raises an exception.

    Args:
        max_retries: Number of retry attempts.
        delay: Delay between retries in seconds.

    Returns:
        Decorated function.
    """

    def decorator(func: Callable):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None

            for attempt in range(1, max_retries + 1):
                try:
                    return func(*args, **kwargs)

                except Exception as exc:
                    last_exception = exc

                    if attempt == max_retries:
                        raise

                    console.print(
                        f"[yellow]Retry {attempt}/{max_retries} "
                        f"after error:[/yellow] {exc}"
                    )

                    time.sleep(delay)

            raise last_exception

        return wrapper

    return decorator


def success(message: str) -> None:
    """Display a success message."""
    console.print(f"[bold green]✔ {message}[/bold green]")


def error(message: str) -> None:
    """Display an error message."""
    console.print(f"[bold red]✖ {message}[/bold red]")


def warning(message: str) -> None:
    """Display a warning message."""
    console.print(f"[bold yellow]⚠ {message}[/bold yellow]")


def info(message: str) -> None:
    """Display an informational message."""
    console.print(f"[cyan]{message}[/cyan]")


def format_timestamp(timestamp: int | None) -> str:
    """
    Convert Binance timestamp (milliseconds)
    into a readable datetime string.
    """

    if timestamp is None:
        return "N/A"

    return datetime.fromtimestamp(
        timestamp / 1000
    ).strftime("%Y-%m-%d %H:%M:%S")


def show_spinner(message: str = "Processing...") -> None:
    """
    Display a loading spinner.
    """

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        transient=True,
    ) as progress:
        progress.add_task(description=message, total=None)
        time.sleep(1)


def print_order_summary(order: dict[str, Any]) -> None:
    """
    Display order details in a Rich table.
    """

    table = Table(title="Order Summary")

    table.add_column("Field", style="cyan", no_wrap=True)
    table.add_column("Value", style="green")

    table.add_row("Symbol", str(order.get("symbol", "N/A")))
    table.add_row("Side", str(order.get("side", "N/A")))
    table.add_row("Order Type", str(order.get("type", "N/A")))
    table.add_row("Quantity", str(order.get("origQty", "N/A")))
    table.add_row(
        "Price",
        str(order.get("price") or "MARKET"),
    )
    table.add_row("Order ID", str(order.get("orderId", "N/A")))
    table.add_row("Status", str(order.get("status", "N/A")))
    table.add_row(
        "Executed Quantity",
        str(order.get("executedQty", "0")),
    )
    table.add_row(
        "Average Price",
        str(order.get("avgPrice", "N/A")),
    )
    table.add_row(
        "Timestamp",
        format_timestamp(order.get("updateTime")),
    )

    console.print(table)