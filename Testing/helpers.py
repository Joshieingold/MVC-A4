import requests
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

AUTH_COOKIE = ".AspNetCore.app-cookie"
TIME_OUT_THRESHOLD = 5
BASE_URL = "http://localhost:5276"
TEST_USERS = {
    "ADMIN": {"username": "admin", "password": "123"},
    "VALID_USER": {"username": "valid", "password": "123"},
    "INSTRUCTOR": {"username": "smonk", "password": "smonk123"},
    "INVALID_USER": {"username": "invalid", "password": "6969"},
}
ELEMENT_IDS = {
    # Nav
    "LOGOUT_NAV_LINK": "LogoutLink",
    "LOGIN_NAV_LINK": "LoginLink",
    "USERNAME_LABEL": "UsernameShowcase",
    # Login Form
    "LOGIN_USERNAME_INPUT": "UsernameInput",
    "LOGIN_PASSWORD_INPUT": "PasswordInput",
    "LOGIN_SUBMIT_BUTTON": "LoginButton",
    "LOGIN_USERNAME_VALIDATION": "UsernameValidation",
    "LOGIN_PASSWORD_VALIDATION": "PasswordValidation",
    "LOGIN_SUMMARY_VALIDATION": "SummaryValidation",
    # Home Page
    "COURSE_LINK": "CoursePage",
    # Show Page
    "CREATE_BUTTON": "CreateButton",
    "EDIT_BUTTON": "EditButton",
    "DELETE_BUTTON": "DeleteButton",
    # Course Forms
    "COURSE_TITLE": "course-title",
    "COURSE_INSTRUCTOR": "instructor-input",
    "COURSE_CREDITS": "credit-input",
    "COURSE_INSTRUCTOR": "instructor-input",
    "COURSE_ONLINE_YES": "online-yes",
    "COURSE_ONLINE_NO": "online-no",
    "COURSE_CONFIRM": "SaveButton",
}


def do_course_form(
    driver: WebDriver,
    title: str = "Intro To Vim",
    instructor: str = "Joshua Lynch",
    credits: str = "3",
    online: bool = False,
) -> None:
    # Values that will be used

    # Update the title
    title_input = driver.find_element(By.ID, ELEMENT_IDS["COURSE_TITLE"])
    title_input.clear()
    title_input.send_keys(title)
    # Update the instructor
    instructor_input = driver.find_element(By.ID, ELEMENT_IDS["COURSE_INSTRUCTOR"])
    instructor_input.clear()
    instructor_input.send_keys(instructor)
    # Update the credits
    credit_input = driver.find_element(By.ID, ELEMENT_IDS["COURSE_CREDITS"])
    credit_input.clear()
    credit_input.send_keys(credits)
    # Update the Online Radio
    online_input = driver.find_element(
        By.ID, ELEMENT_IDS["COURSE_ONLINE_YES" if online else "COURSE_ONLINE_NO"]
    )
    online_input.click()
    click_button_by_id(ELEMENT_IDS["COURSE_CONFIRM"], driver)


def do_login_form(user_key: str, driver: WebDriver) -> None:
    # Values we will use
    username = TEST_USERS[user_key]["username"]
    password = TEST_USERS[user_key]["password"]

    # Update the username
    user_name_input = driver.find_element(By.ID, ELEMENT_IDS["LOGIN_USERNAME_INPUT"])
    user_name_input.clear()
    user_name_input.send_keys(username)

    # Update the password
    password_input = driver.find_element(By.ID, ELEMENT_IDS["LOGIN_PASSWORD_INPUT"])
    password_input.clear()
    password_input.send_keys(password)

    # Click Login
    login_button = driver.find_element(By.ID, ELEMENT_IDS["LOGIN_SUBMIT_BUTTON"])
    login_button.click()


def get_text_by_id_any(html_id: str, driver: WebDriver) -> str:
    return (
        WebDriverWait(driver, TIME_OUT_THRESHOLD)
        .until(EC.presence_of_element_located((By.ID, html_id)))
        .text.strip()
    )


def get_text_by_id(html_id: str, driver: WebDriver) -> str:
    return (
        WebDriverWait(driver, TIME_OUT_THRESHOLD)
        .until(EC.visibility_of_element_located((By.ID, html_id)))
        .text.strip()
    )


def get_status_code(url: str) -> int:
    response = requests.get(url, allow_redirects=True, timeout=TIME_OUT_THRESHOLD)
    return response.status_code


def url_contains(identifier: str, driver: WebDriver) -> bool:
    return identifier.lower() in driver.current_url.lower()


def click_login_in_nav(driver: WebDriver):
    link = WebDriverWait(driver, TIME_OUT_THRESHOLD).until(
        EC.element_to_be_clickable((By.ID, ELEMENT_IDS["LOGIN_NAV_LINK"]))
    )
    link.click()


def click_button_by_id(button_id, driver: WebDriver) -> None:
    link = WebDriverWait(driver, TIME_OUT_THRESHOLD).until(
        EC.element_to_be_clickable((By.ID, button_id))
    )
    link.click()
