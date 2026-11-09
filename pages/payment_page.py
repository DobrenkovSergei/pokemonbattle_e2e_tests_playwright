
import os

from playwright.sync_api import expect

from pages.base_page import BasePage


class PaymentPage(BasePage):
    URL = f"{BasePage.BASE_URL}/payment/0"

    @property
    def card_number_input(self):
        return self.page.get_by_role(
            "textbox",
            name="0000 0000 0000"
        )

    @property
    def card_date_input(self):
        return self.page.get_by_role(
            "textbox",
            name="00/00"
        )

    @property
    def cvv_input(self):
        return self.page.get_by_role(
            "textbox",
            name="000",
            exact=True
        )

    @property
    def card_name_input(self):
        return self.page.get_by_role(
            "textbox",
            name="GERMAN DOLNIKOV"
        )

    @property
    def secure_code_input(self):
        return self.page.get_by_role(
            "textbox",
            name="00000"
        )

    @property
    def pay_button(self):
        return self.page.get_by_role(
            "button",
            name="Оплатить"
        )

    @property
    def success_heading(self):
        return self.page.get_by_role(
            "heading",
            name="Покупка прошла успешно"
        )

    def should_be_payment_page(self):
        expect(self.page).to_have_url(self.URL)

    def fill_card_details(self):
        self.card_number_input.fill(os.getenv("CARD_NUMBER"))
        self.card_date_input.fill(os.getenv("CARD_DATE"))
        self.cvv_input.fill(os.getenv("CVV"))
        self.card_name_input.press_sequentially(
            os.getenv("CARD_NAME"),
            delay=50
        )

    def pay(self):
        expect(self.pay_button).to_be_enabled()
        self.pay_button.click()

    def enter_secure_code(self):
        expect(self.secure_code_input).to_be_visible(
            timeout=10000
        )
        self.secure_code_input.fill(os.getenv("SECURE_CODE"))
        self.pay_button.click()


