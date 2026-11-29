import pytest
import requests
import time
from selenium.webdriver.common.by import By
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
    get_text_by_id_any,
)


@pytest.mark.test_id("T-05")
def test_empty_fields_show_validation(driver, base_url):
    """Leaving either input field empty displays a validation error; remain on the same page."""

    logging_in_as = "INSTRUCTOR"
    # Getting to the login page
    driver.get(base_url)
    assert get_status_code(driver.current_url) == 200
    click_login_in_nav(driver)
    assert get_status_code(driver.current_url) == 200
    assert url_contains("login", driver)

    ##########################################
    # Try logging in with no fields adjusted #
    ##########################################

    # Check to see the validation for the username appeared
    click_button_by_id(ELEMENT_IDS["LOGIN_SUBMIT_BUTTON"], driver)
    username_validation_text = get_text_by_id(
        ELEMENT_IDS["LOGIN_USERNAME_VALIDATION"], driver
    )
    assert username_validation_text == "Please enter your username"

    # Check to see the validation for password appeared
    password_validation_text = get_text_by_id(
        ELEMENT_IDS["LOGIN_PASSWORD_VALIDATION"], driver
    )
    assert password_validation_text == "Please enter your password"
    # Make sure we didnt leave the login page
    assert url_contains("login", driver)
    time.sleep(2)

    ##############################################
    # Try logging in with username only adjusted #
    ##############################################

    # Type into the input
    user_name_input = driver.find_element(By.ID, ELEMENT_IDS["LOGIN_USERNAME_INPUT"])
    user_name_input.clear()
    user_name_input.send_keys(TEST_USERS[logging_in_as]["username"])

    # Click the login button
    click_button_by_id(ELEMENT_IDS["LOGIN_SUBMIT_BUTTON"], driver)

    username_validation_text = get_text_by_id_any(
        ELEMENT_IDS["LOGIN_USERNAME_VALIDATION"], driver
    )
    assert username_validation_text == ""
    # Check to see the validation for password appeared
    password_validation_text = get_text_by_id_any(
        ELEMENT_IDS["LOGIN_PASSWORD_VALIDATION"], driver
    )
    assert password_validation_text == "Please enter your password"

    ##############################################
    # Try logging in with password only adjusted #
    ##############################################

    # Clear the username input
    user_name_input = driver.find_element(By.ID, ELEMENT_IDS["LOGIN_USERNAME_INPUT"])
    user_name_input.clear()

    password_input = driver.find_element(By.ID, ELEMENT_IDS["LOGIN_PASSWORD_INPUT"])
    password_input.clear()
    password_input.send_keys(TEST_USERS[logging_in_as]["password"])

    # Click the login button
    click_button_by_id(ELEMENT_IDS["LOGIN_SUBMIT_BUTTON"], driver)

    # Check to see the validation for username appeared (checked FIRST)
    username_validation_text = get_text_by_id_any(
        ELEMENT_IDS["LOGIN_USERNAME_VALIDATION"], driver
    )
    assert username_validation_text == "Please enter your username"

    # Check to see the validation for password didnt appear (checked SECOND)
    username_validation_text = get_text_by_id_any(
        ELEMENT_IDS["LOGIN_PASSWORD_VALIDATION"], driver
    )
    assert username_validation_text == ""


@pytest.mark.test_id("T-06")
def test_invalid_user_name_makes_error(driver, base_url):
    """An invalid username displays an appropriate error message; remain on the same page."""
    logging_in_as = "INSTRUCTOR"
    # Getting to the login page
    driver.get(base_url)
    assert get_status_code(driver.current_url) == 200
    click_login_in_nav(driver)
    assert get_status_code(driver.current_url) == 200
    assert url_contains("login", driver)

    ########################################
    # Try logging in with invalid username #
    ########################################

    # Type into the input
    user_name_input = driver.find_element(By.ID, ELEMENT_IDS["LOGIN_USERNAME_INPUT"])
    user_name_input.clear()
    user_name_input.send_keys(TEST_USERS["INVALID_USER"]["username"])

    password_input = driver.find_element(By.ID, ELEMENT_IDS["LOGIN_PASSWORD_INPUT"])
    password_input.clear()
    password_input.send_keys(TEST_USERS[logging_in_as]["password"])

    click_button_by_id(ELEMENT_IDS["LOGIN_SUBMIT_BUTTON"], driver)

    # Check to see the validation for username or pass showed up
    valid_str = get_text_by_id(ELEMENT_IDS["LOGIN_SUMMARY_VALIDATION"], driver)
    assert valid_str == "Incorrect Username or Password"
    # Make sure we didnt leave the login page
    assert url_contains("login", driver)


@pytest.mark.test_id("T-07")
def test_invalid_password_makes_error(driver, base_url):
    """A valid username with the wrong password displays an appropriate error message; remain on the same page."""
    logging_in_as = "INSTRUCTOR"
    # Getting to the login page
    driver.get(base_url)
    assert get_status_code(driver.current_url) == 200
    click_login_in_nav(driver)
    assert get_status_code(driver.current_url) == 200
    assert url_contains("login", driver)

    ########################################
    # Try logging in with password username #
    ########################################

    # Type into the input
    user_name_input = driver.find_element(By.ID, "UsernameInput")
    user_name_input.clear()
    user_name_input.send_keys(TEST_USERS[logging_in_as]["username"])

    password_input = driver.find_element(By.ID, "PasswordInput")
    password_input.clear()
    password_input.send_keys(TEST_USERS["INVALID_USER"]["password"])

    click_button_by_id(ELEMENT_IDS["LOGIN_SUBMIT_BUTTON"], driver)

    # Check to see the validation for username or pass showed up
    valid_str = get_text_by_id(ELEMENT_IDS["LOGIN_SUMMARY_VALIDATION"], driver)
    assert valid_str == "Incorrect Username or Password"
    # Make sure we didnt leave the login page
    assert url_contains("login", driver)


@pytest.mark.test_id("T-08")
def test_successful_login_brings_user_to_controller_index(driver, base_url):
    """A successful login redirects to the application home page (/YourController/Index)."""
    logging_in_as = "INSTRUCTOR"
    # Getting to the login page
    driver.get(base_url)
    assert get_status_code(driver.current_url) == 200
    click_button_by_id(ELEMENT_IDS["COURSE_LINK"], driver)
    assert get_status_code(driver.current_url) == 200
    assert url_contains("login", driver)

    #########################################
    # Try logging in with valid credentials #
    #########################################

    # Type into the input
    user_name_input = driver.find_element(By.ID, "UsernameInput")
    user_name_input.clear()
    user_name_input.send_keys(TEST_USERS[logging_in_as]["username"])

    password_input = driver.find_element(By.ID, "PasswordInput")
    password_input.clear()
    password_input.send_keys(TEST_USERS[logging_in_as]["password"])

    # Click the login button
    click_button_by_id(ELEMENT_IDS["LOGIN_SUBMIT_BUTTON"], driver)
    # Should be on the show page
    assert url_contains("show", driver)
