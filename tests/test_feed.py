import allure

from pages.main_page import MainPage
from pages.feed_page import FeedPage


@allure.feature("Лента заказов")
class TestFeed:

    @allure.title("Счётчик Выполнено за всё время увеличивается после создания заказа")
    def test_total_counter_increases_after_order_creation(self, authorized_driver):
        feed_page = FeedPage(authorized_driver)
        feed_page.open_feed_page()

        total_before = feed_page.get_total_counter()

        main_page = MainPage(authorized_driver)
        main_page.create_order_and_get_number()

        feed_page.open_feed_page()
        feed_page.wait_total_counter_greater_than(total_before)

        total_after = feed_page.get_total_counter()

        assert total_after > total_before

    @allure.title("Счётчик Выполнено за сегодня увеличивается после создания заказа")
    def test_today_counter_increases_after_order_creation(self, authorized_driver):
        feed_page = FeedPage(authorized_driver)
        feed_page.open_feed_page()

        today_before = feed_page.get_today_counter()

        main_page = MainPage(authorized_driver)
        main_page.create_order_and_get_number()

        feed_page.open_feed_page()
        feed_page.wait_today_counter_greater_than(today_before)

        today_after = feed_page.get_today_counter()

        assert today_after > today_before

    @allure.title("Номер нового заказа появляется в ленте заказов")
    def test_order_number_appears_in_order_feed(self, authorized_driver):
        main_page = MainPage(authorized_driver)

        order_number = main_page.create_order_and_get_number()

        feed_page = FeedPage(authorized_driver)
        feed_page.open_feed_page()

        assert feed_page.wait_order_number_in_feed(order_number)