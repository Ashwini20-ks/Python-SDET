from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys 

driver = webdriver.Chrome()
driver.get("hattps://example.com")

driver.maximize_windows()

username_field = driver.find_element(By.ID ,"user-name")
username_field.send_key("secret_name")

password_field = driver.find_element(By.NAME , "password")
password_field.send_keys("secret_pass")

login_button = driver.find_element(By.CLASS_NAME , "btn-sumit")

login_button.click()

driver.quit()

