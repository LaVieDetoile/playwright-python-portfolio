import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from utils.helpers.data_helpers import default_checkout_customer
from utils.validators.checkout_validators import (
    assert_checkout_complete,
    assert_checkout_overview,
    assert_required_field_validation,
)


@pytest.mark.negative
def test_checkout_required_field_validation(
    logged_in_inventory: InventoryPage,
    cart_page: CartPage,
    checkout_page: CheckoutPage,
) -> None:
    logged_in_inventory.add_item_to_cart("Sauce Labs Backpack")
    logged_in_inventory.go_to_cart()
    cart_page.checkout()
    checkout_page.expect_information_step()

    checkout_page.continue_without_information()

    assert_required_field_validation(checkout_page, "First Name is required")


@pytest.mark.smoke
@pytest.mark.regression
def test_successful_checkout(
    logged_in_inventory: InventoryPage,
    cart_page: CartPage,
    checkout_page: CheckoutPage,
) -> None:
    customer = default_checkout_customer()
    logged_in_inventory.add_item_to_cart("Sauce Labs Backpack")
    logged_in_inventory.go_to_cart()
    cart_page.checkout()

    checkout_page.submit_customer_information(customer.first_name, customer.last_name, customer.postal_code)
    assert_checkout_overview(checkout_page)
    checkout_page.finish_checkout()

    assert_checkout_complete(checkout_page)
