from __future__ import annotations

from selenium.webdriver.common.by import By

from pages.base_page import BasePage, Locator


class CartPage(BasePage):
    """Page Object for the SauceDemo cart and checkout workflow."""

    CART_ITEM_NAMES: Locator = (By.CSS_SELECTOR, '[data-test="inventory-item-name"]')
    CHECKOUT_BUTTON: Locator = (By.CSS_SELECTOR, '[data-test="checkout"]')

    # Checkout Step One (Your Information)
    FIRST_NAME_INPUT: Locator = (By.CSS_SELECTOR, '[data-test="firstName"]')
    LAST_NAME_INPUT: Locator = (By.CSS_SELECTOR, '[data-test="lastName"]')
    POSTAL_CODE_INPUT: Locator = (By.CSS_SELECTOR, '[data-test="postalCode"]')
    CONTINUE_BUTTON: Locator = (By.CSS_SELECTOR, '[data-test="continue"]')

    # Checkout Step Two (Overview) & Complete
    TOTAL_LABEL: Locator = (By.CSS_SELECTOR, '[data-test="total-label"]')
    FINISH_BUTTON: Locator = (By.CSS_SELECTOR, '[data-test="finish"]')
    COMPLETE_HEADER: Locator = (By.CSS_SELECTOR, '[data-test="complete-header"]')

    def get_cart_item_names(self) -> list[str]:
        """Return the names of all items currently in the cart."""
        elements = self.find_all_visible(self.CART_ITEM_NAMES)
        return [el.text.strip() for el in elements]

    def start_checkout(self) -> None:
        """Click the Checkout button to proceed to step one."""
        self.click(self.CHECKOUT_BUTTON)
        self.wait_for_url_contains("checkout-step-one.html")

    def fill_customer_info(self, first_name: str, last_name: str, postal_code: str) -> None:
        """Fill in checkout customer information and continue to overview."""
        self.type_text(self.FIRST_NAME_INPUT, first_name)
        self.type_text(self.LAST_NAME_INPUT, last_name)
        self.type_text(self.POSTAL_CODE_INPUT, postal_code)
        self.click(self.CONTINUE_BUTTON)
        self.wait_for_url_contains("checkout-step-two.html")

    def get_order_total_text(self) -> str:
        """Return the total label text on the checkout overview page."""
        return self.get_text(self.TOTAL_LABEL)

    def finish_checkout(self) -> None:
        """Click Finish to complete the order."""
        self.click(self.FINISH_BUTTON)
        self.wait_for_url_contains("checkout-complete.html")

    def get_confirmation_header(self) -> str:
        """Return the order confirmation header text."""
        return self.get_text(self.COMPLETE_HEADER)
