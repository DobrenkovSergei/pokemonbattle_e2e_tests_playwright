import os

from playwright.sync_api import expect

from tests.data.test_data import ( BASE_URL_API )


def test_buy_premium(
    login_user,
    premium_disabled,
    api_session
):
    page = login_user

    page.goto("https://pokemonbattle.ru/premium")

    expect(page).to_have_url(
        "https://pokemonbattle.ru/premium"
    )
    page.locator("input[name='day']").fill("25")
    page.get_by_role("button", name="Перейти к оплате").click()

    expect(page).to_have_url("https://pokemonbattle.ru/payment/0")

    # Заполнение полей карты
    page.get_by_role("textbox", name="0000 0000 0000").fill(os.getenv(
        "CARD_NUMBER"))

    page.get_by_role("textbox", name="00/00").fill(os.getenv("CARD_DATE"))

    page.get_by_role("textbox", name="000", exact=True).fill(os.getenv("CVV"))

    page.get_by_role("textbox", name="GERMAN DOLNIKOV").press_sequentially(os.getenv(
        "CARD_NAME"), delay=50)

    expect(page.get_by_role("button", name="Оплатить")).to_be_enabled()
    page.get_by_role("button", name="Оплатить").click()

    secure_input = page.get_by_role("textbox", name="00000")
    secure_input.wait_for(state="visible", timeout=10000)
    secure_input.fill(os.getenv("SECURE_CODE"))

    # page.get_by_role("textbox", name="00000").fill(os.getenv("SECURE_CODE"))
    page.get_by_role("button", name="Оплатить").click()

    expect(page.get_by_role("heading", name="Покупка прошла "
                                       "успешно")).to_be_visible(timeout=10000)
    # Проверка результата оплаты
    # Здесь проверим сообщение об успешной покупке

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

    page.goto("https://pokemonbattle.ru/premium")

    expect(page).to_have_url("https://pokemonbattle.ru/premium")
    # Находим и нажимаем кнопку отмены подписки
    page.get_by_role("button", name="Отменить подписку").click()
    # Находим и нажимаем кнопку отмены в окне подтверждения
    page.get_by_role("button", name="Отменить подписку").click()

    # Проверяем в UI, что статус изменился
    expect(page.get_by_text("Вы отменили подписку :(",
                            exact=True)).to_be_visible(timeout=2000)

    # Проверка результата через API: убеждаемся, что is_premium стал False
    response = api_session.get(f"{BASE_URL_API}/me")
    assert response.status_code == 200, f"Не удалось получить профиль: {response.text}"

    body = response.json()
    assert body["data"][0]["is_premium"] is False, "Статус is_premium остался True после отмены"
