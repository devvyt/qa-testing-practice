from playwright.sync_api import Page, expect


def test_quantity_change(cart_with_pliers: Page):
    """TC-02: Changing quantity in the cart updates quantity and total price"""
    page = cart_with_pliers

    page.get_by_test_id("nav-cart").click()

    quantity = page.get_by_test_id("product-quantity")
    quantity.fill("3")
    quantity.press("Enter")

    expect(page.get_by_text("Product quantity updated.")).to_be_visible()
    expect(quantity).to_have_value("3")
    expect(page.get_by_test_id("product-price")).to_have_text("$12.01")
    expect(page.get_by_test_id("line-price")).to_have_text("$36.03")
    expect(page.get_by_test_id("cart-total")).to_have_text("$36.03")
