import time
from selenium import webdriver

driver = webdriver.Firefox()

firefox_options = webdriver.FirefoxOptions()
firefox_options.add_argument("--headless")

driver = webdriver.Firefox(options=firefox_options)
#driver.set_page_load_timeout(10)
driver.get("https://google.com")
driver.find_element("name", "q").send_keys("Automation step by step")
time.sleep(2)
driver.find_element("name", "btnK").click()
time.sleep(2)


print(driver.title)



driver.close()
driver.quit()
print("Test completed successfully.")
