import uuid

import pytest

from app import Users, db
from app import app as flask_app
from pages.login_page import LoginPage
from pages.register_page import RegisterPage


@pytest.fixture
def new_user_data():
    """Valid registration details, removed from the database after the test."""
    data = {
        "uid": f"new{uuid.uuid4().hex[:6]}@t",
        "first": "Sam",
        "last": "Tester",
        "password": "Test@1234",
    }
    yield data
    with flask_app.app_context():
        Users.query.filter_by(_id=data["uid"]).delete()
        db.session.commit()


@pytest.fixture
def register_page(driver, live_server):
    page = RegisterPage(driver, base_url=live_server)
    page.open_page()
    return page


def test_register_new_user_goes_to_login(register_page, new_user_data):
    register_page.register(
        new_user_data["uid"],
        new_user_data["first"],
        new_user_data["last"],
        new_user_data["password"],
    )

    register_page.wait.until(lambda d: "/login" in d.current_url)
    assert "/login" in register_page.current_url()


def test_registered_user_can_log_in(register_page, new_user_data, driver, live_server):
    register_page.register(
        new_user_data["uid"],
        new_user_data["first"],
        new_user_data["last"],
        new_user_data["password"],
    )
    register_page.wait.until(lambda d: "/login" in d.current_url)

    login_page = LoginPage(driver, base_url=live_server)
    login_page.login(new_user_data["uid"], new_user_data["password"])

    login_page.wait.until(lambda d: "/tasks" in d.current_url)
    assert "/tasks" in login_page.current_url()


def test_weak_password_shows_error(register_page, new_user_data):
    register_page.register(
        new_user_data["uid"], new_user_data["first"], new_user_data["last"], "Test1234"
    )

    assert register_page.get_flash_message() == "Invalid password"
    assert "/register" in register_page.current_url()


def test_name_with_digits_shows_alert(register_page):
    register_page.enter_first_name("Sam1")

    assert register_page.get_alert_text() == "Only Alphabets allowed."


def test_user_id_without_special_character_shows_error(register_page, new_user_data):
    register_page.register(
        "nospecial1",
        new_user_data["first"],
        new_user_data["last"],
        new_user_data["password"],
    )

    assert register_page.get_flash_message() == "Invalid UID"