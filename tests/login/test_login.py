import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.enums.users import SAUCE_PASSWORD, SauceUser
from utils.validators.login_validators import assert_login_error, assert_successful_login


@pytest.mark.smoke
def test_valid_login(login_page: LoginPage, inventory_page: InventoryPage) -> None:
    login_page.load()
    login_page.login(SauceUser.STANDARD, SAUCE_PASSWORD)

    assert_successful_login(login_page.page)
    inventory_page.expect_loaded()


@pytest.mark.negative
def test_invalid_login(login_page: LoginPage) -> None:
    login_page.load()
    login_page.login("invalid_user", "invalid_password")

    assert_login_error(login_page, "Username and password do not match")


@pytest.mark.negative
def test_locked_out_user_login(login_page: LoginPage) -> None:
    login_page.load()
    login_page.login(SauceUser.LOCKED_OUT, SAUCE_PASSWORD)

    assert_login_error(login_page, "Sorry, this user has been locked out")
