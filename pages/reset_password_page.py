from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ResetPasswordPage(BasePage):
    # Locators
    USER_ID = (By.ID, "uid")  # read-only, filled in by the app
    PASSWORD = (By.ID, "pwd")
    SUBMIT = (By.ID, "submit-form")
    FLASH_MESSAGE = (By.CSS_SELECTOR, "p.flash")

    # Actions
    def get_user_id(self):
        return self.find(self.USER_ID).get_attribute("value")

    def reset_password(self, new_password):
        self.type(self.PASSWORD, new_password)
        self.click(self.SUBMIT)

    def get_flash_message(self):
        return self.get_text(self.FLASH_MESSAGE)