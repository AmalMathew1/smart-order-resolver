"""
Structured JSON logging for SmartOrderResolver.

Uses python-json-logger to output structured JSON log lines,
making logs easy to parse in production monitoring systems.

Usage:
    from app.utils.logger import get_logger

    logger = get_logger(__name__)
    logger.info("Processing complaint", extra={"complaint_id": "abc-123"})
"""

import logging
import sys
from typing import Optional

from pythonjsonlogger import jsonlogger

_CONFIGURED = False


def _configure_root_logger(log_level: str = "INFO") -> None:
    """
    Configure the root logger with JSON formatting.

    Called once on first get_logger() invocation. Subsequent calls
    are no-ops to avoid duplicate handlers.
    """
    global _CONFIGURED
    if _CONFIGURED:
        return

    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, log_level.upper(), logging.INFO))

    handler = logging.StreamHandler(sys.stdout)
    formatter = jsonlogger.JsonFormatter(
        fmt="%(asctime)s %(name)s %(levelname)s %(message)s",
        datefmt="%Y-%m-%dT%H:%M:%S",
    )
    handler.setFormatter(formatter)

    root_logger.addHandler(handler)
    _CONFIGURED = True


def get_logger(
    name: str,
    log_level: Optional[str] = None,
) -> logging.Logger:
    """
    Get a named logger with JSON formatting.

    Args:
        name: Logger name, typically __name__ of the calling module.
        log_level: Optional override for log level. If not provided,
                   reads from LOG_LEVEL env var (default: INFO).

    Returns:
        A configured logging.Logger instance.
    """
    import os
    level = log_level or os.environ.get("LOG_LEVEL", "INFO")
    _configure_root_logger(level)
    return logging.getLogger(name)
