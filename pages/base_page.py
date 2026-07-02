import time

from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import (
    TimeoutException,
    ElementClickInterceptedException,
    StaleElementReferenceException,
)


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def open(self, url):
        try:
            self.driver.get(url)
        except TimeoutException:
            self.driver.execute_script("window.stop();")

    def refresh_page(self):
        try:
            self.driver.refresh()
        except TimeoutException:
            self.driver.execute_script("window.stop();")

    def find_element(self, locator):
        return WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(locator)
        )

    def wait_for_visible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_for_clickable(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    def wait_until_condition(self, condition, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            lambda driver: condition()
        )

    def wait_until_any_text_present_on_page(self, texts, timeout=90, refresh_interval=5):
        end_time = time.time() + timeout

        while time.time() < end_time:
            page_source = self.driver.page_source

            if any(text in page_source for text in texts):
                return True

            time.sleep(refresh_interval)
            self.refresh_page()

        raise TimeoutException(
            f"Texts were not found on page: {texts}"
        )

    def click(self, locator):
        element = self.wait_for_clickable(locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            element
        )

        try:
            element.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", element)

    def get_text(self, locator):
        return self.wait_for_visible(locator).text

    def is_visible(self, locator, timeout=5):
        try:
            self.wait_for_visible(locator, timeout)
            return True
        except TimeoutException:
            return False

    def wait_for_invisibility(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    def wait_for_url_contains(self, text, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.url_contains(text)
        )

    def is_current_url_equal(self, expected_url):
        return self.driver.current_url == expected_url

    def is_current_url_contains(self, expected_text):
        return expected_text in self.driver.current_url

    def scroll_to_element(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            element
        )
        return element

    def drag_and_drop(self, source_locator, target_locator):
        source = self.wait_for_visible(source_locator)
        target = self.wait_for_visible(target_locator)

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            source
        )

        ActionChains(self.driver) \
            .move_to_element(source) \
            .pause(0.5) \
            .click_and_hold(source) \
            .pause(0.5) \
            .move_to_element(target) \
            .pause(0.5) \
            .release() \
            .perform()

    def drag_and_drop_by_js(self, source_locator, target_locator):
        source = self.wait_for_visible(source_locator)
        target = self.wait_for_visible(target_locator)

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            source
        )

        self.driver.execute_script(
            """
            const source = arguments[0];
            const target = arguments[1];

            const sourceRect = source.getBoundingClientRect();
            const targetRect = target.getBoundingClientRect();

            const sourceX = sourceRect.left + sourceRect.width / 2;
            const sourceY = sourceRect.top + sourceRect.height / 2;
            const targetX = targetRect.left + targetRect.width / 2;
            const targetY = targetRect.top + targetRect.height / 2;

            const realTarget = document.elementFromPoint(targetX, targetY) || target;

            const dataTransfer = {
                data: {},
                dropEffect: 'move',
                effectAllowed: 'all',
                files: [],
                items: [],
                types: [],
                setData: function(format, data) {
                    this.data[format] = data;
                    this.types.push(format);
                },
                getData: function(format) {
                    return this.data[format];
                },
                clearData: function(format) {
                    delete this.data[format];
                }
            };

            function createDragEvent(type, element, clientX, clientY) {
                const event = document.createEvent('CustomEvent');
                event.initCustomEvent(type, true, true, null);

                Object.defineProperty(event, 'dataTransfer', {
                    value: dataTransfer
                });

                Object.defineProperty(event, 'clientX', {
                    value: clientX
                });

                Object.defineProperty(event, 'clientY', {
                    value: clientY
                });

                return event;
            }

            source.dispatchEvent(createDragEvent('dragstart', source, sourceX, sourceY));
            realTarget.dispatchEvent(createDragEvent('dragenter', realTarget, targetX, targetY));
            realTarget.dispatchEvent(createDragEvent('dragover', realTarget, targetX, targetY));
            realTarget.dispatchEvent(createDragEvent('drop', realTarget, targetX, targetY));
            source.dispatchEvent(createDragEvent('dragend', source, targetX, targetY));
            """,
            source,
            target
        )

    def wait_until_text_not_empty(self, locator, timeout=60):
        return WebDriverWait(self.driver, timeout).until(
            lambda driver: self._element_with_not_empty_text(locator)
        )

    def _element_with_not_empty_text(self, locator):
        try:
            element = self.find_element(locator)
            return element if element.text.strip() else False
        except StaleElementReferenceException:
            return False