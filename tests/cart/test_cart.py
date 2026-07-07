import pytest

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from utils.validators.inventory_validators import assert_cart_badge_count


@pytest.mark.regression
def test_remove_item_from_cart(logged_in_inventory: InventoryPage, cart_page: CartPage) -> None:
    logged_in_inventory.add_item_to_cart("Sauce Labs Backpack")
    logged_in_inventory.go_to_cart()
    cart_page.expect_loaded()
    cart_page.expect_item_visible("Sauce Labs Backpack")

    cart_page.remove_item("Sauce Labs Backpack")

    cart_page.expect_item_count(0)


@pytest.mark.regression
def test_cart_badge_updates_after_cart_removal(
    logged_in_inventory: InventoryPage, cart_page: CartPage
) -> None:
    logged_in_inventory.add_item_to_cart("Sauce Labs Backpack")
    logged_in_inventory.add_item_to_cart("Sauce Labs Bike Light")
    assert_cart_badge_count(logged_in_inventory, 2)

    logged_in_inventory.go_to_cart()
    cart_page.remove_item("Sauce Labs Backpack")

    assert_cart_badge_count(logged_in_inventory, 1)
