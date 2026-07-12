from data import Urls, UserData
from locators.locators import Locators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestConstructor:
   
    def test_go_to_buns_section(self, driver):

        # Открываем сайт
        driver.get(Urls.STELLAR_URL)

        # Переходим в "Соусы"
        driver.find_element(
            *Locators.SAUCES_TAB
        ).click()

        # Переходим в "Булки"
        driver.find_element(
            *Locators.BUNS_TAB
        ).click()

        # Проверяем, что активны "Булки"
        active_tab = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(
                Locators.ACTIVE_TAB
            )
        )

        assert active_tab.text == "Булки"

    def test_sauces_section(self, driver):

        # Открываем сайт
        driver.get(Urls.STELLAR_URL)

        # Нажимаем "Соусы"
        WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable(
                Locators.SAUCES_TAB
            )
        ).click()

        # Проверяем активный раздел
        active_tab = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(
                Locators.ACTIVE_TAB
            )
        )

        assert active_tab.text == "Соусы"


    def test_fillings_section(self, driver):

        # Открываем сайт
        driver.get(Urls.STELLAR_URL)

        # Нажимаем "Начинки"
        WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable(
                Locators.FILLINGS_TAB
            )
        ).click()

        # Проверяем активный раздел
        active_tab = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(
                Locators.ACTIVE_TAB
            )
        )

        assert active_tab.text == "Начинки"


    def test_go_to_constructor_from_personal_account(self, driver, register_user):

        # Открываем сайт
        driver.get(Urls.STELLAR_URL)

        # Переходим в личный кабинет
        driver.find_element(
            *Locators.PERSONAL_ACCOUNT_BUTTON
        ).click()

        # Вводим данные зарегистрированного пользователя
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(
                Locators.EMAIL_INPUT
            )
        ).send_keys(register_user["email"])

        driver.find_element(
            *Locators.PASSWORD_INPUT
        ).send_keys(register_user["password"])

        # Входим
        driver.find_element(
            *Locators.LOGIN_BUTTON
        ).click()

        # Переходим в личный кабинет
        WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable(
                Locators.PERSONAL_ACCOUNT_BUTTON
            )
        ).click()

        # Нажимаем "Конструктор"
        WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable(
                Locators.CONSTRUCTOR_BUTTON
            )
        ).click()

        # Проверяем переход в конструктор
        assert driver.current_url == Urls.STELLAR_URL

    def test_go_to_constructor_by_logo_from_personal_account(self, driver, register_user):

        # Открываем сайт
        driver.get(Urls.STELLAR_URL)

        # Переходим в личный кабинет
        driver.find_element(
            *Locators.PERSONAL_ACCOUNT_BUTTON
        ).click()

        # Вводим данные пользователя
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(
                Locators.EMAIL_INPUT
            )
        ).send_keys(register_user["email"])

        driver.find_element(
            *Locators.PASSWORD_INPUT
        ).send_keys(register_user["password"])

        # Войти
        driver.find_element(
            *Locators.LOGIN_BUTTON
        ).click()

        # Переходим в личный кабинет
        WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable(
                Locators.PERSONAL_ACCOUNT_BUTTON
            )
        ).click()

        # Нажимаем логотип
        WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable(
                Locators.LOGO
            )
        ).click()

        # Проверяем переход
        assert driver.current_url == Urls.STELLAR_URL