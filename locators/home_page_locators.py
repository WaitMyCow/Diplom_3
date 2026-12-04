from selenium.webdriver.common.by import By


class HomePageLocators:
    CONSTRUCTOR_BUTTON = (By.XPATH, "//a[@href='/']")
    ORDERS_FEED_BUTTON = (By.XPATH, "//a[@href='/feed']")

    CONSTRUCTOR = (By.XPATH, "//ul[contains(@class, 'BurgerConstructor_basket__list')]")

    INGREDIENT = (By.XPATH, "//a[@href='/ingredient/{}']")
    INGREDIENT_COUNTER = (By.XPATH, "//a[@href='/ingredient/{}']//p[contains(@class, 'counter_counter__num')]")

    INGREDIENT_DETAILS = (By.XPATH, "//h2[text()='Детали ингредиента']")
    CLOSE_INGREDIENT_DETAILS = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")

    CONSTRUCTOR_INGREDIENTS = (By.XPATH, "//ul[contains(@class, 'BurgerConstructor_basket__list')]")
    CONSTRUCTOR_BUN_TOP_NAME = (By.XPATH, "//div[contains(@class, 'constructor-element_pos_top')]//span[contains(@class, 'constructor-element__text')]")
    CONSTRUCTOR_BUN_BOTTOM_NAME = (By.XPATH, "//div[contains(@class, 'constructor-element_pos_bottom')]//span[contains(@class, 'constructor-element__text')]")

    ORDER_TOTAL_PRICE = (By.XPATH, "//div[contains(@class, 'BurgerConstructor_basket__totalContainer')]//p")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']")