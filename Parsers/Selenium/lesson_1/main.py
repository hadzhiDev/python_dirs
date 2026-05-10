from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager
import time

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get('https://google.com')

input_element = driver.find_element(By.CLASS_NAME, 'gLFyf')
input_element.send_keys("Osh City" + Keys.ENTER)

print("Osh City" + Keys.ENTER)
print(type(Keys.ENTER))

time.sleep(10)


driver.quit()
