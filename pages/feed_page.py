import re

from selenium.webdriver.support.wait import WebDriverWait

from pages.base_page import BasePage
from locators import HeaderLocators, FeedPageLocators
import urls


class FeedPage(BasePage):

    def open_feed_page(self):
        self.open(urls.FEED_URL)

    def click_constructor_button(self):
        self.click(HeaderLocators.CONSTRUCTOR_BUTTON)

    def is_feed_page_opened(self):
        return self.is_visible(FeedPageLocators.FEED_HEADER)

    def get_total_counter(self):
        text = self.get_text(FeedPageLocators.TOTAL_COUNTER)
        return int(re.sub(r"\D", "", text))

    def get_today_counter(self):
        text = self.get_text(FeedPageLocators.TODAY_COUNTER)
        return int(re.sub(r"\D", "", text))

    def wait_total_counter_greater_than(self, old_value):
        WebDriverWait(self.driver, 60).until(
            lambda driver: self.get_total_counter() > old_value
        )

    def wait_today_counter_greater_than(self, old_value):
        WebDriverWait(self.driver, 60).until(
            lambda driver: self.get_today_counter() > old_value
        )

    def wait_order_number_in_feed(self, order_number):
        order_number_without_leading_zeroes = str(int(order_number))

        try:
            return self.wait_for_visible(
                FeedPageLocators.order_number_in_feed(order_number),
                timeout=60
            )
        except Exception:
            return self.wait_for_visible(
                FeedPageLocators.order_number_in_feed(order_number_without_leading_zeroes),
                timeout=60
            )

    def wait_order_number_in_progress(self, order_number):
        order_number_without_leading_zeroes = str(int(order_number))

        try:
            return self.wait_for_visible(
                FeedPageLocators.order_number_in_progress(order_number),
                timeout=60
            )
        except Exception:
            return self.wait_for_visible(
                FeedPageLocators.order_number_in_progress(order_number_without_leading_zeroes),
                timeout=60
            )