from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys 
import time

driver = webdriver.Chrome()

try:

    driver.get("https://practicetestautomation.com/practice-test-login/")
    driver.maximize_window()
    time.sleep(10)
    user = driver.find_element(By.ID ,"username")
    user.send_keys("student")
    password = driver.find_element(By.NAME , "password")
    password.send_keys("Password")

    field_check=driver.find_element(By.CLASS ,"input-field")
    print("class validation successful Base detected:", field_check.tag_name)

    link = driver.find_element(By.LINK_TEXT ,"Privacy Policy")
    print("Link test discovered", link.get_attribute("href"))

    button =driver.find_element(By.TAG_NAME , "button")
    button.click()
    time.sleep(10)

finally:
  driver.quit()

