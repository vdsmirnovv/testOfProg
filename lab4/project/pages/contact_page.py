from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class ContactPage(BasePage):
    NAME = (By.ID, "name")
    EMAIL = (By.ID, "email")
    MESSAGE = (By.ID, "message")
    SUBMIT = (By.CSS_SELECTOR, "button[type='submit']")
    RESULT = (By.ID, "formResult")

    def fill_form(self, name: str, email: str, message: str):
        self.type(*self.NAME, text=name)
        self.type(*self.EMAIL, text=email)
        self.type(*self.MESSAGE, text=message)

    def submit(self):
        self.click(*self.SUBMIT)

    def get_result_message(self) -> str:
        self.wait.until(lambda d: d.find_element(*self.RESULT).text.strip() != "")
        return self.driver.find_element(*self.RESULT).text

