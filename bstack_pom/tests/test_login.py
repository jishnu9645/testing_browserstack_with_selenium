import pytest

from pages.login_page import LoginPage
from utils.data_loader import load_json

USERS = load_json("users.json")


@pytest.mark.smoke
@pytest.mark.parametrize("user", USERS["valid"], ids=lambda u: u["username"])
def test_valid_login(driver, user):
    home = LoginPage(driver).open().login_as(user["username"], user["password"])
    assert home.logged_in_user() == user["username"]


def test_locked_user_login_fails(driver):
    locked = USERS["locked"]
    login = LoginPage(driver).open().submit_credentials(locked["username"], locked["password"])
    assert "locked" in login.error_message().lower()
