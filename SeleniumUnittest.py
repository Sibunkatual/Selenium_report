import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
import HtmlTestRunner
import time  # Import time module


class MytestCase(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.driver = webdriver.Chrome()
        cls.driver.implicitly_wait(10)
        cls.driver.maximize_window()

    def test_search_1(self):
        self.driver.get("http://google.com")
        self.driver.find_element(By.NAME, "q").send_keys("Automation documents")
        self.driver.find_element(By.NAME, "btnK").click()
        
        # Wait for the results page to load
        time.sleep(3)  # Wait 3 seconds
        
        # Now get the title (after results have loaded)
        x = self.driver.title
        print(x)  # Better formatting
        # self.assertEqual(x, "")

    def test_search_2(self):
        self.driver.get("http://google.com")
        self.driver.find_element(By.NAME, "q").send_keys("Sibun")
        self.driver.find_element(By.NAME, "btnK").click()
        
        # Wait for the results page to load
        time.sleep(3)  # Wait 3 seconds
        
        # Now get the title (after results have loaded)
        x = self.driver.title
        print(x)  # Better formatting 
        # self.assertEqual(x, "")
        
    @unittest.skip("This is a skipped test.")
    def test_skip(self):
        """ This test should be skipped. """    
           
           

    @classmethod
    def tearDownClass(cls):
        cls.driver.close()
        cls.driver.quit()
        


if __name__ == '__main__':
    unittest.main(testRunner=HtmlTestRunner.HTMLTestRunner(output='C:/Users/sibun/Desktop/Selenium/reports'))