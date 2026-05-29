from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


VALID_USERNAME = "standard_user"
VALID_PASSWORD = "secret_sauce"

USERNAME_FIELD = (By.ID, "user-name")
PASSWORD_FIELD = (By.ID, "password")
LOGIN_BUTTON = (By.ID, "login-button")
ERROR_MESSAGE = (By.CSS_SELECTOR, '[data-test="error"]')
INVENTORY_TITLE = (By.CSS_SELECTOR, ".title")


def _fill_login(driver, username, password):
    driver.find_element(*USERNAME_FIELD).clear()
    driver.find_element(*USERNAME_FIELD).send_keys(username)
    driver.find_element(*PASSWORD_FIELD).clear()
    driver.find_element(*PASSWORD_FIELD).send_keys(password)
    driver.find_element(*LOGIN_BUTTON).click()


def test_successful_login_redirects_to_inventory(driver, base_url):
    driver.get(base_url)
    _fill_login(driver, VALID_USERNAME, VALID_PASSWORD)

    WebDriverWait(driver, 10).until(EC.url_contains("/inventory.html"))

    assert "/inventory.html" in driver.current_url
    title = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(INVENTORY_TITLE)
    )
    assert title.text == "Products"


def test_login_with_invalid_username_shows_error(driver, base_url):
    driver.get(base_url)
    _fill_login(driver, "wrong_user", VALID_PASSWORD)

    error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(ERROR_MESSAGE)
    )
    assert "Username and password do not match" in error.text
    assert "/inventory.html" not in driver.current_url


def test_login_with_invalid_password_shows_error(driver, base_url):
    driver.get(base_url)
    _fill_login(driver, VALID_USERNAME, "wrong_password")

    error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(ERROR_MESSAGE)
    )
    assert "Username and password do not match" in error.text
    assert "/inventory.html" not in driver.current_url
