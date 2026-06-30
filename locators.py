from selenium.webdriver.common.by import By


class HeaderLocators:
    CONSTRUCTOR_BUTTON = (By.XPATH, ".//p[text()='Конструктор']")
    ORDER_FEED_BUTTON = (By.XPATH, ".//p[contains(text(), 'Лента')]")


class MainPageLocators:
    MAIN_HEADER = (By.XPATH, ".//h1[text()='Соберите бургер']")

    CONSTRUCTOR_AREA = (
        By.XPATH,
        ".//section[contains(@class, 'BurgerConstructor')]"
    )

    ORDER_BUTTON = (By.XPATH, ".//button[text()='Оформить заказ']")

    INGREDIENT_DETAILS_TITLE = (
        By.XPATH,
        ".//h2[text()='Детали ингредиента']"
    )

    MODAL_CLOSE_BUTTON = (
        By.XPATH,
        ".//button[contains(@class, 'Modal_modal__close')]"
    )

    ORDER_NUMBER = (
        By.XPATH,
        ".//p[text()='идентификатор заказа']/preceding-sibling::h2"
    )

    @staticmethod
    def ingredient_card(name):
        return (
            By.XPATH,
            f".//p[text()='{name}']/ancestor::*[contains(@class, 'BurgerIngredient_ingredient')][1]"
        )

    @staticmethod
    def ingredient_counter(name):
        return (
            By.XPATH,
            f".//p[text()='{name}']/ancestor::*[contains(@class, 'BurgerIngredient_ingredient')][1]"
            f"//*[contains(@class, 'counter_counter__num')]"
        )


class FeedPageLocators:
    FEED_HEADER = (By.XPATH, ".//h1[text()='Лента заказов']")

    TOTAL_COUNTER = (
        By.XPATH,
        ".//*[contains(text(), 'Выполнено за все время') or contains(text(), 'Выполнено за всё время')]"
        "/following-sibling::*[1]"
    )

    TODAY_COUNTER = (
        By.XPATH,
        ".//*[contains(text(), 'Выполнено за сегодня')]"
        "/following-sibling::*[1]"
    )

    @staticmethod
    def order_number_in_feed(number):
        return (
            By.XPATH,
            f".//*[contains(normalize-space(), '{number}')]"
        )

    @staticmethod
    def order_number_in_progress(number):
        return (
            By.XPATH,
            f".//*[contains(text(), 'В работе')]/following::*[contains(normalize-space(), '{number}')][1]"
        )