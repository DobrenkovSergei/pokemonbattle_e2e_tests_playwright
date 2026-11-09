from playwright.sync_api import expect

from pages.main_page import MainPage
from pages.trainer_page import TrainerPage
from pages.premium_page import PremiumPage


def test_open_trainer_page(login_user):
    page = login_user

    main_page = MainPage(page)
    trainer_page = TrainerPage(page)

    main_page.open_trainer()

    expect(page).to_have_url(TrainerPage.URL)
    expect(trainer_page.trainer_name).to_be_visible()
    expect(trainer_page.trainer_name).to_contain_text("Sergei-D")


def test_open_premium_from_trainer(login_user):
    page = login_user

    main_page = MainPage(page)
    trainer_page = TrainerPage(page)
    premium_page = PremiumPage(page)

    # Переходим на страницу тренера
    main_page.open_trainer()

    expect(page).to_have_url(TrainerPage.URL)
    expect(trainer_page.premium_section).to_be_visible()

    # Переходим в Premium
    trainer_page.open_premium()

    expect(page).to_have_url(PremiumPage.URL)
    expect(premium_page.page_heading).to_be_visible()


def test_active_achievements(login_user):
    page = login_user

    main_page = MainPage(page)
    trainer_page = TrainerPage(page)

    main_page.open_trainer()

    expect(page).to_have_url(TrainerPage.URL)

    # Проверяем наличие достижения
    expect(trainer_page.beginning_achievement).to_be_visible()