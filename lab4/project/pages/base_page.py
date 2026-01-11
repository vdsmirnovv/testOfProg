from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver, timeout: int = 10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url: str):
        self.driver.get(url)

    def find(self, by, locator):
        return self.wait.until(EC.presence_of_element_located((by, locator)))

    def click(self, by, locator):
        self.find(by, locator).click()

    def type(self, by, locator, text: str):
        el = self.find(by, locator)
        el.clear()
        el.send_keys(text)

    def get_text(self, by, locator) -> str:
        return self.find(by, locator).text
