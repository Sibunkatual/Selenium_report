from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import unittest

class LohingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.driver = webdriver.Chrome()

        cls.driver.maximize_window()

        cls.driver.implicitly_wait(10)
    
    def Test_login_valid(self):
        self.driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
        self.driver.find_element(By.NAME, "username").send_keys("Admin")  # Changed to lowercase
        self.driver.find_element(By.NAME, "password").send_keys("admin123")
        self.driver.find_element(By.XPATH, "//button[normalize-space()='Login']").click()
        self.driver.find_element(By.CLASS_NAME, "oxd-userdropdown-name").click()
        self.driver.find_element(By.CLASS_NAME, "oxd-userdropdown-link").click()
        time.sleep(5)
    
    @classmethod
    def tearDownClass(cls):
        cls.driver.close()

        cls.driver.quit()

        print("Test is completed")







