
import allure
from playwright.sync_api import expect

from pages.premium_page import PremiumPage
from pages.payment_page import PaymentPage

from tests.data.test_data import ( BASE_URL_API )


@allure.feature("Pokemon Premium")
@allure.story("Покупка подписки")
@allure.title("Успешная покупка Premium")
def test_buy_premium(
    login_user,
    premium_disabled,
    api_session
):
    page = login_user

    premium_page = PremiumPage(page)
    payment_page = PaymentPage(page)

    with allure.step("Открыть страницу Premium"):
        premium_page.open_page()
        expect(page).to_have_url(PremiumPage.URL)
        expect(premium_page.page_heading).to_be_visible()

    with allure.step("Выбрать количество дней Premium"):
        premium_page.select_days("25")
        premium_page.go_to_payment()

    with allure.step("Проверить открытие страницы оплаты"):
        expect(page).to_have_url(PaymentPage.URL)

    with allure.step("Заполнить данные банковской карты"):
        payment_page.fill_card_details()
        expect(payment_page.pay_button).to_be_enabled()

    with allure.step("Выполнить оплату"):
        payment_page.pay()

    with allure.step("Ввести код подтверждения оплаты"):
        expect(payment_page.secure_code_input).to_be_visible()
        payment_page.enter_secure_code()

    with allure.step("Проверить успешную покупку"):
        expect(payment_page.success_heading).to_be_visible(
            timeout=10000
        )

    with allure.step("Проверить активацию Premium через API"):
        response = api_session.get(
            BASE_URL_API + "/me"
        )

        assert response.status_code == 200, response.text
        assert response.json()["data"][0]["is_premium"] is True


@allure.feature("Pokemon Premium")
@allure.story("Отмена подписки")
@allure.title("Успешная отмена Premium")
def test_cancel_premium(
    login_user,
    premium_enabled,
    api_session
):
    page = login_user

    premium_page = PremiumPage(page)

    with allure.step("Открыть страницу Premium"):
        premium_page.open_page()
        expect(page).to_have_url(PremiumPage.URL)
        expect(premium_page.page_heading).to_be_visible()

    with allure.step("Отменить подписку"):
        premium_page.cancel_subscription()

    with allure.step("Проверить сообщение об отмене подписки"):
        expect(premium_page.cancel_success_message).to_be_visible(
            timeout=10000
        )

    with allure.step("Проверить деактивацию Premium через API"):
        response = api_session.get(f"{BASE_URL_API}/me")

        assert response.status_code == 200, response.text
        assert response.json()["data"][0]["is_premium"] is False