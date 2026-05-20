from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# 1. Browser initialisation
driver = webdriver.Chrome()
driver.maximize_window()

# 2. Local HTML file load karna
driver.get("file:///C:/Users/admin/Desktop/software%20testing/index.html")
time.sleep(2)

# 3. Form fields mein input daalna
driver.find_element(By.ID, "username").send_keys("admin")
driver.find_element(By.ID, "password").send_keys("nicsi123")

# 4. Login click karna
driver.find_element(By.ID, "loginBtn").click()
time.sleep(2)

# 5. Output verify karna
result_text = driver.find_element(By.ID, "msg").text

if result_text == "Login Successful!":
    print("STATUS: Test Case Passed Successfully!")
else:
    print("STATUS: Test Case Failed!")

# 6. Close browser
driver.quit()