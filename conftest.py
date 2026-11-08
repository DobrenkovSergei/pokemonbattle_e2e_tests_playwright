import os
import allure
import json

import pytest
import requests

from dotenv import load_dotenv
from playwright.sync_api import expect
from tests.data.test_data import PREMIUM, BASE_URL, BUY_URL, BASE_URL_API
from tests.api.api_session import ApiSession

load_dotenv()

@pytest.fixture(scope="session", autouse=True)
def load_env():
    load_dotenv()


@pytest.fixture(scope="session")
def launch_browser_args():
    return {
        "headless": False,
        "slow_mo": int(os.getenv("SLOW_MO", 0)),
    }


@pytest.fixture(scope="session")
def browser_context_args():
    return {
        "viewport": {"width": 1440, "height": 900}
    }


@pytest.fixture
def page(page):  # переопределяем стандартную фикстуру
    page.set_default_timeout(10000)
    page.set_default_navigation_timeout(15000)
    return page


@pytest.fixture(scope="session", autouse=True)
def _set_test_id_attribute(playwright):
    playwright.selectors.set_test_id_attribute("data-id")

@pytest.fixture()
def login_user(page):
    page.goto("https://pokemonbattle.ru/")
    page.wait_for_url("https://pokemonbattle.ru/login")
    page.get_by_role("textbox", name="Почта").click()
    page.get_by_role("textbox", name="Почта").fill(os.getenv("LOGIN"))
    page.get_by_role("textbox", name="Пароль").click()
    page.get_by_role("textbox", name="Пароль").fill(os.getenv("PASSWORD"))
    page.get_by_role("button", name="Войти").click()
    expect(page.get_by_role("link", name="ID 21 логотип")).to_be_visible()
    page.wait_for_url("https://pokemonbattle.ru/")
    return page


@pytest.fixture(scope="session")
def buy_session():
    token = os.getenv("POKEMONBATTLE_TOKEN")
    assert token, (
        "Переменная окружения POKEMONBATTLE_TOKEN не задана"
    )
    #"Создать API-сессию для покупки Premium":
    session = requests.Session()
    session.headers.update({
        "trainer_token": token,
    })
    api_session = ApiSession(session)

    yield api_session

    session.close()


@pytest.fixture(scope="session")
def api_session():
    token = os.getenv("POKEMONBATTLE_TOKEN")

    assert token, (
        "Переменная окружения POKEMONBATTLE_TOKEN не задана"
    )

    session = requests.Session()

    session.headers.update({
        "trainer_token": token,
    })

    api_session = ApiSession(session)

    yield api_session

    session.close()


def get_premium_status(api_session):
    response = api_session.get(BASE_URL_API + "/me")

    assert response.status_code == 200, response.text

    return response.json()["data"][0]["is_premium"]


def set_premium_status(
    buy_session,
    api_session,
    status
):
    current_status = get_premium_status(api_session)

    if current_status == status:
        return

    if status:
        response = buy_session.post(
            BUY_URL + "/payments",
            json=PREMIUM
        )
    else:
        response = buy_session.post(
            BUY_URL + "/cancel_premium"
        )

    assert response.status_code == 200, response.text

    assert get_premium_status(api_session) == status


@pytest.fixture
def premium_state(buy_session, api_session):
    original_status = get_premium_status(api_session)

    yield original_status

    with allure.step("Восстановить исходное состояние Premium"):
        set_premium_status(
            buy_session,
            api_session,
            original_status
        )


@pytest.fixture
def premium_disabled(
    premium_state,
    buy_session,
    api_session
):
    with allure.step("Подготовить аккаунт без Premium"):
        set_premium_status(
            buy_session,
            api_session,
            False
        )

    yield


@pytest.fixture
def premium_enabled(
    premium_state,
    buy_session,
    api_session
):
    with allure.step("Подготовить аккаунт с активным Premium"):
        set_premium_status(
            buy_session,
            api_session,
            True
        )

    yield
