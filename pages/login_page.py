from __future__ import annotations

from playwright.sync_api import Locator, Page, expect

from pages.base_page import BasePage


class LoginPage(BasePage):
    """Page object for the SauceDemo login page."""

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.username_input: Locator = page.get_by_test_id("username")
        self.password_input: Locator = page.get_by_test_id("password")
        self.login_button: Locator = page.get_by_test_id("login-button")
        self.error_message: Locator = page.get_by_test_id("error")

    def load(self) -> None:
        self.open("/")
        self.expect_visible(self.login_button)

    def login(self, username: str, password: str) -> None:
        self.fill(self.username_input, username)
        self.fill(self.password_input, password)
        self.login_button.click()

    def expect_error(self, expected_message: str) -> None:
        expect(self.error_message).to_contain_text(expected_message)
