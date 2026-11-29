import pytest
import requests
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from helpers import (
    get_status_code,
    url_contains,
    click_button_by_id,
    ELEMENT_IDS,
    click_login_in_nav,
    get_text_by_id,
)


@pytest.mark.test_id("T-01")
def test_main_page_displayed_without_login(driver, base_url):
    """The main project page (/Home/Index) is displayed (no login required)."""
    driver.get(base_url)
    # Make sure we get a status of 200
    assert get_status_code(driver.current_url) == 200

    # Load the page in the browser and confirm it rendered
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )

    # Make sure that we are not on the login page
    assert url_contains("login", driver) == False


@pytest.mark.test_id("T-02")
def test_link_brings_user_to_login(driver, base_url):
    """Clicking the application main page link (/YourController/Index) results in a redirect to the Login page (/Auth/Login)."""

    # Bring sel to the main page
    driver.get(base_url)

    # Wait for the link to be clickable, then click it
    click_button_by_id(ELEMENT_IDS["COURSE_LINK"], driver)

    # Make sure we get a status of 200
    assert get_status_code(driver.current_url) == 200

    # Make sure that we are on the login page
    assert url_contains("login", driver)


@pytest.mark.test_id("T-03")
def test_login_link_in_header(driver, base_url):
    """There is a Login link displayed in the header."""

    driver.get(base_url)
    # Make sure we get a status of 200
    assert get_status_code(driver.current_url) == 200

    # Find the link
    click_login_in_nav(driver)
    link_text = get_text_by_id(ELEMENT_IDS["LOGIN_NAV_LINK"], driver)
    # It should be found and say login
    assert link_text == "Login"


@pytest.mark.test_id("T-04")
def test_login_link_goes_to_login_page(driver, base_url):
    """Login link brings you to login."""

    # Bring sel to the main page
    driver.get(base_url)

    # Find the link and click it
    click_login_in_nav(driver)

    # Make sure we get a status of 200
    assert get_status_code(driver.current_url) == 200

    # Make sure that we are on the login page
    assert url_contains("login", driver)
