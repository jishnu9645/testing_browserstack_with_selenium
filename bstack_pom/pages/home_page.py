from selenium.webdriver.common.by import By

from config import settings
from pages.base_page import BasePage
from pages.cart_component import CartComponent


class HomePage(BasePage):
    PATH = "/"

    PRODUCTS = (By.CSS_SELECTOR, ".shelf-item")
    PRODUCT_TITLES = (By.CSS_SELECTOR, ".shelf-item__title")
    ADD_TO_CART_BUTTONS = (By.CSS_SELECTOR, ".shelf-item__buy-btn")
    LOGGED_IN_USER = (By.CSS_SELECTOR, ".username")

    def __init__(self, driver, timeout=settings.TIMEOUT):
        super().__init__(driver, timeout)
        self.cart = CartComponent(driver, timeout)

    def wait_until_loaded(self):

        self.find(self.PRODUCTS)
        return self

    def product_count(self):
        return len(self.find_all(self.PRODUCTS))

    def product_names(self):
        return [element.text for element in self.find_all(self.PRODUCT_TITLES)]

    def add_product_to_cart(self, index=0):

        before = self.cart.item_count()
        self.find_all(self.ADD_TO_CART_BUTTONS)[index].click()
        self.cart.wait_until_count_above(before)
        return self

    def logged_in_user(self):
        return self.text_of(self.LOGGED_IN_USER)
