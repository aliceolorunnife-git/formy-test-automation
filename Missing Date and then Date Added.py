from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.keys import Keys
import time
import os

# Setup WebDriver
edge_options = Options()
service = Service(r"C:\Webdrivers\msedgedriver.exe")
driver = webdriver.Edge(service=service, options=edge_options)

try:
    # ========== TEST 1: Missing Date ==========

    driver.get("https://formy-project.herokuapp.com/form")
    driver.maximize_window()

    driver.find_element(By.ID, "first-name").send_keys("Jane")
    driver.find_element(By.ID, "last-name").send_keys("Doe")
    driver.find_element(By.ID, "job-title").send_keys("QA Engineer")
    driver.find_element(By.CSS_SELECTOR, "input#radio-button-3").click # Select Sex (radio button)
    driver.find_element(By.CSS_SELECTOR, "input#checkbox-1").click()  # Male has id radio-button-1

    # Select Years of Experience (dropdown)
    years_dropdown = Select(driver.find_element(By.ID, "select-menu"))
    years_dropdown.select_by_value("2")

    # NOTE: Do NOT enter date here (testing missing date)

    driver.find_element(By.CSS_SELECTOR, "a.btn.btn-lg.btn-primary").click()
    time.sleep(2)

    screenshot1 = "missing_date_error.png"
    driver.save_screenshot(screenshot1)
    print(f"Screenshot saved: {screenshot1}")

    try:
        success_msg = driver.find_element(By.CLASS_NAME, "alert").text
        if "successfully submitted" in success_msg.lower():
            print("❌ TEST 1 FAILED: Form was submitted without a date.")
        else:
            print("✅ TEST 1 PASSED: Submission was blocked.")
    except:
        print("✅ TEST 1 PASSED: Submission was blocked (no success message).")

    # ========== TEST 2: Invalid Date ==========

    driver.get("https://formy-project.herokuapp.com/form")

    driver.find_element(By.ID, "first-name").send_keys("Jane")
    driver.find_element(By.ID, "last-name").send_keys("Doe")
    driver.find_element(By.ID, "job-title").send_keys("QA Engineer")
    driver.find_element(By.CSS_SELECTOR, "input#radio-button-3").click()

    # Select Sex (radio button)
    driver.find_element(By.CSS_SELECTOR, "input#checkbox-1").click()  # Male has id radio-button-1

    years_dropdown = Select(driver.find_element(By.ID, "select-menu"))
    years_dropdown.select_by_value("2")

    # Enter invalid date
    date_field = driver.find_element(By.ID, "datepicker")
    date_field.send_keys("13/32/2025")

    driver.find_element(By.CSS_SELECTOR, "a.btn.btn-lg.btn-primary").click()
    time.sleep(2)

    screenshot2 = "invalid_date_error.png"
    driver.save_screenshot(screenshot2)
    print(f"Screenshot saved: {screenshot2}")

    try:
        success_msg = driver.find_element(By.CLASS_NAME, "alert").text
        if "successfully submitted" in success_msg.lower():
            print("❌ TEST 2 FAILED: Form was submitted with invalid date.")
        else:
            print("✅ TEST 2 PASSED: Submission was blocked.")
    except:
        print("✅ TEST 2 PASSED: Submission was blocked (no success message).")

except Exception as e:
    print("❌ Unexpected error:", e)

finally:
    time.sleep(2)
    driver.quit()
