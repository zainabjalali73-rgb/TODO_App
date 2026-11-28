import os
import threading
import uuid

import pytest
from selenium import webdriver
from werkzeug.serving import make_server

from _pass import encrypt_password
from app import Todo, Users, db
from app import app as app1

TEST_PORT = 5001
BASE_URL = f"http://127.0.0.1:{TEST_PORT}"


@pytest.fixture
def app():
    app = app1
    return app


@pytest.fixture(scope="session")
def live_server():
    """Start the Flask app in a background thread for the whole test run."""
    with app1.app_context():
        db.create_all()

    server = make_server("127.0.0.1", TEST_PORT, app1, threaded=True)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield BASE_URL
    server.shutdown()


@pytest.fixture
def driver(live_server):
    """Open Chrome for one test and close it afterwards."""
    options = webdriver.ChromeOptions()
    if os.getenv("HEADLESS") == "1" or os.getenv("CI"):
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,800")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()


@pytest.fixture
def test_user():
    """Create a fresh valid user in the database, and remove it after the test."""
    uid = f"user{uuid.uuid4().hex[:6]}@t"
    password = "Test@1234"
    username = "Test User"

    with app1.app_context():
        db.session.add(
            Users(_id=uid, username=username, password=encrypt_password(password))
        )
        db.session.commit()

    yield {"uid": uid, "password": password, "username": username}

    with app1.app_context():
        Todo.query.filter_by(user=username).delete()
        Users.query.filter_by(_id=uid).delete()
        db.session.commit()