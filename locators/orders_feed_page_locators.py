from selenium.webdriver.common.by import By


class OrdersFeedPageLocators:
    ORDERS_IN_PROGRESS = (By.XPATH, "//p[text()='В работе:']/following-sibling::ul[1]/li")
    ORDERS_READY = (By.XPATH, "//p[text()='Готовы:']/following-sibling::ul[1]/li")

    TOTAL_ORDERS_COUNT = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    TODAY_ORDERS_COUNT = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")