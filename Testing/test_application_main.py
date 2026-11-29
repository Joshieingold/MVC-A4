from selenium.webdriver.common.by import By
from selenium.webdriver.ie.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

test_users = {
    "ADMIN": {"username": "admin", "password": "123"},
    "VALID_USER": {"username": "valid", "password": "123"},
    "INSTRUCTOR": {"username": "smonk", "password": "smonk123"},
    "INVALID_USER": {"username": "invalid", "password": "6969"},
}


def Login(user_key: str, driver: WebDriver) -> None:
    # Values we will use
    username = test_users[user_key]["username"]
    password = test_users[user_key]["password"]

    ##################
    # Input the data #
    ##################

    # Update the username
    user_name_input = driver.find_element(By.ID, "UsernameInput")
    user_name_input.clear()
    user_name_input.send_keys(username)

    # Update the password
    password_input = driver.find_element(By.ID, "PasswordInput")
    password_input.clear()
    password_input.send_keys(username)

    # Click Login
    login_button = driver.find_element(By.ID, "LoginButton")
    login_button.click()


def GetTextById():
    return


# T9 PLAN
# Successful Login
# Find the username is in the header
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
