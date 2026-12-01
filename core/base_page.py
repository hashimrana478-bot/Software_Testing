"""Base Page Object implementing reusable Playwright UI actions and Allure tracing."""

from __future__ import annotations

from pathlib import Path
import re
from typing import Optional

import allure
from playwright.sync_api import Locator, Page, expect

from config import get_logger, get_settings


class BasePage:
    """Base class for all Page Object Model (POM) classes."""

    def __init__(self, page: Page, base_url: str = "") -> None:
        self.page = page
        self.base_url = base_url.rstrip("/")
        self.logger = get_logger(self.__class__.__name__)

    def navigate(self, path: str = "/") -> None:
        """Navigate to a relative path or full URL."""
        target = path if path.startswith("http") else f"{self.base_url}{path}"
        with allure.step(f"Navigate to {target}"):
            self.logger.info("Navigating to %s", target)
            self.page.goto(target, wait_until="domcontentloaded")

    def locator(self, selector: str) -> Locator:
        """Return a Playwright Locator for the given selector."""
        return self.page.locator(selector)

    def click(self, selector: str, description: Optional[str] = None) -> None:
        """Wait for an element and click it."""
        label = description or selector
        with allure.step(f"Click {label}"):
            self.logger.info("Clicking: %s", label)
            loc = self.locator(selector)
            loc.wait_for(state="visible")
            loc.click()

    def fill(self, selector: str, value: str, description: Optional[str] = None) -> None:
        """Clear and fill a form input field."""
        label = description or selector
        display = "***" if "password" in label.lower() else value
        with allure.step(f"Fill {label} with '{display}'"):
            self.logger.info("Filling %s with '%s'", label, display)
            loc = self.locator(selector)
            loc.wait_for(state="visible")
            loc.fill(value)

    def select_option(self, selector: str, value: str, description: Optional[str] = None) -> None:
        """Select an option by value or label in a <select> dropdown."""
        label = description or selector
        with allure.step(f"Select '{value}' in {label}"):
            self.logger.info("Selecting '%s' in %s", value, label)
            loc = self.locator(selector)
            loc.wait_for(state="visible")
            loc.select_option(value)

    def set_checkbox(self, selector: str, checked: bool, description: Optional[str] = None) -> None:
        """Ensure a checkbox matches the desired checked state."""
        label = description or selector
        with allure.step(f"Set checkbox {label} -> {checked}"):
            self.logger.info("Setting checkbox %s to %s", label, checked)
            loc = self.locator(selector)
            loc.wait_for(state="visible")
            if checked:
                loc.check()
            else:
                loc.uncheck()

    def get_text(self, selector: str) -> str:
        """Return trimmed text content of a visible element."""
        loc = self.locator(selector).first
        loc.wait_for(state="visible")
        return (loc.inner_text() or "").strip()

    def is_visible(self, selector: str) -> bool:
        """Check whether an element is currently visible."""
        return self.locator(selector).first.is_visible()

    def assert_url_contains(self, fragment: str) -> None:
        """Assert that the current page URL contains the expected fragment."""
        with allure.step(f"Verify URL contains '{fragment}'"):
            expect(self.page).to_have_url(re.compile(f".*{re.escape(fragment)}.*"))

    def capture_screenshot(self, name: str = "screenshot") -> Path:
        """Capture a full-page PNG screenshot and attach it to Allure."""
        settings = get_settings()
        settings.screenshots_dir.mkdir(parents=True, exist_ok=True)
        safe_name = "".join(c if c.isalnum() or c in ("-", "_") else "_" for c in name)
        file_path = settings.screenshots_dir / f"{safe_name}.png"
        png_bytes = self.page.screenshot(path=str(file_path), full_page=True)
        allure.attach(png_bytes, name=name, attachment_type=allure.attachment_type.PNG)
        self.logger.info("Captured screenshot: %s", file_path)
        return file_path
