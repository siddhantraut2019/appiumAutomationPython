from appium import webdriver
from appium.options.android import UiAutomator2Options
import time

options = UiAutomator2Options()
options.platform_name = "Android"
options.automation_name = "UiAutomator2"
options.udid = "emulator-5554"
options.app_package = "com.android.settings"
options.app_activity = ".Settings"

try:
    driver = webdriver.Remote(options=options)
    print("App launched successfully")
    time.sleep(35)  # Wait for 5 seconds
    driver.quit()
except Exception as e:
    print(f"Error: {e}")
