"""Centralized configuration settings for the Web UI Test Automation Framework."""

from __future__ import annotations

import os
import platform
from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")


def _parse_bool(value: Optional[str], default: bool) -> bool:
    if value is None or value.strip() == "":
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


def _parse_browsers(raw: Optional[str]) -> List[str]:
    if not raw or not raw.strip():
        return ["chromium"]
    cleaned = [b.strip().lower() for b in raw.split(",") if b.strip()]
    if "all" in cleaned:
        return ["chromium", "firefox", "webkit"]
    return cleaned or ["chromium"]


@dataclass(frozen=True)
class Settings:
    """Immutable framework configuration loaded from environment variables."""

    project_root: Path = PROJECT_ROOT
    base_url: str = field(default_factory=lambda: os.getenv("BASE_URL", "").strip())
    browsers: List[str] = field(
        default_factory=lambda: _parse_browsers(os.getenv("TEST_BROWSERS", "chromium"))
    )
    headless: bool = field(default_factory=lambda: _parse_bool(os.getenv("HEADLESS"), True))
    slow_mo_ms: int = field(default_factory=lambda: int(os.getenv("SLOW_MO_MS", "0")))
    default_timeout_ms: int = field(
        default_factory=lambda: int(os.getenv("DEFAULT_TIMEOUT_MS", "10000"))
    )
    viewport_width: int = field(default_factory=lambda: int(os.getenv("VIEWPORT_WIDTH", "1280")))
    viewport_height: int = field(default_factory=lambda: int(os.getenv("VIEWPORT_HEIGHT", "800")))

    # Data sources
    excel_file_path: Path = field(
        default_factory=lambda: PROJECT_ROOT
        / os.getenv("EXCEL_FILE_PATH", "test_data/test_data.xlsx")
    )
    database_url: str = field(
        default_factory=lambda: os.getenv(
            "DATABASE_URL",
            f"sqlite:///{(PROJECT_ROOT / 'test_data' / 'test_data.db').as_posix()}",
        )
    )
    redis_host: str = field(default_factory=lambda: os.getenv("REDIS_HOST", "127.0.0.1"))
    redis_port: int = field(default_factory=lambda: int(os.getenv("REDIS_PORT", "6379")))
    redis_db: int = field(default_factory=lambda: int(os.getenv("REDIS_DB", "0")))
    redis_password: Optional[str] = field(
        default_factory=lambda: os.getenv("REDIS_PASSWORD") or None
    )
    redis_prefix: str = field(default_factory=lambda: os.getenv("REDIS_PREFIX", "st_framework"))

    # Reporting & logs
    allure_results_dir: Path = field(
        default_factory=lambda: PROJECT_ROOT / os.getenv("ALLURE_RESULTS_DIR", "allure-results")
    )
    screenshots_dir: Path = field(
        default_factory=lambda: PROJECT_ROOT
        / os.getenv("SCREENSHOTS_DIR", "reports/screenshots")
    )
    logs_dir: Path = field(
        default_factory=lambda: PROJECT_ROOT / os.getenv("LOGS_DIR", "reports/logs")
    )
    log_level: str = field(default_factory=lambda: os.getenv("LOG_LEVEL", "INFO").upper())

    @property
    def platform_info(self) -> str:
        """Return a human-readable OS and architecture identifier."""
        return f"{platform.system()} {platform.release()} ({platform.machine()})"


_SETTINGS_INSTANCE: Optional[Settings] = None


def get_settings(reload: bool = False) -> Settings:
    """Return the singleton Settings instance."""
    global _SETTINGS_INSTANCE
    if _SETTINGS_INSTANCE is None or reload:
        _SETTINGS_INSTANCE = Settings()
    return _SETTINGS_INSTANCE
