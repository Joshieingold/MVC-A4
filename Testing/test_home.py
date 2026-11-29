import pytest
import requests
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.mark.test_id("T-01")
def test_main_page_displayed_without_login(driver, base_url):
    """The main project page (/Home/Index) is displayed (no login required)."""
    # Make sure we get a status of 200
    response = requests.get(base_url, allow_redirects=True, timeout=10)
    assert response.status_code == 200

    # Load the page in the browser and confirm it rendered
    driver.get(base_url)
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )

    # Make sure that we are not on the login page
    assert "login" not in driver.current_url.lower()


@pytest.mark.test_id("T-02")
def test_link_brings_user_to_login(driver, base_url):
    """Clicking the application main page link (/YourController/Index) results in a redirect to the Login page (/Auth/Login)."""

    # Bring sel to the main page
    driver.get(base_url)

    # Wait for the link to be clickable, then click it
    link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "CoursePage"))
    )
    link.click()

    # Make sure we get a status of 200
    response = requests.get(driver.current_url, allow_redirects=True, timeout=10)
    assert response.status_code == 200

    # Make sure that we are on the login page
    assert "login" in driver.current_url.lower()


@pytest.mark.test_id("T-03")
def test_login_link_in_header(driver, base_url):
    """There is a Login link displayed in the header."""

    # Make sure we get a status of 200
    response = requests.get(base_url, allow_redirects=True, timeout=10)
    assert response.status_code == 200

    # Bring sel to the main page
    driver.get(base_url)

    # Find the link
    link = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "li.nav-item a.nav-link[href*='Login']")
        )
    )
    # It should be found and say login
    assert link.text == "Login"


@pytest.mark.test_id("T-04")
def test_login_link_goes_to_login_page(driver, base_url):
    """There is a Login link displayed in the header."""

    # Bring sel to the main page
    driver.get(base_url)

    # Find the link and click it
    link = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "li.nav-item a.nav-link[href*='Login']")
        )
    )
    link.click()

    # Make sure we get a status of 200
    response = requests.get(driver.current_url, allow_redirects=True, timeout=10)
    assert response.status_code == 200

    # Make sure that we are on the login page
    assert "login" in driver.current_url.lower()
