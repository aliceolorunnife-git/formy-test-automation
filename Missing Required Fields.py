from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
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

    # Leave First Name and Last Name EMPTY for negative test

    # Fill Job Title
    driver.find_element(By.ID, "job-title").send_keys("QA Engineer")

    # Select Education (dropdown)
    driver.find_element(By.CSS_SELECTOR, "input#radio-button-3").click()

 # Select Sex (radio button)
    driver.find_element(By.CSS_SELECTOR, "input#checkbox-1").click()  # Male has id radio-button-1

    # Select Years of Experience (dropdown)
    years_dropdown = Select(driver.find_element(By.ID, "select-menu"))
    years_dropdown.select_by_value("2")
    
    # Fill Date Picker
    date_field = driver.find_element(By.ID, "datepicker")
    date_field.click()
    date_field.send_keys(Keys.CONTROL + "a")
    today_date = time.strftime("%m/%d/%Y")
    date_field.send_keys(today_date)
    date_field.send_keys(Keys.RETURN)

    # Submit the form
    driver.find_element(By.CSS_SELECTOR, "a.btn.btn-lg.btn-primary").click()

    # Wait briefly to allow any browser validation to trigger
    time.sleep(2)

    # Take screenshot for reporting
    screenshot_path = "formy_missing_fields_screenshot.png"
    driver.save_screenshot(screenshot_path)
    print(f"Screenshot saved to {screenshot_path}")

    # Check if form was submitted by checking for success message
    # We use try-except to see if it appeared — if it did, the test failed
    success = False
    try:
        success_alert = driver.find_element(By.CLASS_NAME, "alert")
        success_text = success_alert.text
        if "successfully submitted" in success_text.lower():
            success = True
    except:
        success = False

    # Assert the form was NOT submitted
    assert not success, "Form should not be submitted when required fields are missing."

    print("Test Passed: Required field validation blocked submission.")

except Exception as e:
    print("Test Failed:", e)

finally:
    time.sleep(3)
    driver.quit()
