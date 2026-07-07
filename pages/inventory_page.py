from __future__ import annotations

from playwright.sync_api import Locator, Page, expect

from pages.base_page import BasePage
from utils.enums.sort_options import SortOption


class InventoryPage(BasePage):
    """Page object for product inventory interactions."""

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.title: Locator = page.get_by_test_id("title")
        self.inventory_items: Locator = page.locator("[data-test='inventory-item']")
        self.cart_link: Locator = page.get_by_test_id("shopping-cart-link")
        self.cart_badge: Locator = page.get_by_test_id("shopping-cart-badge")
        self.sort_dropdown: Locator = page.get_by_test_id("product-sort-container")

    def expect_loaded(self) -> None:
        expect(self.title).to_have_text("Products")
        expect(self.inventory_items).to_have_count(6)

    def item_by_name(self, item_name: str) -> Locator:
        return self.inventory_items.filter(has_text=item_name)

    def add_item_to_cart(self, item_name: str) -> None:
        self.item_by_name(item_name).get_by_role("button", name="Add to cart").click()

    def remove_item_from_cart(self, item_name: str) -> None:
        self.item_by_name(item_name).get_by_role("button", name="Remove").click()

    def go_to_cart(self) -> None:
        self.cart_link.click()

    def sort_by(self, option: SortOption) -> None:
        self.sort_dropdown.select_option(option.value)

    def product_names(self) -> list[str]:
        return self.page.get_by_test_id("inventory-item-name").all_inner_texts()

    def product_prices(self) -> list[float]:
        raw_prices = self.page.get_by_test_id("inventory-item-price").all_inner_texts()
        return [float(price.replace("$", "")) for price in raw_prices]
