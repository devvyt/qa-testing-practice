import re

from playwright.sync_api import Page, expect


def test_guest_order(cart_with_pliers: Page):
    """TC-03: A guest customer can complete an order"""
    page = cart_with_pliers

    page.get_by_test_id("nav-cart").click()
    page.get_by_role("button", name="Proceed to checkout", exact=True).click()

    page.get_by_role("tab", name="Continue as Guest", exact=True).click()
    page.get_by_test_id("guest-email").fill("test@example.com")
    page.get_by_label("First name").fill("John")
    page.get_by_label("Last name").fill("Doe")

    page.get_by_role("button", name="Continue as Guest", exact=True).click()
    expect(page.get_by_text("Continuing as guest: John Doe (test@example.com)")).to_be_visible()

    page.get_by_role("button", name="Proceed to checkout", exact=True).click()

    page.get_by_label("Country").select_option("Australia")
    page.get_by_label("Postal code").fill("1111")
    page.get_by_label("House number").fill("1")
    expect(page.get_by_label("Street")).to_have_value("Klein Plaza")
    expect(page.get_by_label("City")).to_have_value("Lake Randal")
    expect(page.get_by_label("State")).to_have_value("Australian Capital Territory")

    page.get_by_role("button", name="Proceed to checkout", exact=True).click()

    page.get_by_label("Payment Method").select_option("Credit Card")
    page.get_by_label("Credit Card Number").fill("4111-1111-1111-1111")
    page.get_by_label("Expiration Date").fill("07/2030")
    page.get_by_label("CVV").fill("123")
    page.get_by_label("Card Holder Name").fill("John Doe")

    page.get_by_role("button", name="Check payment", exact=True).click()
    expect(page.get_by_test_id("payment-success-message")).to_have_text("Payment was successful")

    page.get_by_role("button", name="Confirm", exact=True).click()
    expect(page.locator("#order-confirmation")).to_have_text(
        re.compile(r"Thanks for your order! Your invoice number is INV-\d+")
    )
