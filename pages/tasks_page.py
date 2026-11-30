from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class TasksPage(BasePage):
    # Locators
    TASK_INPUT = (By.ID, "task")
    DEADLINE_INPUT = (By.ID, "deadline")
    ADD_BUTTON = (By.CSS_SELECTOR, "input[type='submit'][value='Add']")
    LOGOUT_LINK = (By.LINK_TEXT, "Logout")
    HEADING = (By.TAG_NAME, "h1")

    # Locators that depend on the task text
    @staticmethod
    def _row(task_text):
        return (By.XPATH, f"//tr[td[1][normalize-space()='{task_text}']]")

    @staticmethod
    def _status_cell(task_text):
        return (By.XPATH, f"//tr[td[1][normalize-space()='{task_text}']]/td[3]")

    @staticmethod
    def _row_link(task_text, link_text):
        return (
            By.XPATH,
            f"//tr[td[1][normalize-space()='{task_text}']]"
            f"//a[normalize-space()='{link_text}']",
        )

    # Actions
    def open_page(self):
        self.open("/tasks")

    def add_task(self, text, deadline="2026-12-31"):
        self.type(self.TASK_INPUT, text)
        # Date inputs depend on the browser's language settings,
        # so we set the value directly (format: YYYY-MM-DD).
        field = self.find(self.DEADLINE_INPUT)
        self.driver.execute_script(
            "arguments[0].value = arguments[1];", field, deadline
        )
        self.click(self.ADD_BUTTON)

    def is_task_listed(self, text):
        return self.is_visible(self._row(text))

    def wait_until_task_gone(self, text):
        self.wait.until(EC.invisibility_of_element_located(self._row(text)))

    def get_task_status(self, text):
        return self.get_text(self._status_cell(text))

    def wait_for_status(self, text, expected):
        self.wait.until(
            EC.text_to_be_present_in_element(self._status_cell(text), expected)
        )

    def delete_task(self, text):
        self.click(self._row_link(text, "Delete"))

    def mark_done(self, text):
        self.click(self._row_link(text, "Mark as done"))

    def mark_pending(self, text):
        self.click(self._row_link(text, "Mark as pending"))

    def logout(self):
        self.click(self.LOGOUT_LINK)