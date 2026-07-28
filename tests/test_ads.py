import pytest
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import *
from tests.helpers import fill_input, fill_textarea
from tests.data import VALID_EMAIL, VALID_PASSWORD, AD_NAME, AD_DESCRIPTION, AD_PRICE

class TestAds:

    def test_create_ad_unauthorized(self, driver):
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(PLACE_AD_BUTTON)).click()
        modal = WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AUTH_REQUIRED_MODAL))
        assert modal.is_displayed()

    def test_create_ad_authorized(self, driver):
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(LOGIN_REGISTRATION_BUTTON)).click()
        WebDriverWait(driver, 5).until(expected_conditions.presence_of_element_located(EMAIL_FIELD))
        fill_input(driver, EMAIL_FIELD, VALID_EMAIL)
        fill_input(driver, PASSWORD_FIELD, VALID_PASSWORD)
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(LOGIN_BUTTON)).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(USER_NAME))
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(PLACE_AD_BUTTON)).click()
        WebDriverWait(driver, 5).until(expected_conditions.presence_of_element_located(AD_NAME_FIELD))
        fill_input(driver, AD_NAME_FIELD, AD_NAME)
        fill_textarea(driver, AD_DESCRIPTION_FIELD, AD_DESCRIPTION)
        fill_input(driver, AD_PRICE_FIELD, AD_PRICE)
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(AD_CATEGORY_FIELD)).click()
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(AD_CITY_FIELD)).click()
        radio = WebDriverWait(driver, 5).until(expected_conditions.presence_of_element_located(AD_CONDITION_NEW))
        driver.execute_script("arguments[0].scrollIntoView(true);", radio)
        driver.execute_script("arguments[0].click();", radio)
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(PUBLISH_BUTTON)).click()
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(USER_AVATAR)).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(MY_ADS))
        ad = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(AD_TITLE))
        assert ad.is_displayed()