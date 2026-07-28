import pytest
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import uuid
from locators import *
from tests.helpers import fill_input
from tests.data import EXISTING_EMAIL, EXISTING_PASSWORD, INVALID_EMAIL, REGISTRATION_PASSWORD

class TestRegistration:

    def test_successful_registration(self, driver):
        email = f'{uuid.uuid4()}@test.com'
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(LOGIN_REGISTRATION_BUTTON)).click()
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(NO_ACCOUNT_BUTTON)).click()
        WebDriverWait(driver, 5).until(expected_conditions.presence_of_element_located(EMAIL_FIELD))
        fill_input(driver, EMAIL_FIELD, email)
        fill_input(driver, PASSWORD_FIELD, REGISTRATION_PASSWORD)
        fill_input(driver, CONFIRM_PASSWORD_FIELD, REGISTRATION_PASSWORD)
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(CREATE_ACCOUNT_BUTTON)).click()
        user_name = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(USER_NAME))
        assert user_name.text == 'User.'

    def test_invalid_email_registration(self, driver):
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(LOGIN_REGISTRATION_BUTTON)).click()
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(NO_ACCOUNT_BUTTON)).click()
        WebDriverWait(driver, 5).until(expected_conditions.presence_of_element_located(EMAIL_FIELD))
        fill_input(driver, EMAIL_FIELD, INVALID_EMAIL)
        fill_input(driver, PASSWORD_FIELD, REGISTRATION_PASSWORD)
        fill_input(driver, CONFIRM_PASSWORD_FIELD, REGISTRATION_PASSWORD)
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(CREATE_ACCOUNT_BUTTON)).click()
        error = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(ERROR_MESSAGE))
        assert error.is_displayed()

    def test_existing_user_registration(self, driver):
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(LOGIN_REGISTRATION_BUTTON)).click()
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(NO_ACCOUNT_BUTTON)).click()
        WebDriverWait(driver, 5).until(expected_conditions.presence_of_element_located(EMAIL_FIELD))
        fill_input(driver, EMAIL_FIELD, EXISTING_EMAIL)
        fill_input(driver, PASSWORD_FIELD, EXISTING_PASSWORD)
        fill_input(driver, CONFIRM_PASSWORD_FIELD, EXISTING_PASSWORD)
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(CREATE_ACCOUNT_BUTTON)).click()
        error = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(ERROR_MESSAGE))
        assert error.is_displayed()