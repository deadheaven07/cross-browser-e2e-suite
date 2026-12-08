from __future__ import annotations

from selenium.webdriver.common.by import By

from pages.base_page import BasePage, Locator


class LoginPage(BasePage):
    """Page Object for the SauceDemo login page."""

    URL = "https://www.saucedemo.com/"

    USERNAME_INPUT: Locator = (By.CSS_SELECTOR, '[data-test="username"]')
    PASSWORD_INPUT: Locator = (By.CSS_SELECTOR, '[data-test="password"]')
    LOGIN_BUTTON: Locator = (By.CSS_SELECTOR, '[data-test="login-button"]')
    ERROR_MESSAGE: Locator = (By.CSS_SELECTOR, '[data-test="error"]')

    def load(self) -> LoginPage:
        """Open the SauceDemo login page."""
        self.open(self.URL)
        self.find_visible(self.USERNAME_INPUT)
        return self

    def login(self, username: str, password: str) -> None:
        """Enter credentials and submit the login form."""
        self.type_text(self.USERNAME_INPUT, username)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    def get_error_message(self) -> str:
        """Return the visible login error banner text."""
        return self.get_text(self.ERROR_MESSAGE)
