import logging
import os

from src.core.config_loader import load_config


def get_logger(name: str) -> logging.Logger:
    """
    Create and return a configured logger instance.

    Log format:
    [LEVEL] YYYY-MM-DD HH:MM:SS | module | message

    - Log level is read from config/config.ini (log_level)
    - File logging: DEBUG and above
    - Console logging: level from config
    """

    # Load logging level from config
    config = load_config()
    level_str = config.get("log_level", "INFO").upper()
    log_level = getattr(logging, level_str, logging.INFO)

    # Ensure logs directory exists
    os.makedirs("logs", exist_ok=True)

    logger = logging.getLogger(name)
    logger.setLevel(log_level)
    logger.propagate = False

    # Add handlers only once per logger
    if not logger.handlers:
        formatter = logging.Formatter(
            "[%(levelname)s] %(asctime)s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        file_handler = logging.FileHandler(
            "logs/api_framework.log",
            encoding="utf-8",
        )
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(formatter)

        console_handler = logging.StreamHandler()
        console_handler.setLevel(log_level)
        console_handler.setFormatter(formatter)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger
