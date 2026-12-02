from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ConfirmationPage(BasePage):
    PATH = "/confirmation"

    CONFIRMATION = (By.ID, "confirmation-message")

    def message(self):
        return self.text_of(self.CONFIRMATION)
