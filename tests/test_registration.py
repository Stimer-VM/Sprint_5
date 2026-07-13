from data import Urls, UserData
from generators.data_generator import generate_email
from locators.locators import Locators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestRegistration:
    def test_successful_registration(self, driver):

        # Открываем главную страницу
        driver.get(Urls.STELLAR_URL)

        # Переходим в личный кабинет
        driver.find_element(
            *Locators.PERSONAL_ACCOUNT_BUTTON
        ).click()

        # Переходим на регистрацию
        driver.find_element(
            *Locators.REGISTER_LINK
        ).click()

        # Заполняем имя
        driver.find_element(
            *Locators.NAME_INPUT
        ).send_keys(UserData.TEST_NAME)

        # Заполняем email
        driver.find_element(
            *Locators.EMAIL_INPUT
        ).send_keys(generate_email())

        # Заполняем пароль
        driver.find_element(
            *Locators.PASSWORD_INPUT
        ).send_keys(UserData.TEST_PASSWORD)

        # Нажимаем кнопку регистрации
        driver.find_element(
            *Locators.REGISTER_BUTTON
        ).click()

        # Проверяем успешную регистрацию
        assert WebDriverWait(driver, 5).until(
            EC.url_contains("login")
        )


    def test_registration_with_short_password(self, driver):

        # Открываем главную страницу
        driver.get(Urls.STELLAR_URL)

        # Переходим в личный кабинет
        driver.find_element(
            *Locators.PERSONAL_ACCOUNT_BUTTON
        ).click()

        # Переходим на регистрацию
        driver.find_element(
            *Locators.REGISTER_LINK
        ).click()

        # Заполняем имя
        driver.find_element(
            *Locators.NAME_INPUT
        ).send_keys(UserData.TEST_NAME)

        # Заполняем email
        driver.find_element(
            *Locators.EMAIL_INPUT
        ).send_keys(generate_email())

        # Вводим короткий пароль
        driver.find_element(
            *Locators.PASSWORD_INPUT
        ).send_keys("12345")

        # Нажимаем регистрацию
        driver.find_element(
            *Locators.REGISTER_BUTTON
        ).click()

        # Проверяем сообщение об ошибке
        assert WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(
                Locators.PASSWORD_ERROR
            )
        ).is_displayed()