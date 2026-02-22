from selenium import webdriver

# Set up Chrome options for headless mode
chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument("--headless")

driver = webdriver.Chrome(options=chrome_options)
driver.set_page_load_timeout(10)

driver.get("https://google.com")
print(driver.title)
driver.find_element("name", "q").send_keys("Automation step by step")
driver.find_element("name", "btnK").click()
print(driver.title)

driver.close()
driver.quit()
print("Test completed successfully.")
import time