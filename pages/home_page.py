from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from locators.home_page_locators import HomePageLocators

class HomePage(BasePage):
    def click_constructor_button(self):
        self.click_element(HomePageLocators.CONSTRUCTOR_BUTTON)

    def click_orders_feed_button(self):
        self.click_element(HomePageLocators.ORDERS_FEED_BUTTON)

    def click_ingredient(self, ingredient_id):
        locator = (By.XPATH, HomePageLocators.INGREDIENT[1].format(ingredient_id))
        self.click_element(locator)

    def get_ingredient_counter(self, ingredient_id):
        locator = (By.XPATH, HomePageLocators.INGREDIENT_COUNTER[1].format(ingredient_id))
        return int(self.find_element(locator).text)

    def is_ingredient_details_visible(self):
        return self.is_element_visible(HomePageLocators.INGREDIENT_DETAILS)

    def is_ingredient_details_invisible(self):
        return self.is_element_invisible(HomePageLocators.INGREDIENT_DETAILS)

    def close_ingredient_details(self):
        self.click_element(HomePageLocators.CLOSE_INGREDIENT_DETAILS)

    def add_ingredient_to_constructor(self, ingredient_id):
        ingredient_locator = (By.XPATH, HomePageLocators.INGREDIENT[1].format(ingredient_id))
        self.drag_and_drop(ingredient_locator, HomePageLocators.CONSTRUCTOR)
