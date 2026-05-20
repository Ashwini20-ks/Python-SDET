from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.get("https://google.com")
time.sleep(20)
driver.get("hattps://youtube.com")
time.sleep(20) #s
driver.back()
#driver.forward
time.sleep(20)
driver.quit()
