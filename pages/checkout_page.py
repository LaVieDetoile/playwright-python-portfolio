from __future__ import annotations

from playwright.sync_api import Locator, Page, expect

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Page object for checkout information, overview, and completion screens."""

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.title: Locator = page.get_by_test_id("title")
        self.first_name_input: Locator = page.get_by_test_id("firstName")
        self.last_name_input: Locator = page.get_by_test_id("lastName")
        self.postal_code_input: Locator = page.get_by_test_id("postalCode")
        self.continue_button: Locator = page.get_by_test_id("continue")
        self.finish_button: Locator = page.get_by_test_id("finish")
        self.error_message: Locator = page.get_by_test_id("error")
        self.complete_header: Locator = page.get_by_test_id("complete-header")
        self.complete_text: Locator = page.get_by_test_id("complete-text")
        self.summary_total: Locator = page.get_by_test_id("total-label")

    def expect_information_step(self) -> None:
        expect(self.title).to_have_text("Checkout: Your Information")

    def submit_customer_information(self, first_name: str, last_name: str, postal_code: str) -> None:
        self.fill(self.first_name_input, first_name)
        self.fill(self.last_name_input, last_name)
        self.fill(self.postal_code_input, postal_code)
        self.continue_button.click()

    def continue_without_information(self) -> None:
        self.continue_button.click()

    def expect_error(self, expected_message: str) -> None:
        expect(self.error_message).to_contain_text(expected_message)

    def expect_overview_step(self) -> None:
        expect(self.title).to_have_text("Checkout: Overview")
        expect(self.summary_total).to_be_visible()

    def finish_checkout(self) -> None:
        self.finish_button.click()

    def expect_complete(self) -> None:
        expect(self.title).to_have_text("Checkout: Complete!")
        expect(self.complete_header).to_have_text("Thank you for your order!")
        expect(self.complete_text).to_contain_text("Your order has been dispatched")
