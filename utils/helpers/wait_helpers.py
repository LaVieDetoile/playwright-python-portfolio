from __future__ import annotations

from playwright.sync_api import Locator, Page, expect


def wait_for_url_contains(page: Page, partial_url: str, timeout: int = 10_000) -> None:
    page.wait_for_url(f"**{partial_url}**", timeout=timeout)


def wait_until_visible(locator: Locator, timeout: int = 10_000) -> None:
    expect(locator).to_be_visible(timeout=timeout)


def assert_text_contains(locator: Locator, expected_text: str) -> None:
    expect(locator).to_contain_text(expected_text)
