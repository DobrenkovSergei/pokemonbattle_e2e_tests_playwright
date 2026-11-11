from pages.login_page import LoginPage


def test_screenshot_login_page(page, assert_snapshot):
    login_page = LoginPage(page)
    login_page.open_page()

    full_page_screenshot = page.screenshot(full_page=True, mask=[
        login_page.version_number])
    assert_snapshot(full_page_screenshot, "login_full_page.png", threshold=0.1)


def test_screenshot_login_form(page, assert_snapshot):
    login_page = LoginPage(page)
    login_page.open_page()

    login_form_screenshot = login_page.login_form.screenshot()
    assert_snapshot(login_form_screenshot, "login_form.png")
