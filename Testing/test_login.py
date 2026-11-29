import pytest
import requests
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.mark.test_id("T-05")
def test_empty_fields_show_validation(driver, base_url):
    """Leaving either input field empty displays a validation error; remain on the same page."""
    #############################
    # GETTING TO THE LOGIN PAGE #
    #############################

    # Make sure we get a status of 200
    response = requests.get(base_url, allow_redirects=True, timeout=10)
    assert response.status_code == 200

    # Load the page in the browser and confirm it rendered
    driver.get(base_url)
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )

    # Find the login link and click it
    link = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "li.nav-item a.nav-link[href*='Login']")
        )
    )
    link.click()

    # Make sure we get a status of 200
    response = requests.get(driver.current_url, allow_redirects=True, timeout=10)
    assert response.status_code == 200

    # Make sure we didnt leave the login page
    assert "login" in driver.current_url.lower()

    ##########################################
    # Try logging in with no fields adjusted #
    ##########################################

    login_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.ID, "LoginButton"))
    )
    login_button.click()

    # Check to see the validation for username popped up
    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element(
            (By.ID, "UsernameValidation"), "Please enter your username"
        )
    )

    # Check to see the validation for username popped up
    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element(
            (By.ID, "UsernameValidation"), "Please enter your username"
        )
    )

    # Check to see the validation for password popped up
    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element(
            (By.ID, "PasswordValidation"), "Please enter your password"
        )
    )

    # Make sure we didnt leave the login page
    assert "login" in driver.current_url.lower()

    ##############################################
    # Try logging in with username only adjusted #
    ##############################################

    # Type into the input
    user_name_input = driver.find_element(By.ID, "UsernameInput")
    user_name_input.clear()
    user_name_input.send_keys("smonk")

    # Click the login button
    login_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.ID, "LoginButton"))
    )
    login_button.click()

    # Check to see the validation for username didnt pop up
    WebDriverWait(driver, 10).until(
        lambda d: d.find_element(By.ID, "UsernameValidation").text.strip() == ""
    )

    # Check to see the validation for password popped up
    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element(
            (By.ID, "PasswordValidation"), "Please enter your password"
        )
    )

    ##############################################
    # Try logging in with password only adjusted #
    ##############################################

    # Type into the input
    user_name_input = driver.find_element(By.ID, "UsernameInput")
    user_name_input.clear()

    password_input = driver.find_element(By.ID, "PasswordInput")
    password_input.send_keys("smonk123")

    # Click the login button
    login_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.ID, "LoginButton"))
    )
    login_button.click()

    # Check to see the validation for username popped up
    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element(
            (By.ID, "UsernameValidation"), "Please enter your username"
        )
    )

    # Check to see the validation for password didnt pop up
    WebDriverWait(driver, 10).until(
        lambda d: d.find_element(By.ID, "PasswordValidation").text.strip() == ""
    )


@pytest.mark.test_id("T-06")
def test_invalid_user_name_makes_error(driver, base_url):
    """An invalid username displays an appropriate error message; remain on the same page."""
    #############################
    # GETTING TO THE LOGIN PAGE #
    #############################

    # Make sure we get a status of 200
    response = requests.get(base_url, allow_redirects=True, timeout=10)
    assert response.status_code == 200

    # Load the page in the browser and confirm it rendered
    driver.get(base_url)
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )

    # Find the login link and click it
    link = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "li.nav-item a.nav-link[href*='Login']")
        )
    )
    link.click()

    # Make sure we get a status of 200
    response = requests.get(driver.current_url, allow_redirects=True, timeout=10)
    assert response.status_code == 200

    # Make sure we didnt leave the login page
    assert "login" in driver.current_url.lower()

    ########################################
    # Try logging in with invalid username #
    ########################################

    # Type into the input
    user_name_input = driver.find_element(By.ID, "UsernameInput")
    user_name_input.clear()
    user_name_input.send_keys("josh")

    password_input = driver.find_element(By.ID, "PasswordInput")
    password_input.clear()
    password_input.send_keys("smonk123")

    # Click the login button
    login_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.ID, "LoginButton"))
    )
    login_button.click()

    # Check to see the validation for username or pass showed up
    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element(
            (By.ID, "SummaryValidation"), "Incorrect Username or Password"
        )
    )
    # Make sure we didnt leave the login page
    assert "login" in driver.current_url.lower()


@pytest.mark.test_id("T-07")
def test_invalid_password_makes_error(driver, base_url):
    """A valid username with the wrong password displays an appropriate error message; remain on the same page."""
    #############################
    # GETTING TO THE LOGIN PAGE #
    #############################

    # Make sure we get a status of 200
    response = requests.get(base_url, allow_redirects=True, timeout=10)
    assert response.status_code == 200

    # Load the page in the browser and confirm it rendered
    driver.get(base_url)
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )

    # Find the login link and click it
    link = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "li.nav-item a.nav-link[href*='Login']")
        )
    )
    link.click()

    # Make sure we get a status of 200
    response = requests.get(driver.current_url, allow_redirects=True, timeout=10)
    assert response.status_code == 200

    # Make sure we didnt leave the login page
    assert "login" in driver.current_url.lower()

    ########################################
    # Try logging in with invalid password #
    ########################################

    # Type into the input
    user_name_input = driver.find_element(By.ID, "UsernameInput")
    user_name_input.clear()
    user_name_input.send_keys("smonk")

    password_input = driver.find_element(By.ID, "PasswordInput")
    password_input.clear()
    password_input.send_keys("invalidPass")

    # Click the login button
    login_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.ID, "LoginButton"))
    )
    login_button.click()

    # Check to see the validation for username or pass showed up
    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element(
            (By.ID, "SummaryValidation"), "Incorrect Username or Password"
        )
    )
    # Make sure we didnt leave the login page
    assert "login" in driver.current_url.lower()


@pytest.mark.test_id("T-08")
def test_successful_login_brings_user_to_controller_index(driver, base_url):
    """A successful login redirects to the application home page (/YourController/Index)."""
    #############################
    # GETTING TO THE LOGIN PAGE #
    #############################

    # Make sure we get a status of 200
    response = requests.get(base_url, allow_redirects=True, timeout=10)
    assert response.status_code == 200

    # Load the page in the browser and confirm it rendered
    driver.get(base_url)
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )

    ## IMPORTANT BECAUSE THIS TIME IT NEEDS TO REDIRECT TO THE COURSE PAGE
    link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "CoursePage"))
    )
    link.click()

    # Make sure we get a status of 200
    response = requests.get(driver.current_url, allow_redirects=True, timeout=10)
    assert response.status_code == 200

    # Make sure we didnt leave the login page
    assert "login" in driver.current_url.lower()

    #########################################
    # Try logging in with valid credentials #
    #########################################

    # Type into the input
    user_name_input = driver.find_element(By.ID, "UsernameInput")
    user_name_input.clear()
    user_name_input.send_keys("smonk")

    password_input = driver.find_element(By.ID, "PasswordInput")
    password_input.clear()
    password_input.send_keys("smonk123")

    # Click the login button
    login_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.ID, "LoginButton"))
    )
    login_button.click()
    assert "show" in driver.current_url.lower()
