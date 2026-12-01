"""Unit tests for configuration settings and BrowserFactory."""

from __future__ import annotations

import pytest

from config import get_settings
from core.browser_factory import SUPPORTED_BROWSERS, BrowserFactory


@pytest.mark.unit
def test_settings_defaults_loaded() -> None:
    settings = get_settings(reload=True)
    assert "chromium" in settings.browsers
    assert settings.default_timeout_ms > 0
    assert settings.platform_info


@pytest.mark.unit
@pytest.mark.parametrize(
    "raw,expected",
    [
        ("chromium", "chromium"),
        ("chrome", "chromium"),
        ("FIREFOX", "firefox"),
        ("ff", "firefox"),
        ("webkit", "webkit"),
        ("safari", "webkit"),
    ],
)
def test_browser_factory_normalizes_supported_names(raw: str, expected: str) -> None:
    assert BrowserFactory.normalize_browser_name(raw) == expected
    assert expected in SUPPORTED_BROWSERS


@pytest.mark.unit
def test_browser_factory_rejects_unknown_browser() -> None:
    with pytest.raises(ValueError, match="Unsupported browser"):
        BrowserFactory.normalize_browser_name("opera_mini")
