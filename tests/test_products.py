import allure
import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage


@allure.title("Добавление товара в корзину")
@allure.description("Проверка добавления товара Sauce Labs Backpack в корзину")
@pytest.mark.positive
def test_add_product_to_cart(browser):
    with allure.step("Открываем страницу и авторизуемся"):
        login = LoginPage(browser)
        login.open_login_page().login("standard_user", "secret_sauce")

    with allure.step("Добавляем товар в корзину"):
        products = ProductsPage(browser)
        products.add_product("Sauce Labs Backpack")

    with allure.step("Проверяем количество товаров в корзине"):
        assert browser.find_element(
            *ProductsPage.CART_BUTTON
        ).text == "1"
