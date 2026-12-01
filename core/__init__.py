"""Core framework exports."""

from core.base_page import BasePage
from core.browser_factory import SUPPORTED_BROWSERS, BrowserFactory, BrowserSession

__all__ = [
    "BasePage",
    "BrowserFactory",
    "BrowserSession",
    "SUPPORTED_BROWSERS",
]
