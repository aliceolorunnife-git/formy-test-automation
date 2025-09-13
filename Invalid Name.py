from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time
import os

# Setup Edge driver with your specific path
edge_options = Options()
service = Service(r"C:\Webdrivers\msedgedriver.exe")
driver = webdriver.Edge(service=service, options=edge_options)

try:
    driver.maximize_window()

    # Open Formy form page
    driver.get("https://formy-project.herokuapp.com/form")

 # Generate a long string (1000+ characters)
    long_text = "A" * 1200  # 1200 characters

    # Enter long text into First Name
    driver.find_element(By.ID, "first-name").send_keys(long_text)


    # Fill Last Name
    driver.find_element(By.ID, "last-name").send_keys("Doe")

    # Fill Job Title
    driver.find_element(By.ID, "job-title").send_keys("QA Engineer")

    # Select Education (dropdown)
    driver.find_element(By.CSS_SELECTOR, "input#radio-button-3").click()

    # Select Sex (radio button)
    driver.find_element(By.CSS_SELECTOR, "input#checkbox-1").click()  # Male has id radio-button-1

    # Years of Experience
    years_dropdown = Select(driver.find_element(By.CSS_SELECTOR, "#select-menu"))

    #Select option by its value attribute = "2"
    years_dropdown.select_by_value("2")
    

    #Date picker - open and enter today's date (format MM/DD/YYYY)
    date_field = driver.find_element(By.ID, "datepicker")
    date_field.click()
    
    # Clear existing date and enter new one
    date_field.send_keys(Keys.CONTROL + "a")
    today_date = time.strftime("%m/%d/%Y")
    date_field.send_keys(today_date)
    date_field.send_keys(Keys.RETURN)

    # Submit the form
    driver.find_element(By.CSS_SELECTOR, "a.btn.btn-lg.btn-primary").click()

    # Wait for success message to appear
    wait = WebDriverWait(driver, 10)
    success_alert = wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME, "alert"))
    )

    # Check success message text
    success_text = success_alert.text
    print("Success message:", success_text)

    # Take screenshot
    screenshot_path = "formy_success_screenshot.png"
    driver.save_screenshot(screenshot_path)
    print(f"Screenshot saved to {screenshot_path}")

    # Simple assert for pass/fail
    assert "The form was successfully submitted!" in success_text

    print("Test Passed!")

except Exception as e:
    print("Test Failed:", e)

finally:
    time.sleep(3)  # Let user see result before closing
    driver.quit()
