import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.enums.users import SAUCE_PASSWORD, SauceUser
from utils.helpers.data_helpers import default_checkout_customer
from utils.validators.checkout_validators import assert_checkout_complete, assert_checkout_overview
from utils.validators.inventory_validators import assert_cart_badge_count
from utils.validators.login_validators import assert_successful_login


@pytest.mark.e2e
@pytest.mark.regression
def test_full_end_to_end_purchase_flow(
    login_page: LoginPage,
    inventory_page: InventoryPage,
    cart_page: CartPage,
    checkout_page: CheckoutPage,
) -> None:
    customer = default_checkout_customer()

    login_page.load()
    login_page.login(SauceUser.STANDARD, SAUCE_PASSWORD)
    assert_successful_login(login_page.page)

    inventory_page.add_item_to_cart("Sauce Labs Backpack")
    inventory_page.add_item_to_cart("Sauce Labs Bike Light")
    assert_cart_badge_count(inventory_page, 2)

    inventory_page.go_to_cart()
    cart_page.expect_loaded()
    cart_page.expect_item_count(2)
    cart_page.checkout()

    checkout_page.submit_customer_information(customer.first_name, customer.last_name, customer.postal_code)
    assert_checkout_overview(checkout_page)
    checkout_page.finish_checkout()

    assert_checkout_complete(checkout_page)
