
from playwright.sync_api import expect

from pages.base_page import BasePage

from tests.data.test_data import card_number, card_date, cvv, card_name, secure_code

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

    @property
    def payment_form(self):
        return self.page.locator(".payment_form_card_form")

    @property
    def invalid_card_number(self):
        return self.page.get_by_text("Неверный номер карты", exact=True)

    @property
    def invalid_date_number(self):
        return self.page.get_by_text("Неверный срок", exact=True)

    def should_be_payment_page(self):
        expect(self.page).to_have_url(self.URL)

    def fill_card_details(self):
        self.card_number_input.fill(card_number)
        self.card_date_input.fill(card_date)
        self.cvv_input.fill(cvv)
        self.card_name_input.press_sequentially((
            card_name),delay=50
        )


    def pay(self):
        expect(self.pay_button).to_be_enabled()
        self.pay_button.click()

    def enter_secure_code(self):
        expect(self.secure_code_input).to_be_visible(
            timeout=10000
        )
        self.secure_code_input.fill(secure_code)
        self.pay_button.click()


