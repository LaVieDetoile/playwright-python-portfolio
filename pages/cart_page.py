from __future__ import annotations

from playwright.sync_api import Locator, Page, expect

from pages.base_page import BasePage


class CartPage(BasePage):
    """Page object for the shopping cart."""

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.title: Locator = page.get_by_test_id("title")
        self.cart_items: Locator = page.get_by_test_id("inventory-item")
        self.checkout_button: Locator = page.get_by_test_id("checkout")
        self.continue_shopping_button: Locator = page.get_by_test_id("continue-shopping")

    def expect_loaded(self) -> None:
        expect(self.title).to_have_text("Your Cart")

    def expect_item_count(self, expected_count: int) -> None:
        expect(self.cart_items).to_have_count(expected_count)

    def expect_item_visible(self, item_name: str) -> None:
        expect(self.cart_items.filter(has_text=item_name)).to_be_visible()

    def remove_item(self, item_name: str) -> None:
        self.cart_items.filter(has_text=item_name).get_by_role("button", name="Remove").click()

    def checkout(self) -> None:
        self.checkout_button.click()
