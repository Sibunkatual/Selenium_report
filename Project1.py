from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import unittest
import HtmlTestRunner

class GoogleSearch(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.driver = webdriver.Chrome()
        cls.driver.implicitly_wait(10)
        cls.driver.maximize_window()

    def test_search_automation(self):
        self.driver.get("https://google.com")
        self.driver.find_element(By.NAME, "q").send_keys("Automation")
        self.driver.find_element(By.NAME, "btnK").click()
        print(self.driver.title)

    def test_search_Sibun(self):
        self.driver.get("https://google.com")
        self.driver.find_element(By.NAME, "q").send_keys("Sibun")
        self.driver.find_element(By.NAME, "btnK").click()
        print(self.driver.title)
        
    @classmethod
    def tearDownClass(cls):
        cls.driver.close()
        cls.driver.quit()
        print("Test is completed")

if __name__ == '__main__':
    unittest.main(testRunner=HtmlTestRunner.HTMLTestRunner(output='C:/Users/sibun/Desktop/Selenium/reports'))