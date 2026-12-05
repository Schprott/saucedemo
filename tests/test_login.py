import pytest
import allure
from selenium.webdriver.common.by import By
from pages.login_page import LoginPage


@allure.title("Валидная авторизация")
@allure.description("Проверка успешного входа с правильным логином и паролем")
@pytest.mark.positive
def test_login(browser):
    with allure.step("Открываем страницу авторизации"):
        login = LoginPage(browser)
        login.open_login_page()

    with allure.step("Вводим логин и пароль"):
        login.login("standard_user", "secret_sauce")

    with allure.step("Проверяем успешную авторизацию"):
        assert browser.find_element(By.CLASS_NAME, "title").text == "Products"


@allure.title("Проверка ошибок авторизации")
@allure.description("Проверка сообщений об ошибках при неправильных или пустых данных")
@pytest.mark.negative
@pytest.mark.parametrize(
    "username, password, error",
    [
        (
            "wrong_user",
            "wrong_password",
            "Epic sadface: Username and password do not match any user in this service"
        ),
        (
            "",
            "secret_sauce",
            "Epic sadface: Username is required"
        ),
        (
            "standard_user",
            "",
            "Epic sadface: Password is required"
        ),
    ]
)
def test_login_error(browser, username, password, error):
    with allure.step("Открываем страницу авторизации"):
        login = LoginPage(browser)
        login.open_login_page()

    with allure.step("Вводим тестовые данные"):
        login.login(username, password)

    with allure.step("Проверяем сообщение об ошибке"):
        assert login.get_error_message() == error
