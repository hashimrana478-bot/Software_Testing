"""Page Object Model for the Login and Authentication page."""

from __future__ import annotations

import allure

from core.base_page import BasePage


class LoginPage(BasePage):
    """Encapsulates interactions with the /login page."""

    URL_PATH = "/login"
    USERNAME_INPUT = "[data-testid='username-input']"
    PASSWORD_INPUT = "[data-testid='password-input']"
    SUBMIT_BUTTON = "[data-testid='login-submit']"
    ERROR_BANNER = "[data-testid='login-error']"
    LOGOUT_LINK = "[data-testid='logout-link']"
    USER_BADGE = "[data-testid='current-user']"

    @allure.step("Open Login page")
    def open(self) -> "LoginPage":
        self.navigate(self.URL_PATH)
        return self

    @allure.step("Log in with username '{username}'")
    def login(self, username: str, password: str) -> "LoginPage":
        self.fill(self.USERNAME_INPUT, username, "Username")
        self.fill(self.PASSWORD_INPUT, password, "Password")
        self.click(self.SUBMIT_BUTTON, "Sign In button")
        return self

    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_BANNER)

    def is_logged_in(self) -> bool:
        return self.is_visible(self.USER_BADGE)

    def get_logged_in_username(self) -> str:
        return self.get_text(self.USER_BADGE)

    @allure.step("Log out current user")
    def logout(self) -> None:
        self.click(self.LOGOUT_LINK, "Logout link")
