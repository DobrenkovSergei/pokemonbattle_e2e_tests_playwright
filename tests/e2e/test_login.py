
import allure
from playwright.sync_api import expect

from pages.login_page import LoginPage
from pages.main_page import MainPage


@allure.feature("Авторизация")
@allure.story("Вход пользователя")
@allure.title("Успешная авторизация пользователя")
def test_login_user(page):
    login_page = LoginPage(page)
    main_page = MainPage(page)

    with allure.step("Открыть страницу сайта"):
        login_page.open("https://pokemonbattle.ru/")

    with allure.step("Проверить открытие страницы авторизации"):
        login_page.should_be_login_page()

    with allure.step("Выполнить вход"):
        login_page.login()

    with allure.step("Проверить открытие главной страницы"):
        main_page.should_be_main_page()

    with allure.step("Проверить отображение бейджа тренера"):
        expect(main_page.trainer_badge).to_be_visible()


@allure.feature("API")
@allure.story("Получение параметров версии")
@allure.title("Проверка получения options")
def test_get_options_call(page):
    login_page = LoginPage(page)

    with allure.step("Проверить отображение options"):
        login_page.should_show_version()


@allure.feature("API")
@allure.story("Проверка версии приложения")
@allure.title("Проверка версии приложения 4.4.0")
def test_get_options_version_reply(page):
    login_page = LoginPage(page)

    with allure.step("Открыть страницу сайта"):
        login_page.open_page()

    with allure.step("Проверить версию приложения"):
        login_page.should_be_version("4.4.0")


@allure.feature("Поиск покемонов")
@allure.story("Поиск покемона по имени")
@allure.title("Поиск тестового покемона Spiritomb")
def test_find_test_pokemon(page):
    login_page = LoginPage(page)

    with allure.step("Открыть страницу сайта"):
        login_page.open_page()

    with allure.step("Выполнить авторизацию"):
        login_page.login()

    main_page = MainPage(page)

    with allure.step("Проверить открытие главной страницы"):
        main_page.should_be_main_page()

    with allure.step("Найти покемона по имени"):
        main_page.search_pokemons("spiri")

    with allure.step("Проверить найденного покемона"):
        main_page.should_find_pokemon_by_id("3538")
