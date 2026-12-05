from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):

    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")

    def enter_user_data(self, first_name, last_name, postal_code):
        self.input(self.FIRST_NAME, first_name)
        self.input(self.LAST_NAME, last_name)
        self.input(self.POSTAL_CODE, postal_code)
        return self