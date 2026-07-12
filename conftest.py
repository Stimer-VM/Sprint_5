import pytest
from selenium import webdriver
from data import Urls, UserData
from generators.data_generator import generate_email
from locators.locators import Locators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(Urls.STELLAR_URL)
    
    yield driver

    driver.quit()

@pytest.fixture
def register_user(driver):

    email = generate_email()
    password = UserData.TEST_PASSWORD

    # Переходим в личный кабинет
    driver.find_element(*Locators.PERSONAL_ACCOUNT_BUTTON).click()

    # Переходим на регистрацию
    driver.find_element(*Locators.REGISTER_LINK).click()

    # Заполняем форму
    driver.find_element(*Locators.NAME_INPUT).send_keys(UserData.TEST_NAME)
    driver.find_element(*Locators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*Locators.PASSWORD_INPUT).send_keys(password)

    # Регистрируем пользователя
    driver.find_element(*Locators.REGISTER_BUTTON).click()
    
    # Ждём переход на страницу логина после регистрации
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            Locators.LOGIN_BUTTON
        )
    )
    
    return {
        "email": email,
        "password": password
    }