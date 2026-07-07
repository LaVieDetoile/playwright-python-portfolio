import pytest

from pages.inventory_page import InventoryPage
from utils.validators.inventory_validators import assert_cart_badge_count, assert_inventory_loaded


@pytest.mark.smoke
def test_inventory_page_loads(logged_in_inventory: InventoryPage) -> None:
    assert_inventory_loaded(logged_in_inventory)


@pytest.mark.regression
def test_add_item_to_cart(logged_in_inventory: InventoryPage) -> None:
    logged_in_inventory.add_item_to_cart("Sauce Labs Backpack")

    assert_cart_badge_count(logged_in_inventory, 1)


@pytest.mark.regression
def test_cart_badge_updates_correctly(logged_in_inventory: InventoryPage) -> None:
    logged_in_inventory.add_item_to_cart("Sauce Labs Backpack")
    logged_in_inventory.add_item_to_cart("Sauce Labs Bike Light")
    assert_cart_badge_count(logged_in_inventory, 2)

    logged_in_inventory.remove_item_from_cart("Sauce Labs Backpack")
    assert_cart_badge_count(logged_in_inventory, 1)

    logged_in_inventory.remove_item_from_cart("Sauce Labs Bike Light")
    assert_cart_badge_count(logged_in_inventory, 0)
