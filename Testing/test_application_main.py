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
    found_name = get_text_by_id(ELEMENT_IDS["USERNAME_LABEL"], driver)
    assert get_status_code(driver.current_url) == 200
    assert found_name == TEST_USERS[logging_in_as]["username"]


@pytest.mark.test_id("T-10")
def test_logout_link_in_header(driver: WebDriver, base_url: str):
    """A Logout link is displayed in the header."""
    logging_in_as = "VALID_USER"
    # Try To get the main page
    driver.get(base_url)
    assert get_status_code(driver.current_url) == 200

    # Try To get the Login Page
    click_login_in_nav(driver)
    assert get_status_code(driver.current_url) == 200

    # Successful Login as non admin
    do_login_form(logging_in_as, driver)
    assert get_status_code(driver.current_url) == 200

    # Find the logout link
    found_link_text = get_text_by_id(ELEMENT_IDS["LOGOUT_NAV_LINK"], driver)
    assert found_link_text == "Logout"


@pytest.mark.test_id("T-11")
def test_on_logout_cookie_deleted(driver: WebDriver, base_url: str):
    """Cookie is deleted."""
    logging_in_as = "VALID_USER"
    # Try To get the main page
    driver.get(base_url)
    assert get_status_code(driver.current_url) == 200

    # Try To get the Login Page
    click_login_in_nav(driver)
    assert get_status_code(driver.current_url) == 200

    # Successful Login as non admin
    do_login_form(logging_in_as, driver)
    assert get_status_code(driver.current_url) == 200

    # Find the logout link and click it
    logout_link = WebDriverWait(driver, TIME_OUT_THRESHOLD).until(
        EC.element_to_be_clickable((By.ID, ELEMENT_IDS["LOGOUT_NAV_LINK"]))
    )
    logout_link.click()

    # Username should be gone now
    assert get_status_code(driver.current_url) == 200
    WebDriverWait(driver, TIME_OUT_THRESHOLD).until(
        EC.visibility_of_element_located((By.ID, ELEMENT_IDS["LOGIN_NAV_LINK"]))
    )
    assert driver.find_elements(By.ID, ELEMENT_IDS["USERNAME_LABEL"]) == []
    # Test the cookie
    assert driver.get_cookie(AUTH_COOKIE) is None


@pytest.mark.test_id("T-12")
def test_on_logout_at_root_again(driver: WebDriver, base_url: str):
    """Redirect to /Home/Index"""
    logging_in_as = "VALID_USER"
    # Try To get the main page
    driver.get(base_url)
    assert get_status_code(driver.current_url) == 200

    # Try To get the Login Page
    click_login_in_nav(driver)
    assert get_status_code(driver.current_url) == 200

    # Successful Login as non admin
    do_login_form(logging_in_as, driver)
    assert get_status_code(driver.current_url) == 200

    # Find the logout link and click it
    logout_link = WebDriverWait(driver, TIME_OUT_THRESHOLD).until(
        EC.element_to_be_clickable((By.ID, ELEMENT_IDS["LOGOUT_NAV_LINK"]))
    )
    logout_link.click()

    # We should be back at the root
    assert driver.current_url.rstrip("/") == base_url.rstrip("/")


@pytest.mark.test_id("T-13")
def test_show_page_table_exists(driver: WebDriver, base_url: str):
    """The table of entities is displayed, as in Assignment 4"""
    logging_in_as = "VALID_USER"
    # Try To get the main page
    driver.get(base_url)
    assert get_status_code(driver.current_url) == 200

    # Try To get the Login Page and then redirect to courses
    click_button_by_id(ELEMENT_IDS["COURSE_LINK"], driver)
    assert get_status_code(driver.current_url) == 200

    # Successful Login as non admin
    do_login_form(logging_in_as, driver)
    assert get_status_code(driver.current_url) == 200

    # A table should exist :^)
    assert driver.find_elements(By.TAG_NAME, "table") != []
    # it should have at least a header
    assert driver.find_elements(By.TAG_NAME, "th") != []


@pytest.mark.test_id("T-14")
def test_try_create_should_be_denied(driver: WebDriver, base_url: str):
    """If the user has "user" access clicking on the Create button redirects to the Denied page (/Auth/Denied)."""
    # Importantly not an admin
    logging_in_as = "VALID_USER"
    # Try To get the main page
    driver.get(base_url)
    assert get_status_code(driver.current_url) == 200

    # Try To get the Login Page and then redirect to courses
    click_button_by_id(ELEMENT_IDS["COURSE_LINK"], driver)
    assert get_status_code(driver.current_url) == 200

    # Successful Login as non admin
    do_login_form(logging_in_as, driver)
    assert get_status_code(driver.current_url) == 200

    # Click the create Button
    click_button_by_id(ELEMENT_IDS["CREATE_BUTTON"], driver)

    # Url should be in the denied
    assert url_contains("denied", driver)
    # Should be a real page
    assert get_status_code(driver.current_url) == 200


@pytest.mark.test_id("T-15")
def test_try_edit_should_be_denied(driver: WebDriver, base_url: str):
    """If the user has "user" access clicking on the Edit button redirects to the Denied page (/Auth/Denied)."""
    # Importantly not an admin
    logging_in_as = "VALID_USER"
    # Try To get the main page
    driver.get(base_url)
    assert get_status_code(driver.current_url) == 200

    # Try To get the Login Page and then redirect to courses
    click_button_by_id(ELEMENT_IDS["COURSE_LINK"], driver)
    assert get_status_code(driver.current_url) == 200

    # Successful Login as non admin
    do_login_form(logging_in_as, driver)
    assert get_status_code(driver.current_url) == 200

    # Click the create Button
    click_button_by_id(ELEMENT_IDS["EDIT_BUTTON"], driver)

    # Url should be in the denied
    assert url_contains("denied", driver)
    # Should be a real page
    assert get_status_code(driver.current_url) == 200


