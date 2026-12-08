from __future__ import annotations

from selenium.webdriver.common.by import By

from pages.base_page import BasePage, Locator


class InventoryPage(BasePage):
    """Page Object for the SauceDemo products inventory page."""

    PAGE_TITLE: Locator = (By.CSS_SELECTOR, '[data-test="title"]')
    INVENTORY_LIST: Locator = (By.CSS_SELECTOR, '[data-test="inventory-list"]')
    INVENTORY_ITEMS: Locator = (By.CSS_SELECTOR, '[data-test="inventory-item"]')
    ITEM_NAMES: Locator = (By.CSS_SELECTOR, '[data-test="inventory-item-name"]')
    ITEM_PRICES: Locator = (By.CSS_SELECTOR, '[data-test="inventory-item-price"]')
    SORT_DROPDOWN: Locator = (By.CSS_SELECTOR, '[data-test="product-sort-container"]')
    CART_BADGE: Locator = (By.CSS_SELECTOR, '[data-test="shopping-cart-badge"]')
    CART_LINK: Locator = (By.CSS_SELECTOR, '[data-test="shopping-cart-link"]')

    def is_loaded(self) -> bool:
        """Verify the inventory page URL and title are loaded."""
        self.wait_for_url_contains("inventory.html")
        return self.get_text(self.PAGE_TITLE) == "Products"

    def sort_by(self, value: str) -> None:
        """Sort products using the dropdown value (az, za, lohi, hilo)."""
        self.select_by_value(self.SORT_DROPDOWN, value)

    def get_all_prices(self) -> list[float]:
        """Return all visible product prices as floats in display order."""
        price_elements = self.find_all_visible(self.ITEM_PRICES)
        return [float(el.text.strip().lstrip("$")) for el in price_elements]

    def get_all_product_names(self) -> list[str]:
        """Return all visible product names in display order."""
        name_elements = self.find_all_visible(self.ITEM_NAMES)
        return [el.text.strip() for el in name_elements]

    def add_item_to_cart_by_slug(self, item_slug: str) -> None:
        """Add an item to the cart using its data-test slug (e.g. 'sauce-labs-backpack')."""
        locator: Locator = (By.CSS_SELECTOR, f'[data-test="add-to-cart-{item_slug}"]')
        self.click(locator)

    def get_cart_count(self) -> int:
        """Return the integer count shown on the shopping cart badge."""
        return int(self.get_text(self.CART_BADGE))

    def open_cart(self) -> None:
        """Navigate to the shopping cart page."""
        self.click(self.CART_LINK)
        self.wait_for_url_contains("cart.html")
