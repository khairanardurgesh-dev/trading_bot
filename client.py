import logging
import os
from typing import Optional

from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from dotenv import load_dotenv


logger = logging.getLogger(__name__)


def _configure_logging(level: int = logging.INFO) -> None:
    """
    Configure basic logging for the module if not already configured.
    """
    if not logging.getLogger().handlers:
        logging.basicConfig(
            level=level,
            format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        )


def get_futures_testnet_client(
    api_key: Optional[str] = None,
    api_secret: Optional[str] = None,
) -> Client:
    """
    Create and return a Binance Futures Testnet client.

    - Loads API credentials from environment variables (via .env) if not provided:
      BINANCE_API_KEY, BINANCE_API_SECRET
    - Connects to Binance USDT-M Futures Testnet
    - Raises a RuntimeError with details on failure
    """
    _configure_logging()

    # Load environment variables from .env file if present
    load_dotenv()

    key = api_key or os.getenv("BINANCE_API_KEY")
    secret = api_secret or os.getenv("BINANCE_API_SECRET")

    if not key or not secret:
        logger.error("Missing Binance API credentials in environment or arguments.")
        raise RuntimeError(
            "Binance API credentials not found. "
            "Set BINANCE_API_KEY and BINANCE_API_SECRET in your environment or .env file."
        )

    try:
        client = Client(api_key=key, api_secret=secret, testnet=True)

        # Configure futures testnet base URL
        client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

        # Simple connectivity check
        client.futures_ping()
        logger.info("Successfully connected to Binance Futures Testnet.")
        return client

    except (BinanceAPIException, BinanceRequestException) as exc:
        logger.exception("Failed to connect to Binance Futures Testnet: %s", exc)
        raise RuntimeError(
            f"Failed to connect to Binance Futures Testnet: {exc}"
        ) from exc
