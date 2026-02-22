from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium .webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
# implicit waits

driver.implicitly_wait(10)

driver.get("https://google.com")

driver.find_element(By.NAME, "q").send_keys("Automation")
# driver.find_element(By.NAME, "btnK").click()

wait = WebDriverWait(driver, 10)
try:

    element = wait.until(EC.element_to_be_clickable((By.NAME, "btnK")))

    print("Element is clickable")
except:    
    element.click()
    exit(1)

print("Test is completed")
driver.close()
driver.quit()