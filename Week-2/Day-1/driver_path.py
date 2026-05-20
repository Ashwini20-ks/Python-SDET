from selenium import webdriver
from selenium.webdriver.chrome.service import service

service = service(executable_path=r"c:\Drivers\chromedriver-win64\chromedriver.exe")

driver = webdriver.chrome(service=service)

driver.get("https://google.com")
