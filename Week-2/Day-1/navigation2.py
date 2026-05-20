from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
import time

driver = webdriver.Chrome()
# import time
driver = webdriver.Chrome()
driver.get("https://google.com")
# time.sleep(20)
WebDriverWait(driver, 5)
driver.get("hattps://youtube.com")
# time.sleep(20) #s
WebDriverWait(driver, 5)
driver.back()
#driver.forward
WebDriverWait(driver, 5)
# time.sleep(20)
driver.quit()
