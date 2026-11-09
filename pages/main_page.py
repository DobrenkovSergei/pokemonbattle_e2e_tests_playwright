from playwright.sync_api import expect

from pages.base_page import BasePage


class MainPage(BasePage):

    URL = BasePage.BASE_URL


    @property
    def trainer_badge(self):
        return self.page.get_by_role("link", name="ID 21 логотип")

    @property
    def pokemon_search_input(self):
        return self.page.get_by_role("textbox", name="Поиск")

    def should_be_main_page(self):
        expect(self.page).to_have_url(f"{self.URL}/")

    def search_pokemons(self, name_or_id: str):
        self.pokemon_search_input.fill(name_or_id)

    def should_find_pokemon_by_id(self, target_id: str):
        self.page.get_by_test_id(target_id)

    def open_trainer(self):
        self.trainer_badge.click()

