## pages/login_page.py

from selenium.webdriver.common.by import By
from utils.ui_actions import click_when_clickable, type_when_visible


class LoginPage:
    URL = "https://the-internet.herokuapp.com/login"

    # Locators
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    SUBMIT = (By.CSS_SELECTOR, "button.radius")
    FLASH = (By.ID, "flash")

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(self.URL)


    def login(self, username: str, password: str):
        type_when_visible(self.driver, self.USERNAME, username)
        type_when_visible(self.driver, self.PASSWORD, password)
        click_when_clickable(self.driver, self.SUBMIT)


    def success_message(self):
        return self.driver.find_element(*self.FLASH).text