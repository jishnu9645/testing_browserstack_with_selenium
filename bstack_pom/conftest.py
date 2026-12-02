import re

import pytest
from pytest_html import extras

from config import settings
from pages.login_page import LoginPage
from utils.data_loader import load_json
from utils.driver_factory import SUPPORTED_BROWSERS, create_driver



def pytest_addoption(parser):
    parser.addoption("--browser", default="chrome", choices=SUPPORTED_BROWSERS,
                     help="Browser to run tests on (default: chrome)")
    parser.addoption("--headless", action="store_true", help="Run browser without a window")


def pytest_html_report_title(report):
    report.title = "BrowserStack Demo - POM Test Report"



@pytest.fixture(scope="session")
def users():
    return load_json("users.json")


@pytest.fixture(scope="session")
def shipping_details():
    return load_json("shipping.json")


@pytest.fixture
def driver(request):

    drv = create_driver(request.config.getoption("--browser"),
                        request.config.getoption("--headless"))
    yield drv
    drv.quit()


@pytest.fixture
def logged_in_home(driver, users):

    user = users["valid"][0]
    return LoginPage(driver).open().login_as(user["username"], user["password"])


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when not in ("setup", "call") or not report.failed:
        return

    drv = item.funcargs.get("driver")
    if drv is None:
        return

    try:
        settings.SCREENSHOT_DIR.mkdir(exist_ok=True)
        name = re.sub(r"\W+", "_", item.name).strip("_")
        drv.save_screenshot(str(settings.SCREENSHOT_DIR / f"{name}.png"))
        report.extras = getattr(report, "extras", []) + [
            extras.png(drv.get_screenshot_as_base64(), name="Failure screenshot")
        ]
    except Exception as exc:
        print(f"[conftest] Could not capture screenshot: {exc}")
