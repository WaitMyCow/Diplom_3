import pytest
from pages.home_page import HomePage
from data import IngredientsID
import allure
from urls import Urls

class TestHomePage:
    @allure.title('Переход в конструктор')
    def test_click_constructor_button(self, driver):
        home_page = HomePage(driver)
        home_page.open_url(Urls.FEED_URL)
        home_page.click_constructor_button()

        assert home_page.get_current_url() == Urls.BASE_URL

    @allure.title('Переход в ленту заказов')
    def test_click_orders_feed_button(self, driver):
        home_page = HomePage(driver)
        home_page.open_url(Urls.BASE_URL)
        home_page.click_orders_feed_button()

        assert home_page.get_current_url() == Urls.FEED_URL

    @allure.title('Открытие окна деталей ингредиента')
    def test_open_ingredient_details(self, driver):
        home_page = HomePage(driver)
        home_page.open_url(Urls.BASE_URL)
        home_page.click_ingredient(IngredientsID.KRATOR_BUN)

        assert home_page.is_ingredient_details_visible()

    @allure.title('Закрытие окна деталей ингредиента')
    def test_close_ingredient_details(self, driver):
        home_page = HomePage(driver)
        home_page.open_url(Urls.BASE_URL)
        home_page.click_ingredient(IngredientsID.KRATOR_BUN)
        home_page.close_ingredient_details()

        assert home_page.is_ingredient_details_invisible()

    @pytest.mark.parametrize('ingredient_id, expected_increase', [(IngredientsID.KRATOR_BUN, 2),(IngredientsID.SPACE_SAUCE, 1),(IngredientsID.MINERAL_RINGS, 1)])
    @allure.title('Увеличение счётчика ингредиента после добавления в заказ')
    def test_ingredient_counter_increases_after_adding(self, driver, ingredient_id, expected_increase):
        home_page = HomePage(driver)
        home_page.open_url(Urls.BASE_URL)
        initial_counter = home_page.get_ingredient_counter(ingredient_id)
        home_page.add_ingredient_to_constructor(ingredient_id)

        assert home_page.get_ingredient_counter(ingredient_id) == initial_counter + expected_increase