import pytest
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import *
from conftest import fill_input

class TestLogin:

    def test_successful_login(self, driver):
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(LOGIN_REGISTRATION_BUTTON)).click()
        WebDriverWait(driver, 5).until(expected_conditions.presence_of_element_located(EMAIL_FIELD))
        fill_input(driver, EMAIL_FIELD, 'test@test.ru')
        fill_input(driver, PASSWORD_FIELD, '2026')
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(LOGIN_BUTTON)).click()

        user_name = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(USER_NAME))
        assert user_name.text == 'User.'