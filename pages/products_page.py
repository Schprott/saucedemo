from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class ProductsPage(BasePage):

    PRODUCTS = (By.CLASS_NAME, "inventory_item")
    PRODUCT_NAME = (By.CLASS_NAME, "inventory_item_name")
    ADD_TO_CART = (By.CSS_SELECTOR, "button[data-test^='add-to-cart-']")
    CART_BUTTON = (By.CLASS_NAME, "shopping_cart_link")

    def add_product(self, product_name):
        self.wait.until(
            EC.presence_of_all_elements_located(self.PRODUCTS)
        )

        products = self.browser.find_elements(*self.PRODUCTS)

        for product in products:
            name = product.find_element(*self.PRODUCT_NAME).text

            if name == product_name:
                button = product.find_element(*self.ADD_TO_CART)
                button.click()
                return self

        raise ValueError("Товар не найден")

    def open_cart(self):
        self.click(self.CART_BUTTON)
        return self