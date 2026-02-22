from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Use Service object to manage the driver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("https://google.com")
time.sleep(5)  # Wait for 5 seconds to see the page
driver.quit()  # You only need quit(), not both close() and quit()


from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.firefox import GeckoDriverManager
import time

# Use Service object to manage the driver
service = Service(GeckoDriverManager().install())
driver = webdriver.Firefox(service=service)
driver.get("https://google.com")
time.sleep(5)  # Wait for 5 seconds to see the page
driver.quit()  # You only need quit(), not both close() and quit()



from selenium import webdriver
from selenium.webdriver.edge.service import Service
from webdriver_manager.microsoft import EdgeChromiumDriverManager
import time
# Use Service object to manage the driver
service = Service(EdgeChromiumDriverManager().install())
driver = webdriver.Edge(service=service)
driver.get("https://google.com")
time.sleep(5)  # Wait for 5 seconds to see the page
driver.quit()  # You only need quit(), not both close() and quit()


