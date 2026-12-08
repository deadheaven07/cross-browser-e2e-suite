# SauceDemo Cross-Browser E2E Test Automation

Production-grade end-to-end test automation framework built with **Python**, **pytest**, and **Selenium WebDriver (W3C)** targeting [`https://www.saucedemo.com`](https://www.saucedemo.com), with GitHub Actions CI and BrowserStack Automate support.

## Architecture Overview

- **Page Object Model (POM)**: Clean separation between test logic (`tests/`) and UI interactions (`pages/`).
  - `pages/base_page.py`: Shared `BasePage` with reusable explicit-wait helpers (`WebDriverWait` + `expected_conditions`). Zero `time.sleep()` calls are used anywhere in the repository.
  - `pages/login_page.py`, `pages/inventory_page.py`, `pages/cart_page.py`: Encapsulated page objects using stable `data-test` CSS selectors.
- **Explicit Waits**: Every interaction waits deterministically for element visibility, clickability, or URL transitions before acting.
- **Selenium Manager**: Uses Selenium 4's built-in Selenium Manager to automatically resolve and manage `chromedriver` and `geckodriver` without manual driver downloads.
- **Failure Diagnostics**: `conftest.py` implements `pytest_runtest_makereport` to automatically capture a PNG screenshot into `reports/screenshots/` on test failure and attach it to the `pytest-html` report.
- **CI Matrix**: `.github/workflows/ci.yml` runs the full suite across `chrome` and `firefox` in parallel on `ubuntu-latest` (Python 3.11) and uploads `reports/` as workflow artifacts on every run.

## Project Structure

```text
.
├── .github/workflows/ci.yml   # GitHub Actions cross-browser CI pipeline
├── pages/
│   ├── base_page.py           # BasePage with explicit WebDriverWait helpers
│   ├── login_page.py          # Login page object
│   ├── inventory_page.py      # Inventory / sorting / cart badge page object
│   └── cart_page.py           # Cart & checkout flow page object
├── tests/
│   ├── test_auth.py           # Valid login, locked-out user, invalid credentials
│   └── test_checkout_flow.py  # Price sorting, add to cart, full E2E checkout
├── browserstack.yml           # BrowserStack Automate 2-platform configuration
├── conftest.py                # CLI options, WebDriver fixture, failure screenshot hook
├── pytest.ini                 # Pytest configuration and markers
└── requirements.txt           # Project dependencies
```

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Running Tests

### Locally (Headed)

```bash
pytest --browser=chrome
pytest --browser=firefox
```

### Headless Mode (with HTML Report)

```bash
pytest --browser=chrome --headless=true --html=reports/report-chrome.html --self-contained-html
pytest --browser=firefox --headless=true --html=reports/report-firefox.html --self-contained-html
```

### On BrowserStack Automate

Export your BrowserStack credentials as environment variables (never commit secrets):

```bash
export BROWSERSTACK_USERNAME="your_username"
export BROWSERSTACK_ACCESS_KEY="your_access_key"
```

Run the suite via the BrowserStack SDK:

```bash
browserstack-sdk pytest
```

## Screenshots

### Login Page
![SauceDemo Login Page](docs/screenshots/01-login.png)

### Inventory Page (Sorted Low-to-High)
![SauceDemo Inventory Sorted Low to High](docs/screenshots/02-inventory-sorted.png)

### Checkout Complete
![SauceDemo Checkout Complete](docs/screenshots/03-checkout-complete.png)
