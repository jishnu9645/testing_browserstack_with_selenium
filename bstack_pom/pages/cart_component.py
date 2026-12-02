from selenium.webdriver.common.by import By

from config import settings
from pages.base_page import BasePage
from pages.checkout_page import CheckoutPage


class CartComponent(BasePage):


    ITEMS = (By.CSS_SELECTOR, ".float-cart__shelf-container .shelf-item")
    CHECKOUT_BUTTON = (By.CSS_SELECTOR, ".buy-btn")

    def __init__(self, driver, timeout=settings.TIMEOUT):
        super().__init__(driver, timeout)

    def item_count(self):

        return len(self.driver.find_elements(*self.ITEMS))

    def wait_until_count_above(self, previous_count):
        self.wait.until(
            lambda driver: self.item_count() > previous_count,
            message=f"Cart item count did not increase from {previous_count}",
        )

    def checkout(self):
        self.click(self.CHECKOUT_BUTTON)
        return CheckoutPage(self.driver)
