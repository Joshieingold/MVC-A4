import requests
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

TIME_OUT_THRESHOLD = 5
BASE_URL = "http://localhost:5276"
TEST_USERS = {
    "ADMIN": {"username": "admin", "password": "123"},
    "VALID_USER": {"username": "valid", "password": "123"},
    "INSTRUCTOR": {"username": "smonk", "password": "smonk123"},
    "INVALID_USER": {"username": "invalid", "password": "6969"},
}


def do_login_form(user_key: str, driver: WebDriver) -> None:
    # Values we will use
    username = TEST_USERS[user_key]["username"]
    password = TEST_USERS[user_key]["password"]

    # Update the username
    user_name_input = driver.find_element(By.ID, "UsernameInput")
    user_name_input.clear()
    user_name_input.send_keys(username)

    # Update the password
    password_input = driver.find_element(By.ID, "PasswordInput")
    password_input.clear()
    password_input.send_keys(password)

    # Click Login
    login_button = driver.find_element(By.ID, "LoginButton")
    login_button.click()


def get_text_by_id(html_id: str, driver: WebDriver) -> str:
    found_element_text = driver.find_element(By.ID, html_id).text.strip()
    return found_element_text


def get_status_code(url: str) -> int:
    response = requests.get(url, allow_redirects=True, timeout=TIME_OUT_THRESHOLD)
    return response.status_code


def url_contains(identifier: str, driver: WebDriver) -> bool:
    return identifier.lower() in driver.current_url.lower()


def click_login_in_nav(driver: WebDriver):
    link = WebDriverWait(driver, TIME_OUT_THRESHOLD).until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "li.nav-item a.nav-link[href*='Login']")
        )
    )
    link.click()


@pytest.mark.test_id("T-09")
def test_user_name_in_header(driver: WebDriver, base_url: str):
    """The user's user name is displayed in the header."""
    logging_in_as = "VALID_USER"
    # Try To get the main page
    driver.get(base_url)
    assert get_status_code(driver.current_url) == 200

    # Try To get the Login Page
    click_login_in_nav(driver)
    assert get_status_code(driver.current_url) == 200

    # Successful Login as non admin
    do_login_form(logging_in_as, driver)

    # Find the username is in the header
    found_name = get_text_by_id("UsernameShowcase", driver)
    assert get_status_code(driver.current_url) == 200
    assert found_name == TEST_USERS[logging_in_as]["username"]


# T10 PLAN
# Successful Login
# Find the logout link
# T11 PLAN
# Successful Login
# Find the logout link
# Click the logout link
# Try and dont Find the username is in the header
# T12 PLAN
# Successful Login
# Find the logout link
# Click the logout link
# Check the url and see we are at Home/Index
# T13 PLAN
# Successful Login
# Go to courses page
# Find the table
# T14 PLAN
# Successful Login Not Admin
# Go to courses page
# Click Create and check redirect to denied
# T15 PLAN
# Successful Login Not Admin
# Go to courses page
# Click Edit and check redirect to denied
# T16 PLAN
# Successful Login Not Admin
# Go to courses page
# Click Delete and check redirect to denied
# T17 PLAN
# Successful Login Admin
# Go to courses page
# Click Create
# Create a course with form
# Check were back to the show page
# see that the new course is there
# T18 PLAN
# Successful Login Admin
# Go to courses page
# Click Edit
# store old instructor value
# update instructor value
# make sure were at the show page
# check if the instructor value updated appropriately
# T19 PLAN
# Successful Login Admin
# Go to courses page
# Click Delete on new value  from t17
# confirm
# check to see its gone.
