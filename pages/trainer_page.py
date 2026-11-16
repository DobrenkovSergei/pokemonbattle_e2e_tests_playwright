
from pages.base_page import BasePage
from tests.data.test_data import TRAINER_ID


class TrainerPage(BasePage):
    URL = f"{BasePage.BASE_URL}/trainer/{TRAINER_ID}"

    @property
    def trainer_name(self):
        return self.page.get_by_role(
            "heading", name="Sergei-D"
        )

    @property
    def premium_section(self):
        return self.page.locator("div[data-qa='premium']")

    @property
    def beginning_achievement(self):
        return self.page.locator("#beginning")

    @property
    def trainer_specifications(self):
        return self.page.locator(".single_page_body_content_inner_box")

    @property
    def trainer_achievements(self):
        return self.page.locator(".achievements")

    @property
    def trainer_level(self):
        return self.page.locator(
        ".single_page_body_content_inner_top_list_attr_one"
    ).filter(has_text="Уровень")

    @property
    def trainer_pokeballs(self):
        return self.page.locator(
        ".single_page_body_content_inner_top_list_attr_one"
    ).filter(has_text="Покеболы")

    @property
    def trainer_id(self):
        return self.page.locator("div.copy_number_id:visible")

    @property
    def trainer_city(self):
        return self.page.locator(":text-is('Belgrade')")

    @property
    def trainer_place(self):
        return self.page.locator(".attr_rate_trainer > span + div")

    def open_premium(self):
        self.premium_section.click()


