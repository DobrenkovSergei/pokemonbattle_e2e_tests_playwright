from playwright.sync_api import expect

from pages.base_page import BasePage


class PremiumPage(BasePage):
    URL = f"{BasePage.BASE_URL}/premium"

    @property
    def page_heading(self):
        return self.page.get_by_role(
            "heading",
            name="Pokemon Premium"
        )


    @property
    def days_input(self):
        return self.page.locator("input[name='day']")

    @property
    def buy_button(self):
        return self.page.get_by_role(
            "button",
            name="Перейти к оплате"
        )

    @property
    def cancel_button(self):
        return self.page.get_by_role(
            "button",
            name="Отменить подписку"
        )

    @property
    def cancel_success_message(self):
        return self.page.get_by_text(
            "Вы отменили подписку :(",
            exact=True
        )

    @property
    def pokemon_premium_bloc(self):
        return self.page.locator("div.login__content.profile.k_page_main_premium")

    @property
    def pokemon_premium_price_per_day(self):
        return self.page.locator(".k_skidka_premium")

    def open_page(self):
        self.page.goto(self.URL)


    def select_days(self, days: str):
        self.days_input.fill(days)

    def go_to_payment(self):
        self.buy_button.click()

    def cancel_subscription(self):
        self.cancel_button.click()
        self.cancel_button.click()

