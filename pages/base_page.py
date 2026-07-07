from __future__ import annotations

from playwright.sync_api import Locator, Page, expect


class BasePage:
    """Shared Playwright actions used by all page objects."""

    def __init__(self, page: Page) -> None:
        self.page = page

    def open(self, path: str = "/") -> None:
        self.page.goto(path, wait_until="domcontentloaded")

    def get_by_test_id(self, test_id: str) -> Locator:
        return self.page.get_by_test_id(test_id)

    def expect_visible(self, locator: Locator, timeout: int = 10_000) -> None:
        expect(locator).to_be_visible(timeout=timeout)

    def expect_text(self, locator: Locator, expected_text: str) -> None:
        expect(locator).to_have_text(expected_text)

    def click(self, locator: Locator) -> None:
        self.expect_visible(locator)
        locator.click()

    def fill(self, locator: Locator, value: str) -> None:
        self.expect_visible(locator)
        locator.fill(value)
