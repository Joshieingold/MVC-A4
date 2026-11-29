import requests
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from helpers import (
    ELEMENT_IDS,
    AUTH_COOKIE,
    TEST_USERS,
    TIME_OUT_THRESHOLD,
    do_login_form,
    get_text_by_id,
    get_status_code,
    click_login_in_nav,
    click_button_by_id,
    url_contains,
    do_course_form,
)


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
def test_on_logout_redirect_to_root(driver: WebDriver, base_url: str):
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
