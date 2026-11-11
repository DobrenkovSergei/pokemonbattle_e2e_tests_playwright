
import allure
from playwright.sync_api import expect

from pages.main_page import MainPage
from pages.trainer_page import TrainerPage
from pages.premium_page import PremiumPage


@allure.feature("Страница тренера")
@allure.story("Переход на страницу тренера")
@allure.title("Проверка открытия страницы тренера")
def test_open_trainer_page(login_user):
    page = login_user

    main_page = MainPage(page)
    trainer_page = TrainerPage(page)


    with allure.step("Открыть страницу тренера"):
        main_page.open_trainer()

    with allure.step("Проверить URL страницы тренера"):
        expect(page).to_have_url(TrainerPage.URL)

    with allure.step("Проверить имя тренера"):
        expect(trainer_page.trainer_name).to_be_visible()
        expect(trainer_page.trainer_name).to_contain_text("Sergei-D")


@allure.feature("Навигация")
@allure.story("Переход в раздел Premium")
@allure.title("Проверка перехода в Premium со страницы тренера")
def test_open_premium_from_trainer(login_user):
    page = login_user

    main_page = MainPage(page)
    trainer_page = TrainerPage(page)
    premium_page = PremiumPage(page)

    with allure.step("Открыть страницу тренера"):
        main_page.open_trainer()
        expect(page).to_have_url(TrainerPage.URL)

    with allure.step("Проверить наличие секции Premium"):
        expect(trainer_page.premium_section).to_be_visible()

    with allure.step("Перейти в Premium"):
        trainer_page.open_premium()

    with allure.step("Проверить открытие страницы Premium"):
        expect(page).to_have_url(PremiumPage.URL)
        expect(premium_page.page_heading).to_be_visible()


@allure.feature("Достижения")
@allure.story("Проверка достижений тренера")
@allure.title("Проверка наличия достижения «Начало большого пути»")
def test_active_achievements(login_user):
    page = login_user

    main_page = MainPage(page)
    trainer_page = TrainerPage(page)

    main_page.open_trainer()

    with allure.step("Открыть страницу тренера"):
        main_page.open_trainer()
        expect(page).to_have_url(TrainerPage.URL)

    with allure.step("Проверить наличие достижения"):
        expect(trainer_page.beginning_achievement).to_be_visible()