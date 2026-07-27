from selenium.webdriver.common.by import By

# Главная страница
LOGIN_REGISTRATION_BUTTON = (By.XPATH, "//button[text()='Вход и регистрация']")
PLACE_AD_BUTTON = (By.XPATH, "//button[text()='Разместить объявление']")
USER_AVATAR = (By.CLASS_NAME, 'circleSmall')
USER_NAME = (By.CLASS_NAME, 'profileText')

# Форма входа
LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
NO_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Нет аккаунта']")

# Форма регистрации
ALREADY_HAVE_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Уже есть аккаунт']")
CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Создать аккаунт']")
EMAIL_FIELD = (By.NAME, 'email')
PASSWORD_FIELD = (By.NAME, 'password')
CONFIRM_PASSWORD_FIELD = (By.NAME, 'submitPassword')
ERROR_MESSAGE = (By.CLASS_NAME, 'input_span__yWPqB')

# Форма создания объявления
AD_NAME_FIELD = (By.NAME, 'name')
AD_DESCRIPTION_FIELD = (By.NAME, 'description')
AD_PRICE_FIELD = (By.NAME, 'price')
AD_CATEGORY_FIELD = (By.NAME, 'category')
AD_CITY_FIELD = (By.NAME, 'city')
AD_CONDITION_NEW = (By.XPATH, "//input[@name='condition' and @value='Новый']")
AD_CONDITION_USED = (By.XPATH, "//input[@name='condition' and @value='Б/У']")
PUBLISH_BUTTON = (By.XPATH, "//button[text()='Опубликовать']")
AD_TITLE = (By.XPATH, "//h2[text()='Тестовое объявление']")

# Профиль
LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выйти']")
MY_ADS = (By.XPATH, "//h1[text()='Мои объявления']")

# Модальное окно
AUTH_REQUIRED_MODAL = (By.XPATH, "//h1[text()='Чтобы разместить объявление, авторизуйтесь']")