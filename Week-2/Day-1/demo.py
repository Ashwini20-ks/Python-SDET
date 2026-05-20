from selenium import webdriver
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://google.com") #selenium command
print(driver.title)
driver.quit()

#python command->selenium API->HTTP request->chromedriver->chrome browser(flow of the code)
