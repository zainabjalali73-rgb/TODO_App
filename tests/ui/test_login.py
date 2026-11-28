import pytest

from pages.login_page import LoginPage


@pytest.fixture
def login_page(driver, live_server):
    page = LoginPage(driver, base_url=live_server)
    page.open_page()
    return page


def test_valid_login_goes_to_tasks_page(login_page, test_user):
    login_page.login(test_user["uid"], test_user["password"])

    login_page.wait.until(lambda d: "/tasks" in d.current_url)
    assert "/tasks" in login_page.current_url()


def test_wrong_password_shows_error(login_page, test_user):
    login_page.login(test_user["uid"], "Wrong@1234")

    messages = login_page.get_all_flash_messages()
    assert "InCorrect Username or Password" in messages
    assert "/tasks" not in login_page.current_url()


def test_unknown_user_shows_error(login_page):
    login_page.login("nouser99@x", "Test@1234")

    messages = login_page.get_all_flash_messages()
    assert "User does not exist" in messages
    assert "/tasks" not in login_page.current_url()


@pytest.mark.parametrize(
    "user_id, password",
    [
        ("", ""),
        ("someuser1@x", ""),
        ("", "Test@1234"),
    ],
)
def test_empty_fields_show_alert(login_page, user_id, password):
    login_page.login(user_id, password)

    assert login_page.get_alert_text() == "Please enter a UID and Password"


def test_uppercase_user_id_shows_alert(login_page):
    login_page.login("ADMIN", "Test@1234")

    assert login_page.get_alert_text() == "Invalid Username format"