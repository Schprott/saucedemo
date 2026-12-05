
import allure
import pytest
from selenium.webdriver.common.by import By

from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from models.checkout_info import CheckoutInfo


@allure.title("Заполнение данных покупателя")
@allure.description("Проверка заполнения имени, фамилии и почтового индекса")
@pytest.mark.positive
def test_checkout_user_data(browser):
    with allure.step("Авторизуемся"):
        login = LoginPage(browser)
        login.open_login_page().login("standard_user", "secret_sauce")

    with allure.step("Добавляем товар и открываем корзину"):
        products = ProductsPage(browser)
        products.add_product("Sauce Labs Backpack").open_cart()

    with allure.step("Переходим к оформлению заказа"):
        cart = CartPage(browser)
        cart.open_checkout()

    with allure.step("Заполняем данные покупателя"):
        checkout = CheckoutPage(browser)
        user_data = CheckoutInfo("Ivan", "Ivanov", "777777")

        checkout.enter_user_data(
            user_data.first_name,
            user_data.last_name,
            user_data.postal_code
        )

    with allure.step("Проверяем почтовый индекс"):
        assert browser.find_element(
            By.ID, "postal-code"
        ).get_attribute("value") == "777777"


@allure.title("Переход к обзору заказа")
@allure.description("Проверка перехода на страницу Checkout: Overview после заполнения данных")
@pytest.mark.positive
def test_checkout_continue(browser):
    with allure.step("Авторизуемся"):
        login = LoginPage(browser)
        login.open_login_page().login("standard_user", "secret_sauce")

    with allure.step("Добавляем товар и открываем корзину"):
        products = ProductsPage(browser)
        products.add_product("Sauce Labs Backpack").open_cart()

    with allure.step("Переходим к оформлению заказа"):
        cart = CartPage(browser)
        cart.open_checkout()

    with allure.step("Заполняем данные покупателя"):
        checkout = CheckoutPage(browser)
        user_data = CheckoutInfo("Ivan", "Ivanov", "777777")

        checkout.enter_user_data(
            user_data.first_name,
            user_data.last_name,
            user_data.postal_code
        )

    with allure.step("Переходим к обзору заказа"):
        browser.find_element(By.ID, "continue").click()

    with allure.step("Проверяем заголовок страницы"):
        assert browser.find_element(
            By.CLASS_NAME, "title"
        ).text == "Checkout: Overview"
