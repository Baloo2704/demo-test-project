## utils/ui_actions.py

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import StaleElementReferenceException


def click_when_clickable(driver, locator, timeout=10, attempts=3):
    el = WebDriverWait(driver, timeout).until(EC.element_to_be_clickable(locator))
    for _ in range(attempts):
        try:
            el.click()
            return
        except StaleElementReferenceException:
            el = WebDriverWait(driver, 2).until(EC.element_to_be_clickable(locator))
    raise


def type_when_visible(driver, locator, text, timeout=10):
    el = WebDriverWait(driver, timeout).until(EC.visibility_of_element_located(locator))
    el.clear()
    el.send_keys(text)
    return el


# Example locators usage
USERNAME = (By.ID, "username")
PASSWORD = (By.ID, "password")
SUBMIT = (By.ID, "submit")