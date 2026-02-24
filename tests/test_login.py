import time
import pytest
from pages.login_page import LoginPage

URL = "https://www.zenclass.in/login"
VALID_USERNAME = "yashkamdar88@gmail.com"
VALID_PASSWORD = "Yashkamdar@9"


class TestZenPortal:

    def test_successful_login(self, driver):
        login_page = LoginPage(driver)
        login_page.open_url(URL)
        login_page.login(VALID_USERNAME, VALID_PASSWORD)
        assert login_page.is_login_successful()

    def test_unsuccessful_login(self, driver):
        login_page = LoginPage(driver)
        login_page.open_url(URL)
        login_page.login("wrong@email.com", "wrongpass")
        assert login_page.is_login_failed()

    def test_validate_input_boxes(self, driver):
        login_page = LoginPage(driver)
        login_page.open_url(URL)
        assert login_page.is_username_visible()
        assert login_page.is_password_visible()

    def test_validate_submit_button(self, driver):
        login_page = LoginPage(driver)
        login_page.open_url(URL)
        assert login_page.is_login_button_enabled()

    def test_logout_functionality(self, driver):
        login_page = LoginPage(driver)
        login_page.open_url(URL)
        login_page.login(VALID_USERNAME, VALID_PASSWORD)
        login_page.logout()
        assert "login" in driver.current_url.lower()


