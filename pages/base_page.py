from __future__ import annotations

from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

Locator = tuple[str, str]


class BasePage:
    """Base Page Object providing explicit-wait WebDriver helpers."""

    DEFAULT_TIMEOUT = 15

    def __init__(self, driver: WebDriver, timeout: int = DEFAULT_TIMEOUT) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url: str) -> None:
        """Navigate to the specified URL."""
        self.driver.get(url)

    def find_visible(self, locator: Locator) -> WebElement:
        """Wait until an element is visible and return it."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all_visible(self, locator: Locator) -> list[WebElement]:
        """Wait until all matching elements are visible and return them."""
        return self.wait.until(EC.visibility_of_all_elements_located(locator))

    def find_clickable(self, locator: Locator) -> WebElement:
        """Wait until an element is clickable and return it."""
        return self.wait.until(EC.element_to_be_clickable(locator))

    def click(self, locator: Locator) -> None:
        """Wait until an element is clickable, then click it."""
        self.find_clickable(locator).click()

    def type_text(self, locator: Locator, text: str, clear: bool = True) -> None:
        """Wait until an input is visible, optionally clear it, and send keys."""
        element = self.find_visible(locator)
        if clear:
            element.clear()
        element.send_keys(text)

    def get_text(self, locator: Locator) -> str:
        """Wait until an element is visible and return its trimmed text."""
        return self.find_visible(locator).text.strip()

    def get_all_texts(self, locator: Locator) -> list[str]:
        """Wait until all matching elements are visible and return their trimmed texts."""
        def _read_texts(driver: WebDriver) -> list[str] | bool:
            elements = driver.find_elements(*locator)
            if not elements or not all(el.is_displayed() for el in elements):
                return False
            return [el.text.strip() for el in elements]

        return WebDriverWait(
            self.driver,
            self.DEFAULT_TIMEOUT,
            ignored_exceptions=(StaleElementReferenceException,),
        ).until(_read_texts)

    def select_by_value(self, locator: Locator, value: str) -> None:
        """Select an option from a <select> element by its value attribute."""
        element = self.find_visible(locator)
        Select(element).select_by_value(value)

    def wait_for_url_contains(self, fragment: str) -> bool:
        """Wait until the current URL contains the expected fragment."""
        return self.wait.until(EC.url_contains(fragment))

    @property
    def current_url(self) -> str:
        """Return the current browser URL."""
        return self.driver.current_url
