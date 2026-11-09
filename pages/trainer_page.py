
from pages.base_page import BasePage


class TrainerPage(BasePage):
    URL = f"{BasePage.BASE_URL}/trainer/21"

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


    def open_premium(self):
        self.premium_section.click()


