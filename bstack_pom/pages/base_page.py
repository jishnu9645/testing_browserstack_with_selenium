import logging

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import settings

log = logging.getLogger(__name__)


class BasePage:


    PATH = ""

    def __init__(self, driver, timeout=settings.TIMEOUT):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)


    def open(self):
        url = f"{settings.BASE_URL}{self.PATH}"
        log.info("Opening %s", url)
        self.driver.get(url)
        return self


    def find(self, locator):

        return self.wait.until(EC.presence_of_element_located(locator))

    def find_visible(self, locator):

        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):

        self.wait.until(EC.presence_of_element_located(locator))
        return self.driver.find_elements(*locator)


    def click(self, locator):
        log.info("Click %s", locator)
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type_text(self, locator, text):

        log.info("Type '%s' into %s", text, locator)
        element = self.find_visible(locator)
        element.clear()
        element.send_keys(text)

    def text_of(self, locator):
        return self.find_visible(locator).text

    def is_visible(self, locator, timeout=3):

        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False
