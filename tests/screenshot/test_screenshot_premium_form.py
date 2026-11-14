
import allure

from pages.premium_page import PremiumPage
from pages.trainer_page import TrainerPage
from pages.main_page import MainPage
from playwright.sync_api import expect


@allure.feature("Pokemon Premium")
@allure.story("Скриншот тестирование")
@allure.title("Скриншот формы Premium при выборе 25 дней")
def test_pokemon_premium_less_30_days_screenshot(
        login_user,
        premium_disabled,
        assert_snapshot
):
    page = login_user
    main_page = MainPage(page)

    with allure.step("Открыть страницу тренера"):
        main_page.open_trainer()
        expect(page).to_have_url(TrainerPage.URL)

    premium_page = PremiumPage(page)

    with allure.step("Открыть страницу Premium"):
        premium_page.open_page()
        expect(page).to_have_url(PremiumPage.URL)
        expect(premium_page.page_heading).to_be_visible()

    with allure.step("Выбрать 25 дней Premium"):
        premium_page.select_days("25")
        expect(premium_page.days_input).to_have_value("25")
        premium_page.days_input.press("Tab")
        expect(premium_page.buy_button).to_be_enabled()
        expect(premium_page.pokemon_premium_price_per_day).to_have_attribute("style", "")

    with allure.step("Сделать скриншот формы Premium"):
        pokemon_premium_screenshot = premium_page.pokemon_premium_bloc.screenshot()

    with allure.step("Сравнить скриншот с эталоном"):
        assert_snapshot(pokemon_premium_screenshot, "premium_form_1_to_30.png")

@allure.feature("Pokemon Premium")
@allure.story("Скриншот тестирование")
@allure.title("Скриншот формы Premium при выборе 180 дней")
def test_pokemon_premium_30_to_180_days_screenshot(
        login_user,
        premium_disabled,
        assert_snapshot
):
    page = login_user
    main_page = MainPage(page)

    with allure.step("Открыть страницу тренера"):
        main_page.open_trainer()
        expect(page).to_have_url(TrainerPage.URL)

    premium_page = PremiumPage(page)

    with allure.step("Открыть страницу Premium"):
        premium_page.open_page()
        expect(page).to_have_url(PremiumPage.URL)
        expect(premium_page.page_heading).to_be_visible()

    with allure.step("Выбрать 180 дней Premium"):
        premium_page.select_days("180")
        expect(premium_page.days_input).to_have_value("180")
        premium_page.days_input.press("Tab")
        expect(premium_page.buy_button).to_be_enabled()
        expect(premium_page.pokemon_premium_price_per_day).to_have_attribute("style", "")

    with allure.step("Сделать скриншот формы Premium"):
        pokemon_premium_screenshot = premium_page.pokemon_premium_bloc.screenshot()

    with allure.step("Сравнить скриншот с эталоном"):
        assert_snapshot(pokemon_premium_screenshot, "premium_form_30_to_180.png")

def test_pokemon_premium_180_to_365_days_screenshot(
        login_user,
        premium_disabled,
        assert_snapshot
):
    page = login_user
    main_page = MainPage(page)

    with allure.step("Открыть страницу тренера"):
        main_page.open_trainer()
        expect(page).to_have_url(TrainerPage.URL)

    premium_page = PremiumPage(page)

    with allure.step("Открыть страницу Premium"):
        premium_page.open_page()
        expect(page).to_have_url(PremiumPage.URL)
        expect(premium_page.page_heading).to_be_visible()

    with allure.step("Выбрать 365 дней Premium"):
        premium_page.select_days("365")
        expect(premium_page.days_input).to_have_value("365")
        premium_page.days_input.press("Tab")
        expect(premium_page.buy_button).to_be_enabled()
        expect(premium_page.pokemon_premium_price_per_day).to_have_attribute("style", "")


    with allure.step("Сделать скриншот формы Premium"):
        pokemon_premium_screenshot = premium_page.pokemon_premium_bloc.screenshot()

    with allure.step("Сравнить скриншот с эталоном"):
        assert_snapshot(pokemon_premium_screenshot, "premium_form_180_to_365.png")

def test_pokemon_premium_more_than_365_days_screenshot(
        login_user,
        premium_disabled,
        assert_snapshot
):
    page = login_user
    main_page = MainPage(page)

    with allure.step("Открыть страницу тренера"):
        main_page.open_trainer()
        expect(page).to_have_url(TrainerPage.URL)

    premium_page = PremiumPage(page)

    with allure.step("Открыть страницу Premium"):
        premium_page.open_page()
        expect(page).to_have_url(PremiumPage.URL)
        expect(premium_page.page_heading).to_be_visible()

    with allure.step("Выбрать 366 дней Premium"):
        premium_page.select_days("366")
        expect(premium_page.days_input).to_have_value("366")
        premium_page.days_input.press("Tab")
        expect(premium_page.buy_button).to_be_enabled()
        expect(premium_page.pokemon_premium_price_per_day).to_have_attribute("style", "")

    with allure.step("Сделать скриншот формы Premium"):
        pokemon_premium_screenshot = premium_page.pokemon_premium_bloc.screenshot()

    with allure.step("Сравнить скриншот с эталоном"):
        assert_snapshot(pokemon_premium_screenshot,"premium_form_more_then_365.png")



#  $env:PWDEBUG=1; pytest tests/screenshot/test_screenshot_premium_form.py
#  pytest tests/screenshot/test_screenshot_premium_page_form.py::test_pokemon_premium_less_30days_screenshot --update-snapshots