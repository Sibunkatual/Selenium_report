from selenium import webdriver
from selenium.webdriver.common.by import By


driver = webdriver.Chrome()

driver.get("https://google.com")

searchbox = driver.find_element(By.NAME, "q")
searchbox.send_keys("Selenium WebDriver")

