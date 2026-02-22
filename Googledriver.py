import time
from selenium import webdriver

driver = webdriver.Chrome()

driver.set_page_load_timeout(10)

driver.get("https://google.com")

driver.find_element("name", "q").send_keys("Automation step by step")
driver.find_element("name", "btnK").click()
time.sleep(5)
driver.quit()
