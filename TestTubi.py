from appium import webdriver
from appium.options.android import UiAutomator2Options
import time

options = UiAutomator2Options()
options.platform_name = "Android"
options.automation_name = "UiAutomator2"
options.udid = "R3CN90HP0MP"
options.app_package = "com.tubitv"
options.app_activity = "com.tubitv.activities.MainActivity"

try:
    driver = webdriver.Remote(options=options)
    print("App launched successfully")
    time.sleep(35)  # Wait for 5 seconds
    driver.quit()
except Exception as e:
    print(f"Error: {e}")
