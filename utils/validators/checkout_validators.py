from __future__ import annotations

from pages.checkout_page import CheckoutPage


def assert_required_field_validation(checkout_page: CheckoutPage, expected_message: str) -> None:
    checkout_page.expect_error(expected_message)


def assert_checkout_overview(checkout_page: CheckoutPage) -> None:
    checkout_page.expect_overview_step()


def assert_checkout_complete(checkout_page: CheckoutPage) -> None:
    checkout_page.expect_complete()
