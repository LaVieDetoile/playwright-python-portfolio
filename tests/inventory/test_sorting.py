import pytest

from pages.inventory_page import InventoryPage
from utils.enums.sort_options import SortOption
from utils.validators.inventory_validators import (
    assert_names_sorted_ascending,
    assert_names_sorted_descending,
    assert_prices_sorted_ascending,
    assert_prices_sorted_descending,
)


@pytest.mark.regression
def test_sort_products_by_name_a_to_z(logged_in_inventory: InventoryPage) -> None:
    logged_in_inventory.sort_by(SortOption.NAME_A_TO_Z)

    assert_names_sorted_ascending(logged_in_inventory.product_names())


@pytest.mark.regression
def test_sort_products_by_name_z_to_a(logged_in_inventory: InventoryPage) -> None:
    logged_in_inventory.sort_by(SortOption.NAME_Z_TO_A)

    assert_names_sorted_descending(logged_in_inventory.product_names())


@pytest.mark.regression
def test_sort_products_by_price_low_to_high(logged_in_inventory: InventoryPage) -> None:
    logged_in_inventory.sort_by(SortOption.PRICE_LOW_TO_HIGH)

    assert_prices_sorted_ascending(logged_in_inventory.product_prices())


@pytest.mark.regression
def test_sort_products_by_price_high_to_low(logged_in_inventory: InventoryPage) -> None:
    logged_in_inventory.sort_by(SortOption.PRICE_HIGH_TO_LOW)

    assert_prices_sorted_descending(logged_in_inventory.product_prices())
