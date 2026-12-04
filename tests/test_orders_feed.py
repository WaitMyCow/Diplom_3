from pages.orders_feed_page import OrdersFeedPage
import allure

class TestOrdersFeed:
    @allure.title('Отображение заказов в работе')
    def test_orders_in_progress_are_displayed(self, driver):
        orders_feed_page = OrdersFeedPage(driver)
        driver.get('https://stellarburgers.education-services.ru/feed')
        orders = orders_feed_page.get_orders_in_progress()

        assert len(orders) > 0


    @allure.title('Отображение готовых заказов')
    def test_orders_ready_are_displayed(self, driver):
        orders_feed_page = OrdersFeedPage(driver)
        driver.get('https://stellarburgers.education-services.ru/feed')
        orders = orders_feed_page.get_orders_ready()

        assert len(orders) > 0


    @allure.title('Отображение счётчика выполненных заказов за всё время')
    def test_total_orders_count_is_displayed(self, driver):
        orders_feed_page = OrdersFeedPage(driver)
        driver.get('https://stellarburgers.education-services.ru/feed')

        assert orders_feed_page.get_total_orders_count() > 0


    @allure.title('Отображение счётчика выполненных заказов за сегодня')
    def test_today_orders_count_is_displayed(self, driver):
        orders_feed_page = OrdersFeedPage(driver)
        driver.get('https://stellarburgers.education-services.ru/feed')

        assert orders_feed_page.get_today_orders_count() > 0