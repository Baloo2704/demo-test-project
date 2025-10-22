# utils/logging_config.py

import logging
import sys


def setup_logging(level=logging.INFO):
    """Sets up the logging configuration for the application."""
    logger = logging.getLogger()
    if logger.handlers:
        return  # Logging is already configured
    logger.setLevel(level)

    handler = logging.StreamHandler(sys.stdout)
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    handler.setFormatter(formatter)
    logger.addHandler(handler)