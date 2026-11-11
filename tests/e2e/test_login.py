import os
from playwright.sync_api import expect


def test_login_user(page):
    page.goto("https://pokemonbattle.ru/")
    page.wait_for_url("https://pokemonbattle.ru/login")
    page.get_by_role("textbox", name="Почта").click()
    page.get_by_role("textbox", name="Почта").fill(os.getenv("LOGIN"))
    page.get_by_role("textbox", name="Пароль").click()
    page.get_by_role("textbox", name="Пароль").fill(os.getenv("PASSWORD"))
    page.get_by_role("button", name="Войти").click()
    expect(page.get_by_role("link", name="ID 21 логотип")).to_be_visible()
    page.wait_for_url("https://pokemonbattle.ru/")


def test_get_options_call(page):
    page.goto("https://pokemonbattle.ru/")
    with page.expect_request(lambda r: "/v2/get_options" in r.url):
        expect(page.get_by_text("Версия")).to_be_visible()

def test_get_options_version_reply(page):
    page.goto("https://pokemonbattle.ru/")
    with page.expect_response(lambda r: "/v2/get_options" in r.url and r.status == 200):
        #expect(page.get_by_text("Версия 4.4.0")).to_be_visible()
        expect(page.locator(".style_1_caption_16_500")).to_contain_text(
            "4.4.0")
