import uuid

import pytest

from pages.login_page import LoginPage
from pages.tasks_page import TasksPage


@pytest.fixture
def tasks_page(driver, live_server, test_user):
    """A browser that is already logged in and sitting on the tasks page."""
    login_page = LoginPage(driver, base_url=live_server)
    login_page.open_page()
    login_page.login(test_user["uid"], test_user["password"])
    login_page.wait.until(lambda d: "/tasks" in d.current_url)
    return TasksPage(driver, base_url=live_server)


@pytest.fixture
def task_text():
    """A unique task name so tests never clash with each other."""
    return f"Task {uuid.uuid4().hex[:8]}"


def test_add_task_appears_in_list(tasks_page, task_text):
    tasks_page.add_task(task_text)

    assert tasks_page.is_task_listed(task_text)


def test_new_task_is_pending(tasks_page, task_text):
    tasks_page.add_task(task_text)

    assert tasks_page.is_task_listed(task_text)
    assert tasks_page.get_task_status(task_text) == "Pending"


def test_mark_task_as_done(tasks_page, task_text):
    tasks_page.add_task(task_text)
    tasks_page.mark_done(task_text)

    tasks_page.wait_for_status(task_text, "Done")
    assert tasks_page.get_task_status(task_text) == "Done"


def test_mark_done_task_as_pending_again(tasks_page, task_text):
    tasks_page.add_task(task_text)
    tasks_page.mark_done(task_text)
    tasks_page.wait_for_status(task_text, "Done")

    tasks_page.mark_pending(task_text)

    tasks_page.wait_for_status(task_text, "Pending")
    assert tasks_page.get_task_status(task_text) == "Pending"


def test_delete_task_removes_it_from_list(tasks_page, task_text):
    tasks_page.add_task(task_text)
    assert tasks_page.is_task_listed(task_text)

    tasks_page.delete_task(task_text)

    tasks_page.wait_until_task_gone(task_text)
    assert not tasks_page.is_task_listed(task_text)


def test_logout_returns_to_login_page(tasks_page):
    tasks_page.logout()

    tasks_page.wait.until(lambda d: "/login" in d.current_url)
    assert "/login" in tasks_page.current_url()