import logging
import os
from logging.handlers import RotatingFileHandler

from colorama import Fore, Style, init
from src.core.config_loader import load_config

init(autoreset=True)


class ColoredFormatter(logging.Formatter):
    COLORS = {
        logging.DEBUG: Fore.CYAN,
        logging.INFO: Fore.GREEN,
        logging.WARNING: Fore.YELLOW,
        logging.ERROR: Fore.RED,
        logging.CRITICAL: Fore.RED + Style.BRIGHT,
    }

    def format(self, record: logging.LogRecord) -> str:
        color = self.COLORS.get(record.levelno, "")
        message = super().format(record)
        return f"{color}{message}{Style.RESET_ALL}"


class MaxLevelFilter(logging.Filter):
    def __init__(self, max_level: int):
        super().__init__()
        self.max_level = max_level

    def filter(self, record: logging.LogRecord) -> bool:
        return record.levelno <= self.max_level


def get_logger(name: str) -> logging.Logger:
    config = load_config()
    level_str = config.get("log_level", "INFO").upper()
    log_level = getattr(logging, level_str, logging.INFO)

    os.makedirs("logs", exist_ok=True)

    logger = logging.getLogger(name)
    logger.setLevel(log_level)
    logger.propagate = False

    if not logger.handlers:
        formatter = logging.Formatter(
            "[%(levelname)s] %(asctime)s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        # 🔹 General log (DEBUG → WARNING)
        general_handler = RotatingFileHandler(
            "logs/api_framework.log",
            maxBytes=1_048_576,      # 1 MB
            backupCount=5,
            encoding="utf-8",
        )
        general_handler.setLevel(logging.DEBUG)
        general_handler.setFormatter(formatter)
        general_handler.addFilter(MaxLevelFilter(logging.WARNING))

        # 🔹 Error log (ERROR → CRITICAL)
        error_handler = RotatingFileHandler(
            "logs/errors.log",
            maxBytes=1_048_576,      # 1 MB
            backupCount=5,
            encoding="utf-8",
        )
        error_handler.setLevel(logging.ERROR)
        error_handler.setFormatter(formatter)

        # 🔹 Console (colorized)
        console_handler = logging.StreamHandler()
        console_handler.setLevel(log_level)
        console_handler.setFormatter(
            ColoredFormatter(
                "[%(levelname)s] %(asctime)s | %(name)s | %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S",
            )
        )

        logger.addHandler(general_handler)
        logger.addHandler(error_handler)
        logger.addHandler(console_handler)

    return logger
