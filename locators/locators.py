from selenium.webdriver.common.by import By


class Locators:

    # Кнопка "Войти в аккаунт" на главной странице
    LOGIN_BUTTON_MAIN = (
        By.XPATH,
        "//button[contains(.,'Войти в аккаунт')]"
    )

    # Кнопка "Личный кабинет"
    PERSONAL_ACCOUNT_BUTTON = (
        By.XPATH,
        "//a[contains(@href, '/account')]"
    )

    # Кнопка "Восстановить пароль"
    FORGOT_PASSWORD_BUTTON = (
        By.XPATH,
        "//a[contains(@href, '/forgot-password') and text()='Восстановить пароль']"
    )

    # Кнопка "Конструктор"
    CONSTRUCTOR_BUTTON = (
        By.XPATH,
        "//a[.//p[text()='Конструктор']]"
    )

    # Логотип Stellar Burgers
    LOGO = (
        By.XPATH,
        "//div[contains(@class,'AppHeader_header__logo')]"
    )
    # Поле Имя
    NAME_INPUT = (
        By.XPATH,
        "//label[contains(text(),'Имя')]/parent::div//input"
    )

    # Поле email
    EMAIL_INPUT = (
        By.XPATH,
        "//label[contains(text(),'Email')]/parent::div//input"
    )

    # Поле пароля
    PASSWORD_INPUT = (
        By.XPATH,
        "//label[contains(text(),'Пароль')]/parent::div//input"
    )

    # Кнопка регистрации
    REGISTER_BUTTON = (
        By.XPATH,
        "//button[contains(text(),'Зарегистрироваться')]"
    )

    REGISTER_LINK = (
        By.XPATH,
        "//a[contains(text(),'Зарегистрироваться')]"
    )
 
    # Кнопка выхода
    LOGOUT_BUTTON = (
        By.XPATH,
        "//button[contains(text(),'Выход')]"
    )

    # Раздел "Булки"
    BUNS_TAB = (
        By.XPATH,
        "//span[text()='Булки']/parent::div"
    )

    # Раздел "Соусы"
    SAUCES_TAB = (
        By.XPATH,
        "//span[text()='Соусы']/parent::div"
    )

    # Раздел "Начинки"
    FILLINGS_TAB = (
        By.XPATH,
        "//span[text()='Начинки']/parent::div"
    )

    # Кнопка "Оформить заказ"
    CHECKOUT_BUTTON = (
        By.XPATH,
        "//button[contains(text(),'Оформить заказ')]"
    )

    # Кнопка "Войти"
    LOGIN_BUTTON = (
        By.XPATH,
        "//button[contains(.,'Войти')]"
    )

    # Ссылка "Войти" в форме регистрации
    LOGIN_LINK = (
        By.XPATH,
        "//a[contains(text(),'Войти')]"
    )

    # Сообщение "Некорректный пароль"
    PASSWORD_ERROR = (
        By.XPATH,
        "//p[contains(text(),'Некорректный пароль')]"
    )
    
    #Строка ввода почты в форме Входа
    LOGIN_EMAIL_INPUT = (
        By.XPATH,
        "//label[contains(text(),'Email')]/parent::div//input"
    )
    
    #Строка ввода пароля в форме Входа
    LOGIN_PASSWORD_INPUT = (
        By.XPATH,
        "//label[contains(text(),'Пароль')]/parent::div//input"
    )    

    # Активный раздел конструктора
    ACTIVE_TAB = (
        By.XPATH,
        "//div[contains(@class,'tab_tab_type_current')]"
    )