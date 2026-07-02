import re

from selenium.common.exceptions import TimeoutException

from pages.base_page import BasePage
from locators import HeaderLocators, MainPageLocators
from data import TestData
import urls


class MainPage(BasePage):

    def open_main_page(self):
        self.open(urls.BASE_URL)

    def click_constructor_button(self):
        self.click(HeaderLocators.CONSTRUCTOR_BUTTON)

    def click_order_feed_button(self):
        self.click(HeaderLocators.ORDER_FEED_BUTTON)

    def is_main_page_opened(self):
        return self.is_visible(MainPageLocators.MAIN_HEADER)

    def is_main_page_url_opened(self):
        return self.is_current_url_equal(urls.BASE_URL + "/")

    def click_ingredient(self, ingredient_name):
        self.click(MainPageLocators.ingredient_card(ingredient_name))

    def is_ingredient_details_modal_opened(self):
        return self.is_visible(MainPageLocators.INGREDIENT_DETAILS_TITLE)

    def close_modal(self):
        self.click(MainPageLocators.MODAL_CLOSE_BUTTON)
        self.wait_for_invisibility(MainPageLocators.MODAL_CLOSE_BUTTON)

    def get_ingredient_counter(self, ingredient_name):
        counter_text = self.get_text(
            MainPageLocators.ingredient_counter(ingredient_name)
        )
        return int(counter_text)

    def wait_counter_greater_than(self, ingredient_name, old_value, timeout=15):
        self.wait_until_condition(
            lambda: self.get_ingredient_counter(ingredient_name) > old_value,
            timeout
        )

    def add_ingredient_to_order(self, ingredient_name):
        old_counter = self.get_ingredient_counter(ingredient_name)

        try:
            self.drag_and_drop(
                MainPageLocators.ingredient_card(ingredient_name),
                MainPageLocators.CONSTRUCTOR_AREA
            )
            self.wait_counter_greater_than(ingredient_name, old_counter, timeout=7)

        except TimeoutException:
            self.drag_and_drop_by_js(
                MainPageLocators.ingredient_card(ingredient_name),
                MainPageLocators.CONSTRUCTOR_AREA
            )
            self.wait_counter_greater_than(ingredient_name, old_counter, timeout=15)

    def click_order_button(self):
        self.click(MainPageLocators.ORDER_BUTTON)

    def get_order_number_from_modal(self):
        order_number_element = self.wait_until_text_not_empty(
            MainPageLocators.ORDER_NUMBER,
            timeout=60
        )

        raw_text = order_number_element.text
        digits = re.sub(r"\D", "", raw_text)

        return digits

    def create_order_and_get_number(self):
        self.open_main_page()

        self.add_ingredient_to_order(TestData.BUN_NAME)
        self.add_ingredient_to_order(TestData.SAUCE_NAME)

        self.click_order_button()

        return self.get_order_number_from_modal()