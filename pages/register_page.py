from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class RegisterPage(BasePage):
    # Locators
    USER_ID = (By.ID, "uid")
    FIRST_NAME = (By.ID, "fname")
    LAST_NAME = (By.ID, "lname")
    PASSWORD = (By.ID, "pwd")
    SUBMIT = (By.ID, "submit-form")
    SIGN_IN_LINK = (By.LINK_TEXT, "Sign In")
    FLASH_MESSAGE = (By.CSS_SELECTOR, "p.flash")

    # Actions
    def open_page(self):
        self.open("/register")

    def register(self, user_id, first_name, last_name, password):
        self.type(self.USER_ID, user_id)
        self.type(self.FIRST_NAME, first_name)
        self.type(self.LAST_NAME, last_name)
        self.type(self.PASSWORD, password)
        self.click(self.SUBMIT)

    def get_flash_message(self):
        return self.get_text(self.FLASH_MESSAGE)

    def go_to_login(self):
        self.click(self.SIGN_IN_LINK)

    def enter_first_name(self, first_name):
        self.type(self.FIRST_NAME, first_name)