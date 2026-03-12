# pages/login_page.py

from ..locators.login_page_locator import LoginPageElements

class LoginPage:
    def __init__(self, driver):
        self.driver = driver

    def open(self, url):
        self.driver.get(url)

    def login(self, username, password):
        self.driver.find_element(*LoginPageElements.USER_NAME).send_keys(username)
        self.driver.find_element(*LoginPageElements.USER_PASSWORD).send_keys(password)
        self.driver.find_element(*LoginPageElements.SUBMIT_BTN).click()

    def get_error_text(self):
        return self.driver.find_element(*LoginPageElements.ERROR_MESSAGE).text
