import logging
from logging import Logger
from typing import Optional


def configure_logging(
    log_file: str = "bot.log",
    level: int = logging.INFO,
) -> Logger:
    """
    Configure application-wide logging for the trading bot.

    - Logs to the specified file (default: bot.log)
    - Includes timestamp, logger name, level, and message
    - Uses INFO as the default minimum log level
    """
    logger = logging.getLogger()

    if logger.handlers:
        return logger

    logger.setLevel(level)

    formatter = logging.Formatter(
        fmt="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    file_handler = logging.FileHandler(log_file)
    file_handler.setLevel(level)
    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    return logger
