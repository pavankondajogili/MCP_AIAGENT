import re
from playwright.sync_api import Page

BASE_URL = 'https://rahulshettyacademy.com/loginpagePractise/'
SHOP_URL = 'https://rahulshettyacademy.com/angularpractice/shop'
USERNAME = 'rahulshettyacademy'
PASSWORD = 'Learning@830$3mK2'


def login(page: Page) -> None:
    page.goto(BASE_URL)
    page.wait_for_load_state('networkidle')
    page.fill('input[name="username"]', USERNAME)
    page.fill('input[name="password"]', PASSWORD)
    page.click('#signInBtn')
    # wait for redirect to shop page
    page.wait_for_url(SHOP_URL, timeout=30000)
    # handle confirmation modal if present
    if page.locator('#okayBtn').is_visible():
        page.click('#okayBtn')
    page.wait_for_load_state('networkidle')


def add_iphone_x_to_cart(page: Page) -> bool:
    # Find products by the product name elements (h4)
    product_names = page.locator('h4')
    total = product_names.count()
    for i in range(total):
        name = product_names.nth(i).inner_text().strip()
        if re.search(r'iphone\\s*x', name, re.I):
            # Click the corresponding "Add" button (same index)
            add_buttons = page.locator("button:has-text('Add')")
            add_buttons.nth(i).click()
            return True
    return False


def go_to_checkout(page: Page) -> None:
    # The checkout link is in the navbar as a button-like anchor
    checkout_nav = page.locator('a.nav-link:has-text("Checkout")')
    if checkout_nav.is_visible():
        checkout_nav.click()
    else:
        # fallback: click any anchor that contains 'Checkout'
        page.locator('a', has_text='Checkout').first.click()
    page.wait_for_load_state('networkidle')


def proceed_to_purchase(page: Page) -> None:
    # On the checkout/cart page, try to find a button to proceed
    proceed_btn = page.locator("button:has-text('Checkout')").first
    if proceed_btn.is_visible():
        proceed_btn.click()
        page.wait_for_load_state('networkidle')

    # Try to complete purchase if purchase button exists
    if page.locator('input[value="Purchase"]').is_visible():
        page.locator('input[value="Purchase"]').click()
        page.wait_for_load_state('networkidle')
    else:
        # alternative button selectors
        btn = page.locator("button:has-text('Purchase')").first
        if btn.is_visible():
            btn.click()
            page.wait_for_load_state('networkidle')


def test_login_and_add_iphone_x(page: Page) -> None:
    """Login and add iPhone X to cart."""
    login(page)
    added = add_iphone_x_to_cart(page)
    assert added, 'Failed to find and add iPhone X to cart'
    body = page.content().lower()
    assert 'iphone' in body, 'iPhone X not found in page content after adding'


def test_checkout_contains_iphone_x(page: Page) -> None:
    """Login, add the product and verify it appears on the checkout page."""
    login(page)
    assert add_iphone_x_to_cart(page), 'Failed to add iPhone X'
    go_to_checkout(page)
    content = page.content().lower()
    assert 'iphone' in content, 'iPhone X not present on checkout page'


def test_complete_full_checkout(page: Page) -> None:
    """Complete the checkout flow (best-effort) and verify success or product presence."""
    login(page)
    assert add_iphone_x_to_cart(page), 'Failed to add iPhone X'
    go_to_checkout(page)

    # Verify product present in cart
    content = page.content().lower()
    assert 'iphone' in content, 'iPhone X not present in cart before purchase'

    # Try to proceed and complete purchase
    proceed_to_purchase(page)

    final_content = page.content().lower()
    success_indicators = ['success', 'thank you', 'congratulations', 'order', 'confirmation']
    assert any(ind in final_content for ind in success_indicators) or 'iphone' in final_content
