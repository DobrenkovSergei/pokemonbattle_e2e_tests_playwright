import os

from playwright.sync_api import expect

from pages.premium_page import PremiumPage
from pages.payment_page import PaymentPage

from tests.data.test_data import ( BASE_URL_API )


def test_buy_premium(
    login_user,
    premium_disabled,
    api_session
):
    page = login_user

    premium_page = PremiumPage(page)
    payment_page = PaymentPage(page)

    # Открываем страницу Premium
    premium_page.open_page()

    expect(page).to_have_url(PremiumPage.URL)
    expect(premium_page.page_heading).to_be_visible()

    # Выбираем количество дней и переходим к оплате
    premium_page.select_days("25")
    premium_page.proceed_to_payment()

    expect(page).to_have_url(PaymentPage.URL)

    # Заполнение полей карты
    payment_page.fill_card_details()
    expect(payment_page.pay_button).to_be_enabled()

    payment_page.pay()
    expect(payment_page.secure_code_input).to_be_visible()

    # Подтверждаем оплату
    payment_page.enter_secure_code()

    expect(payment_page.success_heading).to_be_visible(
        timeout=10000
    )

    # Проверка результата оплаты через API
    response = api_session.get(
        BASE_URL_API + "/me"
    )

    assert response.status_code == 200

    body = response.json()

    assert body["data"][0]["is_premium"] is True

def test_cancel_premium(
    login_user,
    premium_enabled,
    api_session
):
    page = login_user

    premium_page = PremiumPage(page)

    premium_page.open_page()

    expect(page).to_have_url(PremiumPage.URL)
    expect(premium_page.page_heading).to_be_visible()

    # Находим и нажимаем кнопку отмены подписки
    premium_page.cancel_subscription()

    expect(premium_page.cancel_success_message).to_be_visible(
        timeout=10000
    )

    # Проверка результата через API: убеждаемся, что is_premium стал False
    response = api_session.get(f"{BASE_URL_API}/me")

    assert response.status_code == 200, (
        f"Не удалось получить профиль: {response.text}")

    body = response.json()

    assert body["data"][0]["is_premium"] is False, (
        "Статус is_premium остался True после отмены"
    )
