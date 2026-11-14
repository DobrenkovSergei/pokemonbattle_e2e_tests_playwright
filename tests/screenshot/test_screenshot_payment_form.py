import allure

from pages.payment_page import PaymentPage
from pages.premium_page import PremiumPage
from pages.trainer_page import TrainerPage
from pages.main_page import MainPage
from playwright.sync_api import expect

from tests.data.test_data import invalid_card_number, invalid_date


@allure.feature("Pokemon Premium")
@allure.story("Скриншот тестирование")
@allure.title("Скриншот пустой формы Payment")
def test_premium_payment_empty_form_screenshot(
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
    payment_page = PaymentPage(page)

    with allure.step("Открыть страницу Premium"):
        premium_page.open_page()
        expect(page).to_have_url(PremiumPage.URL)
        expect(premium_page.page_heading).to_be_visible()

    with allure.step("Выбрать 25 дней Premium"):
        premium_page.select_days("25")
        premium_page.go_to_payment()

    with allure.step("Проверить открытие страницы оплаты"):
        expect(page).to_have_url(PaymentPage.URL)

    with allure.step("Сделать скриншот формы Payment"):
        pokemon_payment_screenshot = payment_page.payment_form.screenshot()

    with allure.step("Сравнить скриншот с эталоном"):
        assert_snapshot(pokemon_payment_screenshot,
                        "empty_payment_form.png")


@allure.feature("Pokemon Premium")
@allure.story("Скриншот тестирование")
@allure.title("Скриншот заполненной формы Payment")
def test_premium_payment_completed_form_screenshot(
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
    payment_page = PaymentPage(page)

    with allure.step("Открыть страницу Premium"):
        premium_page.open_page()
        expect(page).to_have_url(PremiumPage.URL)
        expect(premium_page.page_heading).to_be_visible()

    with allure.step("Выбрать 25 дней Premium"):
        premium_page.select_days("25")
        premium_page.go_to_payment()

    with allure.step("Проверить открытие страницы оплаты"):
        expect(page).to_have_url(PaymentPage.URL)

    with allure.step("Заполнить данные банковской карты"):
        payment_page.fill_card_details()
        expect(payment_page.pay_button).to_be_enabled()

    with allure.step("Сделать скриншот формы Payment"):
        pokemon_payment_screenshot = payment_page.payment_form.screenshot()

    with allure.step("Сравнить скриншот с эталоном"):
        assert_snapshot(pokemon_payment_screenshot,
                        "completed_payment_form.png")


@allure.feature("Pokemon Premium")
@allure.story("Скриншот тестирование")
@allure.title("Скриншот невалидного номера карты формы Payment")
def test_premium_payment_invalid_card_number_form_screenshot(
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
    payment_page = PaymentPage(page)

    with allure.step("Открыть страницу Premium"):
        premium_page.open_page()
        expect(page).to_have_url(PremiumPage.URL)
        expect(premium_page.page_heading).to_be_visible()

    with allure.step("Выбрать 25 дней Premium"):
        premium_page.select_days("25")
        premium_page.go_to_payment()

    with allure.step("Проверить открытие страницы оплаты"):
        expect(page).to_have_url(PaymentPage.URL)

    with allure.step("Ввод неверного номера карты"):
        payment_page.card_number_input.press_sequentially((
            invalid_card_number), delay=50
        )

    with allure.step("Проверить предупреждение 'Неверный номер "
                     "карты'"):
        expect(payment_page.invalid_card_number).to_have_attribute("style", "")

    with allure.step("Сделать скриншот формы Payment"):
        pokemon_payment_screenshot = payment_page.payment_form.screenshot()

    with allure.step("Сравнить скриншот с эталоном"):
        assert_snapshot(pokemon_payment_screenshot,
                        "invalid_number_payment_form.png")


@allure.feature("Pokemon Premium")
@allure.story("Скриншот тестирование")
@allure.title("Скриншот невалидной даты карты формы Payment")
def test_premium_payment_invalid_card_date_form_screenshot(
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
    payment_page = PaymentPage(page)

    with allure.step("Открыть страницу Premium"):
        premium_page.open_page()
        expect(page).to_have_url(PremiumPage.URL)
        expect(premium_page.page_heading).to_be_visible()

    with allure.step("Выбрать 25 дней Premium"):
        premium_page.select_days("25")
        premium_page.go_to_payment()

    with allure.step("Проверить открытие страницы оплаты"):
        expect(page).to_have_url(PaymentPage.URL)

    with allure.step("Ввод неверной даты карты"):
        payment_page.card_date_input.fill(invalid_date)
        payment_page.card_date_input.press("Tab")

    with allure.step("Проверить предупреждение 'Неверный срок"):
        expect(payment_page.invalid_date_number).to_have_attribute("style", "")

    with allure.step("Сделать скриншот формы Payment"):
        pokemon_payment_screenshot = payment_page.payment_form.screenshot()

    with allure.step("Сравнить скриншот с эталоном"):
        assert_snapshot(pokemon_payment_screenshot,
                        "invalid_date_number_payment_form.png")




#   $env:PWDEBUG=1; tests/screenshot/test_screenshot_payment_form.py
#   pytest tests/screenshot/test_screenshot_payment_form.py::test_premium_payment_completed_form_screenshot --update-snapshots
