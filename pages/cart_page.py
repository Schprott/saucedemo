from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class CartPage(BasePage):

    PRODUCT_NAME = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICE = (By.CLASS_NAME, "inventory_item_price")
    REMOVE_BUTTON = (By.ID, "remove-sauce-labs-backpack")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def get_product_name(self):
        self.wait.until(
            EC.visibility_of_element_located(self.PRODUCT_NAME)
        )
        return self.get_text(self.PRODUCT_NAME)

    def get_product_price(self):
        self.wait.until(
            EC.visibility_of_element_located(self.PRODUCT_PRICE)
        )
        return self.get_text(self.PRODUCT_PRICE)

    def remove_product(self):
        self.click(self.REMOVE_BUTTON)
        return self

    def open_checkout(self):
        self.click(self.CHECKOUT_BUTTON)
        return self