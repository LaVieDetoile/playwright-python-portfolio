from __future__ import annotations

from playwright.sync_api import expect

from pages.inventory_page import InventoryPage


def assert_inventory_loaded(inventory_page: InventoryPage) -> None:
    inventory_page.expect_loaded()


def assert_cart_badge_count(inventory_page: InventoryPage, expected_count: int) -> None:
    if expected_count == 0:
        expect(inventory_page.cart_badge).to_have_count(0)
    else:
        expect(inventory_page.cart_badge).to_have_text(str(expected_count))


def assert_names_sorted_ascending(names: list[str]) -> None:
    assert names == sorted(names), f"Expected product names A-Z, got {names}"


def assert_names_sorted_descending(names: list[str]) -> None:
    assert names == sorted(names, reverse=True), f"Expected product names Z-A, got {names}"


def assert_prices_sorted_ascending(prices: list[float]) -> None:
    assert prices == sorted(prices), f"Expected prices low-high, got {prices}"


def assert_prices_sorted_descending(prices: list[float]) -> None:
    assert prices == sorted(prices, reverse=True), f"Expected prices high-low, got {prices}"
