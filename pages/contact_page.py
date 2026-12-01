"""Page Object Model for Contact / Support Form automation."""

from __future__ import annotations

import allure

from core.base_page import BasePage


class ContactPage(BasePage):
    """Encapsulates interactions with the /contact support form."""

    URL_PATH = "/contact"
    NAME_INPUT = "[data-testid='contact-name']"
    EMAIL_INPUT = "[data-testid='contact-email']"
    TOPIC_SELECT = "[data-testid='contact-topic']"
    SUBSCRIBE_CHECKBOX = "[data-testid='contact-subscribe']"
    MESSAGE_INPUT = "[data-testid='contact-message']"
    SUBMIT_BTN = "[data-testid='contact-submit']"
    SUCCESS_BANNER = "[data-testid='contact-success']"
    ERROR_BANNER = "[data-testid='contact-error']"

    @allure.step("Open Contact / Support Form page")
    def open(self) -> "ContactPage":
        self.navigate(self.URL_PATH)
        return self

    @allure.step("Submit contact form for '{name}' ({topic}, priority={priority})")
    def submit_form(
        self,
        name: str,
        email: str,
        topic: str,
        priority: str,
        subscribe: bool,
        message: str,
    ) -> "ContactPage":
        self.fill(self.NAME_INPUT, name, "Contact Name")
        self.fill(self.EMAIL_INPUT, email, "Contact Email")
        self.select_option(self.TOPIC_SELECT, topic, "Support Topic")
        self.click(f"[data-testid='priority-{priority.lower()}']", f"Priority {priority}")
        self.set_checkbox(self.SUBSCRIBE_CHECKBOX, subscribe, "Subscribe to updates")
        self.fill(self.MESSAGE_INPUT, message, "Message")
        self.click(self.SUBMIT_BTN, "Submit Support Ticket button")
        return self

    def get_success_message(self) -> str:
        return self.get_text(self.SUCCESS_BANNER)

    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_BANNER)
