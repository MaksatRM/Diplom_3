import allure

from pages.main_page import MainPage
from pages.feed_page import FeedPage
from data import TestData
import urls


@allure.feature("Основная функциональность")
class TestMainFunctionality:

    @allure.title("Переход по клику на Конструктор")
    def test_click_constructor_opens_constructor_page(self, driver):
        feed_page = FeedPage(driver)
        feed_page.open_feed_page()

        feed_page.click_constructor_button()

        main_page = MainPage(driver)

        assert main_page.is_main_page_opened()
        assert driver.current_url == urls.BASE_URL + "/"

    @allure.title("Переход по клику на Лента заказов")
    def test_click_order_feed_opens_feed_page(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()

        main_page.click_order_feed_button()

        feed_page = FeedPage(driver)

        assert feed_page.is_feed_page_opened()
        assert "/feed" in driver.current_url

    @allure.title("Открытие всплывающего окна с деталями ингредиента")
    def test_click_ingredient_opens_details_modal(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()

        main_page.click_ingredient(TestData.BUN_NAME)

        assert main_page.is_ingredient_details_modal_opened()

    @allure.title("Закрытие всплывающего окна кликом по крестику")
    def test_close_ingredient_modal_by_cross(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()

        main_page.click_ingredient(TestData.BUN_NAME)
        main_page.close_modal()

        assert not main_page.is_ingredient_details_modal_opened()

    @allure.title("Счётчик ингредиента увеличивается после добавления в заказ")
    def test_ingredient_counter_increases_after_adding_to_order(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()

        counter_before = main_page.get_ingredient_counter(TestData.BUN_NAME)

        main_page.add_ingredient_to_order(TestData.BUN_NAME)

        counter_after = main_page.get_ingredient_counter(TestData.BUN_NAME)

        assert counter_after > counter_before