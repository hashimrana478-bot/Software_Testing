"""Factory Pattern for launching cross-browser Playwright browser instances."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict

from playwright.sync_api import Browser, BrowserContext, BrowserType, Page, Playwright

from config import Settings, get_logger, get_settings

logger = get_logger("browser_factory")

SUPPORTED_BROWSERS = ("chromium", "firefox", "webkit")


@dataclass
class BrowserSession:
    """Container holding an active Playwright Browser, Context, and Page."""

    browser_name: str
    browser: Browser
    context: BrowserContext
    page: Page

    def close(self) -> None:
        """Close page, context, and browser cleanly."""
        for resource, name in (
            (self.page, "page"),
            (self.context, "context"),
            (self.browser, "browser"),
        ):
            try:
                resource.close()
            except Exception as exc:  # pragma: no cover - defensive cleanup
                logger.warning("Failed closing %s cleanly: %s", name, exc)


class BrowserFactory:
    """Creates Playwright browser instances across Chromium, Firefox, and WebKit."""

    _ALIASES: Dict[str, str] = {
        "chrome": "chromium",
        "chromium": "chromium",
        "firefox": "firefox",
        "ff": "firefox",
        "webkit": "webkit",
        "safari": "webkit",
    }

    @classmethod
    def normalize_browser_name(cls, browser_name: str) -> str:
        """Normalize user-supplied browser name or raise ValueError if unsupported."""
        key = browser_name.strip().lower()
        normalized = cls._ALIASES.get(key)
        if not normalized:
            supported = ", ".join(SUPPORTED_BROWSERS)
            raise ValueError(
                f"Unsupported browser '{browser_name}'. Supported browsers: {supported}"
            )
        return normalized

    @classmethod
    def create_session(
        cls,
        playwright: Playwright,
        browser_name: str = "chromium",
        settings: Settings | None = None,
        headless: bool | None = None,
    ) -> BrowserSession:
        """Launch the requested browser, open a configured context and page."""
        cfg = settings or get_settings()
        target = cls.normalize_browser_name(browser_name)
        is_headless = cfg.headless if headless is None else headless

        browser_type: BrowserType = getattr(playwright, target)
        logger.info(
            "Launching %s (headless=%s, platform=%s)",
            target,
            is_headless,
            cfg.platform_info,
        )
        browser = browser_type.launch(headless=is_headless, slow_mo=cfg.slow_mo_ms)
        context = browser.new_context(
            viewport={"width": cfg.viewport_width, "height": cfg.viewport_height}
        )
        context.set_default_timeout(cfg.default_timeout_ms)
        page = context.new_page()
        return BrowserSession(
            browser_name=target,
            browser=browser,
            context=context,
            page=page,
        )
