# BrowserStack Demo - Selenium + Pytest POM project

Page Object Model automation for https://www.bstackdemo.com
(login, catalog, cart, checkout, order confirmation).

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows   (Linux/Mac: source .venv/bin/activate)
pip install -r requirements.txt
```

## Run

```bash
pytest                          # all tests, Chrome, HTML report in reports/report.html
pytest -m smoke                 # only smoke tests
pytest --browser edge           # chrome | edge | firefox
pytest --headless               # no browser window
pytest tests/test_login.py      # one file
pytest -k purchase              # tests whose name contains "purchase"
pytest -m demo_fail             # the deliberately failing test (to see failure screenshots)
```

Failure screenshots are saved to `screenshots/` and embedded in the HTML report.

## Structure

```
config/settings.py      BASE_URL, TIMEOUT, folder paths (override with env vars)
data/                   test data (users.json, shipping.json)
pages/
  base_page.py          waits, click, type_text, is_visible  (only place with raw Selenium helpers)
  login_page.py         LoginPage        -> login_as() returns HomePage
  home_page.py          HomePage         -> has .cart (CartComponent)
  cart_component.py     CartComponent    -> floating cart panel; checkout() returns CheckoutPage
  checkout_page.py      CheckoutPage     -> submit() returns ConfirmationPage
  confirmation_page.py  ConfirmationPage
tests/                  only test logic + asserts, no locators, no Selenium calls
utils/                  driver_factory.py (browser setup), data_loader.py (JSON reader)
conftest.py             options, fixtures, failure-screenshot hook
pytest.ini              pytest settings, markers, report path
```

## Rules this project follows

1. Locators and Selenium calls live in `pages/`; assertions live in `tests/`.
2. Page methods that move to another page return that page object, so flows chain:
   `home.cart.checkout().fill_shipping(**data).submit().message()`.
   Parts of a page without their own URL (like the side cart) are components, used as `home.cart`.
3. No `time.sleep`; every step uses explicit waits from `BasePage`.
4. Test data comes from `data/*.json`, not from inside tests.
5. Each test gets a fresh browser (`driver` fixture) and is independent of the others.

## Adding a new page / test

1. Create `pages/xyz_page.py` with `class XyzPage(BasePage)`, set `PATH`, add locators as class constants.
2. Add action methods; return `self` or the next page object.
3. Write the test in `tests/`, using only page methods and `assert`.
