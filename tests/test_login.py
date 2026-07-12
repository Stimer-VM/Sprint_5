from data import Urls, UserData
from locators.locators import Locators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestLogin:

    def test_login_from_main_page(self, driver):

        # Открываем главную страницу
        driver.get(Urls.STELLAR_URL)

        # Нажимаем "Войти в аккаунт"
        driver.find_element(*Locators.LOGIN_BUTTON_MAIN).click()

        # Заполняем Email
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(Locators.EMAIL_INPUT)
        ).send_keys(UserData.TEST_EMAIL)

        # Заполняем пароль
        driver.find_element(
            *Locators.PASSWORD_INPUT
        ).send_keys(UserData.TEST_PASSWORD)

        # Нажимаем "Войти"
        driver.find_element(
            *Locators.LOGIN_BUTTON
        ).click()

        # Переходим в личный кабинет
        WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable(
                Locators.PERSONAL_ACCOUNT_BUTTON
            )
        ).click()

        # Проверка входа
        assert WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(
                Locators.LOGOUT_BUTTON
            )
        ).is_displayed()

    def test_login_from_personal_account(self, driver, register_user):

        driver.get(Urls.STELLAR_URL)

        driver.find_element(
            *Locators.PERSONAL_ACCOUNT_BUTTON
        ).click()

        WebDriverWait(driver,5).until(
            EC.visibility_of_element_located(
                Locators.EMAIL_INPUT
            )
        ).send_keys(register_user["email"])

        driver.find_element(
            *Locators.PASSWORD_INPUT
        ).send_keys(register_user["password"])

        driver.find_element(
            *Locators.LOGIN_BUTTON
        ).click()


        # после входа переходим в личный кабинет
        WebDriverWait(driver,5).until(
            EC.element_to_be_clickable(
                Locators.PERSONAL_ACCOUNT_BUTTON
            )
        ).click()


        # проверяем, что есть кнопка выхода
        assert WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(
                Locators.LOGOUT_BUTTON
            )
        ).is_displayed()

    def test_logout(self, driver):

        # Открываем главную страницу
        driver.get(Urls.STELLAR_URL)

        # Переходим в личный кабинет
        driver.find_element(
            *Locators.PERSONAL_ACCOUNT_BUTTON
        ).click()

        # Заполняем Email
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(
                Locators.EMAIL_INPUT
            )
        ).send_keys(UserData.TEST_EMAIL)

        # Заполняем пароль
        driver.find_element(
            *Locators.PASSWORD_INPUT
        ).send_keys(UserData.TEST_PASSWORD)

        # Нажимаем "Войти"
        driver.find_element(
            *Locators.LOGIN_BUTTON
        ).click()

        # Переходим в личный кабинет
        WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable(
                Locators.PERSONAL_ACCOUNT_BUTTON
            )
        ).click()

        # Ждём кнопку "Выход"
        logout = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(
                Locators.LOGOUT_BUTTON
            )
        )

        # Нажимаем "Выход"
        logout.click()

        # Проверяем, что пользователь вышел
        WebDriverWait(driver, 5).until(
            EC.invisibility_of_element_located(
                Locators.LOGOUT_BUTTON
            )
        )

    def test_login_from_registration_form(self, driver, register_user):

        driver.get(Urls.STELLAR_URL)

        driver.find_element(
            *Locators.PERSONAL_ACCOUNT_BUTTON
        ).click()

        driver.find_element(
            *Locators.REGISTER_LINK
        ).click()

        driver.find_element(
            *Locators.LOGIN_LINK
        ).click()

        WebDriverWait(driver,5).until(
            EC.visibility_of_element_located(
                Locators.EMAIL_INPUT
            )
        ).send_keys(register_user["email"])

        driver.find_element(
            *Locators.PASSWORD_INPUT
        ).send_keys(register_user["password"])

        driver.find_element(
            *Locators.LOGIN_BUTTON
        ).click()


        # Переходим в личный кабинет
        WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable(
                Locators.PERSONAL_ACCOUNT_BUTTON
            )
        ).click()


        # Ждём кнопку выхода
        assert WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(
                Locators.LOGOUT_BUTTON
            )
        ).is_displayed()

    def test_login_from_forgot_password(self, driver, register_user):

        driver.get(Urls.STELLAR_URL)

        driver.find_element(
            *Locators.PERSONAL_ACCOUNT_BUTTON
        ).click()


        driver.find_element(
            *Locators.FORGOT_PASSWORD_BUTTON
        ).click()


        driver.find_element(
            *Locators.LOGIN_LINK
        ).click()


        WebDriverWait(driver,5).until(
            EC.visibility_of_element_located(
                Locators.EMAIL_INPUT
            )
        ).send_keys(register_user["email"])


        driver.find_element(
            *Locators.PASSWORD_INPUT
        ).send_keys(register_user["password"])


        driver.find_element(
            *Locators.LOGIN_BUTTON
        ).click()


        # Переходим в личный кабинет
        WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable(
                Locators.PERSONAL_ACCOUNT_BUTTON
            )
        ).click()


        # Проверяем выход
        assert WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(
                Locators.LOGOUT_BUTTON
            )
        ).is_displayed()