@pytest.mark.test_id("T-16")
def test_try_delete_should_be_denied(driver: WebDriver, base_url: str):
    """If the user has "user" access clicking on the Delete button redirects to the Denied page (/Auth/Denied)."""
    # Importantly not an admin
    logging_in_as = "VALID_USER"
    # Try To get the main page
    driver.get(base_url)
    assert get_status_code(driver.current_url) == 200

    # Try To get the Login Page and then redirect to courses
    click_button_by_id(ELEMENT_IDS["COURSE_LINK"], driver)
    assert get_status_code(driver.current_url) == 200

    # Successful Login as non admin
    do_login_form(logging_in_as, driver)
    assert get_status_code(driver.current_url) == 200

    # Click the create Button
    click_button_by_id(ELEMENT_IDS["DELETE_BUTTON"], driver)

    # Url should be in the denied
    assert url_contains("denied", driver)
    # Should be a real page
    assert get_status_code(driver.current_url) == 200


@pytest.mark.test_id("T-17")
def test_try_create_should_create(driver: WebDriver, base_url: str):
    """If the user has "Admin" access clicking on the Create button Performs Create."""
    # Importantly an admin
    logging_in_as = "ADMIN"
    created_title = "Intro to Emacs"
    # Try To get the main page
    driver.get(base_url)
    assert get_status_code(driver.current_url) == 200

    # Try To get the Login Page and then redirect to courses
    click_button_by_id(ELEMENT_IDS["COURSE_LINK"], driver)
    assert get_status_code(driver.current_url) == 200

    # Successful Login as non admin
    do_login_form(logging_in_as, driver)
    assert get_status_code(driver.current_url) == 200

    # Click the create Button
    click_button_by_id(ELEMENT_IDS["CREATE_BUTTON"], driver)

    # Url should be in the create page
    assert url_contains("create", driver)
    # Should be a real page
    assert get_status_code(driver.current_url) == 200

    # Fill out the form and confirm were back to the list
    do_course_form(title=created_title, driver=driver)
    assert get_status_code(driver.current_url) == 200
    assert url_contains("show", driver)
    # Make sure it is in the list now
    all_text = driver.find_element(By.TAG_NAME, "body").text
    assert created_title in all_text


@pytest.mark.test_id("T-18")
def test_try_edit_should_edit(driver: WebDriver, base_url: str):
    """If the user has "Admin" access clicking on the Edit button Performs Edit."""
    # Importantly an admin
    logging_in_as = "ADMIN"
    old_title = "Intro to Emacs"
    new_title = "Intro to for loops"
    # Try To get the main page
    driver.get(base_url)
    assert get_status_code(driver.current_url) == 200

    # Try To get the Login Page and then redirect to courses
    click_button_by_id(ELEMENT_IDS["COURSE_LINK"], driver)
    assert get_status_code(driver.current_url) == 200

    # Successful Login as non admin
    do_login_form(logging_in_as, driver)
    assert get_status_code(driver.current_url) == 200

    # Click the last edit Button as to touch our newly created one
    all_buttons = driver.find_elements(By.ID, ELEMENT_IDS["EDIT_BUTTON"])
    target_button = all_buttons[len(all_buttons) - 1]  # Gets the last button
    target_button.click()

    # Url should be on the edit page
    assert url_contains("edit", driver)
    # Should be a real page
    assert get_status_code(driver.current_url) == 200

    # Fill out the form and confirm were back to the list
    do_course_form(title=new_title, driver=driver)
    assert get_status_code(driver.current_url) == 200
    # We should be back on the show page
    assert url_contains("show", driver)
    # Make sure the old one is not in the list
    all_text = driver.find_element(By.TAG_NAME, "body").text
    assert old_title not in all_text
    # Make sure the new one is there
    assert new_title in all_text


# T19 PLAN
# Successful Login Admin
# Go to courses page
# Click Delete on new value  from t17
# confirm
# check to see its gone.
@pytest.mark.test_id("T-19")
def test_try_delete_should_delete(driver: WebDriver, base_url: str):
    """If the user has "Admin" access clicking on the delete button Performs delete."""
    # Importantly an admin
    logging_in_as = "ADMIN"
    title = "Intro to for loops"

    # Try To get the main page
    driver.get(base_url)
    assert get_status_code(driver.current_url) == 200

    # Try To get the Login Page and then redirect to courses
    click_button_by_id(ELEMENT_IDS["COURSE_LINK"], driver)
    assert get_status_code(driver.current_url) == 200

    do_login_form(logging_in_as, driver)

    # make sure the search one is ther
    all_text = (
        WebDriverWait(driver, TIME_OUT_THRESHOLD)
        .until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        .text
    )
    assert title in all_text
    # Click the last edit Button as to touch our newly created one
    all_buttons = driver.find_elements(By.ID, ELEMENT_IDS["DELETE_BUTTON"])
    target_button = all_buttons[len(all_buttons) - 1]  # Gets the last button
    target_button.click()

    # Url should be on the delete page
    assert url_contains("delete", driver)
    # Should be a real page
    assert get_status_code(driver.current_url) == 200
    # click delete
    click_button_by_id(ELEMENT_IDS["COURSE_CONFIRM"], driver)

    # Fill out the form and confirm were back to the list
    assert get_status_code(driver.current_url) == 200
    # We should be back on the show page
    assert url_contains("show", driver)
    # Make sure its gone
    all_text = driver.find_element(By.TAG_NAME, "body").text
    assert title not in all_text
