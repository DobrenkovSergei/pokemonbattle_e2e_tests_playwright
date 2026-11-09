import os
from playwright.sync_api import expect

from pages.login_page import LoginPage
from pages.main_page import MainPage


def test_login_user(page):
    login_page = LoginPage(page)
    login_page.open("https://pokemonbattle.ru/")
    login_page.should_be_login_page()
    login_page.login()
    main_page = MainPage(page)
    main_page.should_be_main_page()

    expect(main_page.trainer_badge).to_be_visible()


def test_get_options_call(page):
    login_page = LoginPage(page)
    login_page.should_show_version()


def test_get_options_version_reply(page):
    login_page = LoginPage(page)
    login_page.open_page()
    login_page.should_be_version("4.4.0")

def test_find_test_pokemon(page):
    login_page = LoginPage(page)
    login_page.open_page()
    login_page.login()

    main_page = MainPage(page)
    main_page.should_be_main_page()
    main_page.search_pokemons("spiri")
    main_page.should_find_pokemon_by_id("3538")