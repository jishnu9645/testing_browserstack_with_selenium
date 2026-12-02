from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.confirmation_page import ConfirmationPage


class CheckoutPage(BasePage):
    PATH = "/checkout"

    FIRST_NAME = (By.ID, "firstNameInput")
    LAST_NAME = (By.ID, "lastNameInput")
    ADDRESS = (By.ID, "addressLine1Input")
    STATE = (By.ID, "provinceInput")
    POSTCODE = (By.ID, "postCodeInput")
    SUBMIT = (By.ID, "checkout-shipping-continue")

    def fill_shipping(self, first_name, last_name, address, state, postcode):
        self.type_text(self.FIRST_NAME, first_name)
        self.type_text(self.LAST_NAME, last_name)
        self.type_text(self.ADDRESS, address)
        self.type_text(self.STATE, state)
        self.type_text(self.POSTCODE, postcode)
        return self

    def submit(self):

        self.click(self.SUBMIT)
        return ConfirmationPage(self.driver)
