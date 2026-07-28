import pytest
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import *
from tests.helpers import fill_input
from tests.data import VALID_EMAIL, VALID_PASSWORD

class TestLogin:

    def test_successful_login(self, driver):
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(LOGIN_REGISTRATION_BUTTON)).click()
        WebDriverWait(driver, 5).until(expected_conditions.presence_of_element_located(EMAIL_FIELD))
        fill_input(driver, EMAIL_FIELD, VALID_EMAIL)
        fill_input(driver, PASSWORD_FIELD, VALID_PASSWORD)
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(LOGIN_BUTTON)).click()
        user_name = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(USER_NAME))
        assert user_name.text == 'User.'