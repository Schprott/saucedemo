import allure
import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage


@allure.title("Проверка товара в корзине")
@allure.description("Проверка названия добавленного товара в корзине")
@pytest.mark.positive
def test_product_in_cart(browser):
    with allure.step("Авторизуемся"):
        login = LoginPage(browser)
        login.open_login_page().login("standard_user", "secret_sauce")

    with allure.step("Добавляем товар и открываем корзину"):
        products = ProductsPage(browser)
        products.add_product("Sauce Labs Backpack").open_cart()

    with allure.step("Проверяем название товара"):
        cart = CartPage(browser)
        assert cart.get_product_name() == "Sauce Labs Backpack"


@allure.title("Проверяем стоимость товара")
@allure.description("Проверка стоимости товара Sauce Labs Backpack в корзине")
@pytest.mark.positive
def test_product_price(browser):
    with allure.step("Авторизуемся"):
        login = LoginPage(browser)
        login.open_login_page().login("standard_user", "secret_sauce")

    with allure.step("Добавляем товар и открываем корзину"):
        products = ProductsPage(browser)
        products.add_product("Sauce Labs Backpack").open_cart()

    with allure.step("Проверяем стоимость товара"):
        cart = CartPage(browser)
        assert cart.get_product_price() == "$29.99"


@allure.title("Удаление товара из корзины")
@allure.description("Проверка удаления товара из корзины")
@pytest.mark.positive
def test_remove_product(browser):
    with allure.step("Авторизуемся"):
        login = LoginPage(browser)
        login.open_login_page().login("standard_user", "secret_sauce")

    with allure.step("Добавляем товар и открываем корзину"):
        products = ProductsPage(browser)
        products.add_product("Sauce Labs Backpack").open_cart()

    with allure.step("Удаляем товар"):
        cart = CartPage(browser)
        cart.remove_product()

    with allure.step("Проверяем, что корзина пуста"):
        assert browser.find_elements(*CartPage.PRODUCT_NAME) == []
