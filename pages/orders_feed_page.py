from pages.base_page import BasePage
from locators.orders_feed_page_locators import OrdersFeedPageLocators
import allure


class OrdersFeedPage(BasePage):
    @allure.step('Получаем заказы со статусом "В работе"')
    def get_orders_in_progress(self):
        self.find_element(OrdersFeedPageLocators.ORDERS_IN_PROGRESS)
        return [order.text for order in self.driver.find_elements(*OrdersFeedPageLocators.ORDERS_IN_PROGRESS)]

    @allure.step('Получаем заказы со статусом "Готовы"')
    def get_orders_ready(self):
        self.find_element(OrdersFeedPageLocators.ORDERS_IN_PROGRESS)
        return [order.text for order in self.driver.find_elements(*OrdersFeedPageLocators.ORDERS_READY)]

    @allure.step('Получаем количество заказов за всё время')
    def get_total_orders_count(self):
        self.find_element(OrdersFeedPageLocators.TODAY_ORDERS_COUNT)
        return int(self.find_element(OrdersFeedPageLocators.TOTAL_ORDERS_COUNT).text)

    @allure.step('Получаем количество заказов за сегодня')
    def get_today_orders_count(self):
        self.find_element(OrdersFeedPageLocators.TODAY_ORDERS_COUNT)
        return int(self.find_element(OrdersFeedPageLocators.TODAY_ORDERS_COUNT).text)