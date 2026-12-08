import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.mark.checkout
class TestCheckoutFlow:
    """Product sorting, cart, and end-to-end checkout tests."""

    def test_sort_products_low_to_high(self, driver: WebDriver) -> None:
        """Verify sorting by 'lohi' orders all product prices ascending."""
        LoginPage(driver).load().login("standard_user", "secret_sauce")

        inventory_page = InventoryPage(driver)
        assert inventory_page.is_loaded()

        inventory_page.sort_by("lohi")
        prices = inventory_page.get_all_prices()

        assert len(prices) > 0, "Expected at least one product price on inventory page."
        assert prices == sorted(prices), f"Prices not sorted low-to-high: {prices}"

    def test_add_item_to_cart(self, driver: WebDriver) -> None:
        """Verify adding a product updates the cart badge and appears in the cart."""
        LoginPage(driver).load().login("standard_user", "secret_sauce")

        inventory_page = InventoryPage(driver)
        assert inventory_page.is_loaded()

        inventory_page.add_item_to_cart_by_slug("sauce-labs-backpack")
        assert inventory_page.get_cart_count() == 1

        inventory_page.open_cart()
        cart_page = CartPage(driver)
        assert "Sauce Labs Backpack" in cart_page.get_cart_item_names()

    def test_complete_end_to_end_checkout(self, driver: WebDriver) -> None:
        """Verify a user can add an item and complete the full checkout flow."""
        LoginPage(driver).load().login("standard_user", "secret_sauce")

        inventory_page = InventoryPage(driver)
        assert inventory_page.is_loaded()

        inventory_page.add_item_to_cart_by_slug("sauce-labs-backpack")
        inventory_page.open_cart()

        cart_page = CartPage(driver)
        assert "Sauce Labs Backpack" in cart_page.get_cart_item_names()

        cart_page.start_checkout()
        cart_page.fill_customer_info(
            first_name="Jane",
            last_name="Doe",
            postal_code="94105",
        )
        assert "Total:" in cart_page.get_order_total_text()

        cart_page.finish_checkout()
        assert cart_page.get_confirmation_header() == "Thank you for your order!"
