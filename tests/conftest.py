import pytest
from playwright.sync_api import Page, Playwright, expect


@pytest.fixture(scope="session", autouse=True)
def set_test_id(playwright: Playwright):
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture
def cart_with_pliers(page: Page):
    page.goto("https://practicesoftwaretesting.com/")

    page.get_by_role("heading", name="Pliers", exact=True).click()
    page.get_by_role("button", name="Add to cart", exact=True).click()
    expect(page.get_by_test_id("cart-quantity")).to_have_text("1")

    return page
