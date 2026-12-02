from selenium import webdriver

SUPPORTED_BROWSERS = ("chrome", "edge", "firefox")


def create_driver(browser="chrome", headless=False):
    """Browser തിരഞ്ഞെടുത്ത് WebDriver ഉണ്ടാക്കുന്നു. Driver binary Selenium Manager തനിയെ കൈകാര്യം ചെയ്യും."""
    browser = browser.lower()

    if browser in ("chrome", "edge"):
        options = webdriver.ChromeOptions() if browser == "chrome" else webdriver.EdgeOptions()
        if headless:
            options.add_argument("--headless=new")
            options.add_argument("--window-size=1920,1080")
        else:
            options.add_argument("--start-maximized")
        options.add_argument("--disable-notifications")
        # Password-leak / save-password popup screenshot-ൽ വരാതിരിക്കാൻ
        options.add_experimental_option(
            "prefs",
            {"credentials_enable_service": False, "profile.password_manager_enabled": False},
        )
        driver_class = webdriver.Chrome if browser == "chrome" else webdriver.Edge
        return driver_class(options=options)

    if browser == "firefox":
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("-headless")
            options.add_argument("--width=1920")
            options.add_argument("--height=1080")
        driver = webdriver.Firefox(options=options)
        if not headless:
            driver.maximize_window()
        return driver

    raise ValueError(f"Unsupported browser '{browser}'. Use one of {SUPPORTED_BROWSERS}")
