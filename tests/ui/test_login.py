## tests/test_login.py
import pytest
from pages.login_page import LoginPage


def test_login_success(driver, test_logger):
    page = LoginPage(driver)
    page.open()
    page.login("tomsmith", "SuperSecretPassword!")
    msg = page.success_message()
    test_logger.info("Login result: %s", msg)
    assert "You logged into a secure area!" in msg