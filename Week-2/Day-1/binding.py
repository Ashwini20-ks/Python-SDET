from selenium import webdriver #provide all implementation importing the webdriver to get bridge between python
from selenium.webdriver.common.keys import Keys #provide keys in keyboard
from selenium.webdriver.common.by import By
#by class using to locate element within the document
driver = webdriver.Chrome() 
#instance of the chrome driver is created
driver.get("http://www.python.org") 
#it will navigate to the particular link
assert "Python" in driver.title #assertion using python is there or not using validation
elem =driver.find_element(By.NAME, "q") #byname locator webdriver find the element
elem.clear() #similer to enter keys
elem.send_keys("pycon")#enterning the text with pycon
elem.send_keys(Keys.RETURN)#keeping in position back
assert "NO results found" not in driver.page_source #after submitting we should get result if there is any if not then return
driver.close() #close the session