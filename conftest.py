"""
Pytest configuration and fixtures for Tubi automation tests
"""

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from pages.OnboardingPage import OnboardingPage
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)


@pytest.fixture(scope="function")
def driver():
    """
    Fixture to provide Appium WebDriver for tests
    Creates driver before test, quits after test
    """
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.udid = "R3CN90HP0MP"
    options.app_package = "com.tubitv"
    options.app_activity = "com.tubitv.activities.MainActivity"

    driver = webdriver.Remote(options=options)
    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def onboarding_page(driver):
    """
    Fixture to provide OnboardingPage object
    Automatically initialized with driver
    """
    import time
    time.sleep(5)  # Wait for app to load
    return OnboardingPage(driver)


# Pytest configuration
def pytest_configure(config):
    """
    Configure pytest with custom markers
    """
    config.addinivalue_line(
        "markers", "smoke: Mark test as a smoke test"
    )
    config.addinivalue_line(
        "markers", "validation: Mark test as a validation test"
    )
    config.addinivalue_line(
        "markers", "functional: Mark test as a functional test"
    )
    config.addinivalue_line(
        "markers", "regression: Mark test as a regression test"
    )


@pytest.hookimpl(tryfirst=True)
def pytest_runtest_makereport(item, call):
    """
    Hook to capture test results and add custom reporting
    """
    if call.when == "call":
        if hasattr(item, "obj"):
            test_name = item.obj.__name__
            logging.info(f"Executing test: {test_name}")

