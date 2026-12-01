"""Structured logging setup with per-test memory capture for Allure attachments."""

from __future__ import annotations

import io
import logging
from pathlib import Path
from typing import Optional


_LOG_FORMAT = "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"


def configure_logging(level: str = "INFO", log_file: Optional[Path] = None) -> logging.Logger:
    """Configure root framework logger with console and optional file handlers."""
    root_logger = logging.getLogger("framework")
    root_logger.setLevel(getattr(logging, level.upper(), logging.INFO))

    if not root_logger.handlers:
        formatter = logging.Formatter(_LOG_FORMAT, datefmt=_DATE_FORMAT)
        stream_handler = logging.StreamHandler()
        stream_handler.setFormatter(formatter)
        root_logger.addHandler(stream_handler)

        if log_file is not None:
            log_file.parent.mkdir(parents=True, exist_ok=True)
            file_handler = logging.FileHandler(log_file, encoding="utf-8")
            file_handler.setFormatter(formatter)
            root_logger.addHandler(file_handler)

    return root_logger


def get_logger(name: str) -> logging.Logger:
    """Return a child logger under the 'framework' namespace."""
    configure_logging()
    return logging.getLogger(f"framework.{name}")


class InMemoryLogCapture:
    """Context helper capturing framework logs during a single test for Allure."""

    def __init__(self, level: int = logging.INFO) -> None:
        self._buffer = io.StringIO()
        self._handler = logging.StreamHandler(self._buffer)
        self._handler.setLevel(level)
        self._handler.setFormatter(logging.Formatter(_LOG_FORMAT, datefmt=_DATE_FORMAT))
        self._root = logging.getLogger("framework")

    def start(self) -> None:
        self._root.addHandler(self._handler)

    def stop(self) -> str:
        self._root.removeHandler(self._handler)
        self._handler.flush()
        return self._buffer.getvalue()
