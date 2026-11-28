from pages.login_page import LoginPage


def test_valid_login_reaches_tasks_page(driver, live_server, test_user):
    login_page = LoginPage(driver, base_url=live_server)
    login_page.open_page()
    login_page.login(test_user["uid"], test_user["password"])

    login_page.wait.until(lambda d: "/tasks" in d.current_url)
    assert "/tasks" in login_page.current_url()