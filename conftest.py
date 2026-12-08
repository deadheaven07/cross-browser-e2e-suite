from __future__ import annotations

import os
import re
from datetime import datetime
from pathlib import Path
from typing import Generator

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.remote.webdriver import WebDriver


def pytest_addoption(parser: pytest.Parser) -> None:
    """Register custom CLI options for browser selection and headless mode."""
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        choices=["chrome", "firefox"],
        help="Target browser: chrome or firefox (default: chrome).",
    )
    default_headless = "true" if os.getenv("CI", "").lower() == "true" else "false"
    parser.addoption(
        "--headless",
        action="store",
        default=default_headless,
        choices=["true", "false"],
        help="Run browser in headless mode: true or false (default: true in CI, false locally).",
    )


def _create_driver(browser: str, headless: bool) -> WebDriver:
    """Instantiate a WebDriver using Selenium 4 built-in Selenium Manager."""
    if browser == "chrome":
        options = ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_experimental_option(
            "prefs",
            {
                "credentials_enable_service": False,
                "profile.password_manager_enabled": False,
                "profile.password_manager_leak_detection": False,
            },
        )
        driver = webdriver.Chrome(options=options)
    elif browser == "firefox":
        options = FirefoxOptions()
        if headless:
            options.add_argument("--headless")
        driver = webdriver.Firefox(options=options)
        driver.set_window_size(1920, 1080)
    else:
        raise ValueError(f"Unsupported browser: {browser}")

    return driver


@pytest.fixture(scope="function")
def driver(request: pytest.FixtureRequest) -> Generator[WebDriver, None, None]:
    """Provide a fresh WebDriver instance per test function and quit on teardown."""
    browser = str(request.config.getoption("--browser")).lower()
    headless = str(request.config.getoption("--headless")).lower() == "true"

    web_driver = _create_driver(browser=browser, headless=headless)
    yield web_driver
    web_driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo[None]) -> Generator[None, pytest.TestReport, None]:
    """Capture a screenshot on test failure and attach it to the pytest-html report."""
    outcome = yield
    report = outcome.get_result()

    if report.when not in ("setup", "call"):
        return

    if not report.failed:
        return

    web_driver: WebDriver | None = item.funcargs.get("driver")
    if web_driver is None:
        return

    screenshots_dir = Path("reports") / "screenshots"
    screenshots_dir.mkdir(parents=True, exist_ok=True)

    safe_name = re.sub(r"[^a-zA-Z0-9_.-]", "_", item.nodeid)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    screenshot_path = screenshots_dir / f"{safe_name}_{timestamp}.png"

    try:
        web_driver.save_screenshot(str(screenshot_path))
    except Exception:
        return

    pytest_html = item.config.pluginmanager.getplugin("html")
    if pytest_html is not None:
        extras = getattr(report, "extras", [])
        extras.append(pytest_html.extras.image(str(screenshot_path)))
        report.extras = extras
