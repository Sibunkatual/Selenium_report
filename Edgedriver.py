import time

from selenium import webdriver

driver = webdriver.Edge()

driver.set_page_load_timeout(10)

driver.get("https://www.microsoft.com/edge")

driver.find_element("name", "q").send_keys("Automation step by step")

driver.find_element("name", "btnK").click()

time.sleep(5)
driver.quit()

