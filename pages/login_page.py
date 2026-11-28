from selenium.webdriver.common.by import By

from pages.base_page import BasePage

class LoginPage(BasePage):
    # Locators
    USER_ID = (By.ID, "uid")
    PASSWORD = (By.ID, "pwd")
    SUBMIT = (By.ID, "submit-form")
    REGISTER_LINK = (By.LINK_TEXT, "Register")
    FORGOT_LINK = (By.LINK_TEXT, "Forgot Password?")
    FLASH_MESSAGE = (By.CSS_SELECTOR, "p.flash")

    # Actions
    def open_page(self):
        self.open("/login")

    def login(self, user_id, password):
        self.type(self.USER_ID, user_id)
        self.type(self.PASSWORD, password)
        self.click(self.SUBMIT)

    def get_flash_message(self):
        return self.get_text(self.FLASH_MESSAGE)

    def go_to_register(self):
        self.click(self.REGISTER_LINK)

    def get_all_flash_messages(self):
        self.find(self.FLASH_MESSAGE)  # wait until at least one message shows
        elements = self.driver.find_elements(*self.FLASH_MESSAGE)
        return [element.text for element in elements]