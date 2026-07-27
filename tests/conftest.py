import pytest
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get('https://qa-desk.education-services.ru/')
    yield driver
    driver.quit()

def fill_input(driver, locator, value):
    WebDriverWait(driver, 5).until(expected_conditions.presence_of_element_located(locator))
    element = driver.find_element(*locator)
    driver.execute_script("""
        var setter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, 'value').set;
        setter.call(arguments[0], arguments[1]);
        arguments[0].dispatchEvent(new Event('input', { bubbles: true }));
        arguments[0].dispatchEvent(new Event('change', { bubbles: true }));
    """, element, value)

def fill_textarea(driver, locator, value):
    element = WebDriverWait(driver, 5).until(expected_conditions.presence_of_element_located(locator))
    driver.execute_script("arguments[0].scrollIntoView(true);", element)
    driver.execute_script("arguments[0].removeAttribute('readonly');", element)
    driver.execute_script("arguments[0].removeAttribute('disabled');", element)
    driver.execute_script("arguments[0].style.display = 'block';", element)
    driver.execute_script("arguments[0].style.visibility = 'visible';", element)
    driver.execute_script("arguments[0].value = arguments[1];", element, value)
    driver.execute_script("arguments[0].dispatchEvent(new Event('input', { bubbles: true }));", element)
    driver.execute_script("arguments[0].dispatchEvent(new Event('change', { bubbles: true }));", element)