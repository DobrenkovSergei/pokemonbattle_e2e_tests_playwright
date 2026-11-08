from playwright.sync_api import expect


def test_open_trainer_page(login_user):
    page = login_user

    page.get_by_role("link", name="ID 21 логотип").click()

    expect(page).to_have_url("https://pokemonbattle.ru/trainer/21")

    page.get_by_role("heading", name="Sergei-D").wait_for(state="visible")

    expect(page.get_by_role("heading", name="Sergei-D")).to_contain_text(
        "Sergei-D")


def test_open_premium_from_trainer(login_user):
    page = login_user

    page.get_by_role("link", name="ID 21 логотип").click()

    expect(page).to_have_url(
        "https://pokemonbattle.ru/trainer/21"
    )

    expect(
        page.locator("div[data-qa='premium']")
    ).to_be_visible()

    page.locator("div[data-qa='premium']").click()

    expect(page).to_have_url(
        "https://pokemonbattle.ru/premium"
    )

    expect(
        page.get_by_role("heading", name="Pokemon Premium")
    ).to_be_visible()


def test_active_achievements(login_user):
    page = login_user

    page.get_by_role("link", name="ID 21 логотип").click()

    expect(page.locator("#beginning")).to_be_visible()
