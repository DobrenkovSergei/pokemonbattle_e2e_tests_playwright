
import allure
from pages.login_page import LoginPage


@allure.feature("Авторизация")
@allure.story("Скриншот тестирование")
@allure.title("Скриншот всей страницы авторизации")
def test_screenshot_login_page(page, assert_snapshot):
    login_page = LoginPage(page)

    with allure.step("Открыть страницу авторизации"):
        login_page.open_page()

    with allure.step("Сделать скриншот всей страницы"):
        full_page_screenshot = page.screenshot(full_page=True, mask=[
            login_page.version_number])

    with allure.step("Сравнить скриншот с эталоном"):
        assert_snapshot(full_page_screenshot, "login_full_page.png", threshold=0.1)


@allure.feature("Авторизация")
@allure.story("Скриншот тестирование")
@allure.title("Скриншот формы авторизации")
def test_screenshot_login_form(page, assert_snapshot):
    login_page = LoginPage(page)
    with allure.step("Открыть страницу авторизации"):
        login_page.open_page()

    with allure.step("Сделать скриншот формы авторизации"):
       login_form_screenshot = login_page.login_form.screenshot()

    with allure.step("Сравнить скриншот с эталоном"):
        assert_snapshot(login_form_screenshot, "login_form.png")
