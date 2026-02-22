from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest


@pytest.fixture()
def test_setup():
    global driver
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.maximize_window()
    yield
    driver.quit()
    print("Test Completed")


def test_login(test_setup):
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    driver.find_element(By.NAME, "username").send_keys("Admin")
    driver.find_element(By.NAME, "password").send_keys("admin123")  # fixed password
    driver.find_element(By.TAG_NAME, "button").click()
    x = driver.title
    print(f"Page title is: {x}")
    assert x == "OrangeHRM"  # fixed capitalization