
import allure

from pages.trainer_page import TrainerPage
from pages.main_page import MainPage
from playwright.sync_api import expect


@allure.feature("Страница тренера")
@allure.story("Скриншот тестирование")
@allure.title("Скриншот характеристик и достижений тренера")
def test_screenshot_trainer_page(page, assert_snapshot):
    main_page = MainPage(page)
    trainer_page = TrainerPage(page)

    with allure.step("Открыть страницу тренера"):
        main_page.open_trainer()
    expect(page).to_have_url(TrainerPage.URL)

    with allure.step("Проверить отображение характеристик тренера"):
        expect(trainer_page.trainer_id).to_be_visible(timeout=10000)
        expect(trainer_page.trainer_specifications).to_be_visible(timeout=10000)
        expect(trainer_page.trainer_pokeballs).to_be_visible(timeout=10000)
        expect(trainer_page.trainer_level).to_be_visible(timeout=10000)
        expect(trainer_page.trainer_city).to_be_visible(timeout=10000)
        expect(trainer_page.trainer_achievements).to_be_visible(timeout=10000)

    with allure.step("Сделать скриншот характеристик тренера"):
        trainer_specifications_screenshot = (
            trainer_page.trainer_specifications.screenshot(
                animations="disabled",
                mask=[
                    trainer_page.trainer_pokeballs,
                    trainer_page.trainer_level,
                    trainer_page.trainer_achievements,
                    trainer_page.trainer_place
                ],
            )
        )
    with allure.step("Сравнить скриншот с эталоном"):
        assert_snapshot(trainer_specifications_screenshot, "trainer_specifications.png")




#  $env:PWDEBUG=1; pytest tests/screenshot/test_screenshot_trainer_page.py

#  pytest tests/screenshot/test_screenshot_trainer_page.py::test_screenshot_trainer_page --update-snapshots