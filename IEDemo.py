from selenium import webdriver

driver = webdriver.Ie()

ie_options = webdriver.IeOptions()
ie_options.add_argument("--headless")

driver = webdriver.Ie(options=ie_options)
driver.set_page_load_timeout(10)
driver.get("https://google.com")
print(driver.title)
driver.find_element("name", "q").send_keys("Automation step by step")
driver.find_element("name", "btnK").click()

print(driver.title)
time.sleep(2)
driver.close()
driver.quit()
print("Test completed successfully.")
import time
