import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.mark.auth
class TestAuthentication:
    """Authentication test suite for SauceDemo."""

    def test_valid_login(self, driver: WebDriver) -> None:
        """Verify a standard user can log in and reach the inventory page."""
        login_page = LoginPage(driver).load()
        login_page.login("standard_user", "secret_sauce")

        inventory_page = InventoryPage(driver)
        assert inventory_page.is_loaded(), "Inventory page did not load after valid login."

    def test_locked_out_user_error(self, driver: WebDriver) -> None:
        """Verify locked_out_user displays the expected lock-out error message."""
        login_page = LoginPage(driver).load()
        login_page.login("locked_out_user", "secret_sauce")

        error_text = login_page.get_error_message()
        assert "Sorry, this user has been locked out." in error_text

    def test_invalid_credentials_error(self, driver: WebDriver) -> None:
        """Verify invalid credentials display the expected mismatch error message."""
        login_page = LoginPage(driver).load()
        login_page.login("invalid_user", "wrong_password")

        error_text = login_page.get_error_message()
        assert "Username and password do not match any user in this service" in error_text
