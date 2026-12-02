from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from pages.base_page import BasePage
from pages.home_page import HomePage


class LoginPage(BasePage):
    PATH = "/signin"

    USERNAME_INPUT = (By.CSS_SELECTOR, "#username input")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "#password input")
    LOGIN_BUTTON = (By.ID, "login-btn")
    ERROR = (By.CSS_SELECTOR, "h3.api-error")

    def _select_option(self, locator, value):

        self.find(locator).send_keys(value + Keys.ENTER)

    def submit_credentials(self, username, password):

        self._select_option(self.USERNAME_INPUT, username)
        self._select_option(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)
        return self

    def login_as(self, username, password):

        self.submit_credentials(username, password)
        return HomePage(self.driver).wait_until_loaded()

    def error_message(self):
        return self.text_of(self.ERROR)
