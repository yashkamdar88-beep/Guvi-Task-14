from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class LoginPage(BasePage):

    # Locators
    EMAIL_INPUT = (By.XPATH, "//input[@type='text']")
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[@type='submit']")
    ERROR_MESSAGE = (
        By.XPATH,
        "//p[contains(@class,'Mui-error') and contains(text(),'Incorrect')]"
    )

    PROFILE_ICON = (By.XPATH, "//img[@id='profile-click-icon']")
    CUSTOM_CLOSE_BUTTON = (By.XPATH, "//button[@class='custom-close-button']")
    LOGOUT_BUTTON = (By.XPATH, "//div[text()='Log out']")

    # Actions
    def login(self, username, password):
        self.send_keys(self.EMAIL_INPUT, username)
        self.send_keys(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

        self.wait.until(
            lambda d: d.execute_script("return document.readyState") == "complete"
        )

    def is_login_successful(self):
        try:
            self.wait.until(lambda driver: "dashboard" in driver.current_url.lower())
            return True
        except:
            return False

    def is_login_failed(self):
        return "dashboard" not in self.driver.current_url.lower()

    def is_username_visible(self):
        return self.wait_for_element(self.EMAIL_INPUT).is_displayed()

    def is_password_visible(self):
        return self.wait_for_element(self.PASSWORD_INPUT).is_displayed()

    def is_login_button_enabled(self):
        return self.wait_for_element(self.LOGIN_BUTTON).is_enabled()

    def logout(self):
        # Click profile icon
        self.wait.until(EC.element_to_be_clickable(self.CUSTOM_CLOSE_BUTTON)).click()
        self.wait.until(
            EC.element_to_be_clickable(self.PROFILE_ICON)
        ).click()

        # Click logout
        self.wait.until(
            EC.element_to_be_clickable(self.LOGOUT_BUTTON)
        ).click()

        # Wait until login page appears
        self.wait.until(EC.url_contains("login"))