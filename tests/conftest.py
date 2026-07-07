from __future__ import annotations

import os
from pathlib import Path

import pytest
from dotenv import load_dotenv
from playwright.sync_api import Browser, BrowserContext, Page, Playwright

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.enums.users import SAUCE_PASSWORD, SauceUser

load_dotenv()

BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com")
RESULTS_DIR = Path("test_results")
SCREENSHOTS_DIR = RESULTS_DIR / "screenshots"
VIDEOS_DIR = RESULTS_DIR / "videos"
TRACES_DIR = RESULTS_DIR / "traces"


def pytest_configure(config: pytest.Config) -> None:
    for directory in (SCREENSHOTS_DIR, VIDEOS_DIR, TRACES_DIR):
        directory.mkdir(parents=True, exist_ok=True)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo[object]):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


@pytest.fixture(autouse=True)
def configure_test_id_attribute(playwright: Playwright) -> None:
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture()
def context(browser: Browser, request: pytest.FixtureRequest) -> BrowserContext:
    context = browser.new_context(
        base_url=BASE_URL,
        viewport={"width": 1440, "height": 900},
        record_video_dir=str(VIDEOS_DIR),
        record_video_size={"width": 1440, "height": 900},
    )
    recorded_pages: list[Page] = []
    context.on("page", lambda page: recorded_pages.append(page))
    trace_name = request.node.nodeid.replace("/", "_").replace("::", "__")
    trace_path = TRACES_DIR / f"{trace_name}.zip"
    context.tracing.start(screenshots=True, snapshots=True, sources=True)

    yield context

    failed = getattr(request.node, "rep_call", None) and request.node.rep_call.failed
    context.tracing.stop(path=str(trace_path) if failed else None)
    context.close()
    if not failed:
        for recorded_page in recorded_pages:
            if recorded_page.video:
                Path(recorded_page.video.path()).unlink(missing_ok=True)


@pytest.fixture()
def page(context: BrowserContext, request: pytest.FixtureRequest) -> Page:
    page = context.new_page()
    yield page

    failed = getattr(request.node, "rep_call", None) and request.node.rep_call.failed
    if failed:
        screenshot_name = request.node.nodeid.replace("/", "_").replace("::", "__")
        page.screenshot(path=str(SCREENSHOTS_DIR / f"{screenshot_name}.png"), full_page=True)


@pytest.fixture()
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)


@pytest.fixture()
def inventory_page(page: Page) -> InventoryPage:
    return InventoryPage(page)


@pytest.fixture()
def cart_page(page: Page) -> CartPage:
    return CartPage(page)


@pytest.fixture()
def checkout_page(page: Page) -> CheckoutPage:
    return CheckoutPage(page)


@pytest.fixture()
def logged_in_inventory(login_page: LoginPage, inventory_page: InventoryPage) -> InventoryPage:
    login_page.load()
    login_page.login(SauceUser.STANDARD, SAUCE_PASSWORD)
    inventory_page.expect_loaded()
    return inventory_page
