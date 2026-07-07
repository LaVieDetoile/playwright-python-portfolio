from __future__ import annotations

import re

from playwright.sync_api import Page, expect

from pages.login_page import LoginPage


def assert_successful_login(page: Page) -> None:
    expect(page).to_have_url(re.compile(r".*/inventory\.html$"))
    expect(page.get_by_test_id("title")).to_have_text("Products")


def assert_login_error(login_page: LoginPage, expected_message: str) -> None:
    login_page.expect_error(expected_message)
