import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from helpers import create_user, delete_user
import urls


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    browser = request.param

    if browser == "chrome":
        options = ChromeOptions()
        options.add_argument("--disable-notifications")
        options.add_argument("--start-maximized")
        options.page_load_strategy = "eager"
        driver = webdriver.Chrome(options=options)

    elif browser == "firefox":
        options = FirefoxOptions()
        options.set_preference("dom.webnotifications.enabled", False)
        options.page_load_strategy = "eager"
        driver = webdriver.Firefox(options=options)

    else:
        raise ValueError(f"Unknown browser: {browser}")

    driver.set_window_position(0, 0)
    driver.maximize_window()
    driver.set_page_load_timeout(120)

    yield driver

    driver.quit()


@pytest.fixture
def created_user():
    user, access_token, refresh_token = create_user()

    yield user, access_token, refresh_token

    delete_user(access_token)


@pytest.fixture
def authorized_driver(driver, created_user):
    _, access_token, refresh_token = created_user

    driver.get(urls.BASE_URL)

    driver.execute_script(
        "window.localStorage.setItem('accessToken', arguments[0]);",
        access_token
    )
    driver.execute_script(
        "window.localStorage.setItem('refreshToken', arguments[0]);",
        refresh_token
    )

    driver.refresh()

    return driver