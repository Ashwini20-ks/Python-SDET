from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
import time

driver = webdriver.Chrome()

try:

    driver.get("https://www.saucedemo.com")
    driver.maximize_window()
    time.sleep(5)
    user_field = driver.find_element(By.XPATH ,"//input[@id='user-name]")
    user_field.send_keys("student")
    password = driver.find_element(By.XPATH , "//input[@id='password']")
    password.send_keys("Password123")

    field_check=driver.find_element(By.CLASS ,"input-field")
    print("class validation successful Base detected:", field_check.tag_name)

    link = driver.find_element(By.LINK_TEXT ,"Privacy Policy")
    print("Link test discovered", link.get_attribute("href"))

    button =driver.find_element(By.TAG_NAME , "button")
    button.click()
    time.sleep(10)

finally:
  driver.quit()

