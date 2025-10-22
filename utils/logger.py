## utils/logger.py

import logging


def get_logger(name: str = __name__) -> logging.Logger:
    """Returns a logger instance with the specified name."""
    return logging.getLogger(name or "demo")
