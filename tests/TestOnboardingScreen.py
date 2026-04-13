from appium import webdriver
from appium.options.android import UiAutomator2Options
import time
import logging
import sys
import os

# Add current directory to Python path to import pages module
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.OnboardingPage import OnboardingPage

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class TestOnboardingScreen:
    """
    Test class for Tubi onboarding screen interactions
    """

    def setup_driver(self):
        """
        Initialize and configure the Appium driver

        Returns:
            WebDriver: Configured Appium WebDriver instance
        """
        options = UiAutomator2Options()
        options.platform_name = "Android"
        options.automation_name = "UiAutomator2"
        options.udid = "R3CN90HP0MP"
        options.app_package = "com.tubitv"
        options.app_activity = "com.tubitv.activities.MainActivity"

        try:
            driver = webdriver.Remote(options=options)
            logger.info("Appium driver initialized successfully")
            return driver
        except Exception as e:
            logger.error(f"Failed to initialize Appium driver: {e}")
            raise

    def test_validate_onboarding_screen_elements(self):
        """
        Test: Validate all elements on onboarding screen are present
        """
        driver = self.setup_driver()
        try:
            logger.info("Starting test: Validate onboarding screen elements")
            time.sleep(5)  # Wait for app to load

            # Initialize page object
            onboarding_page = OnboardingPage(driver)

            # Validate screen is displayed
            assert onboarding_page.is_onboarding_screen_displayed(), \
                "Onboarding screen not displayed"
            logger.info("✓ Onboarding screen is displayed")

            # Validate all clickable elements
            clickable_validation = onboarding_page.validate_all_clickable_elements()
            assert all(clickable_validation.values()), \
                f"Some clickable elements missing: {clickable_validation}"
            logger.info("✓ All clickable elements are present")

            # Validate text elements
            text_validation = onboarding_page.validate_onboarding_text_elements()
            logger.info(f"Text elements validation: {text_validation}")

            logger.info("✓ Test passed: All onboarding screen elements validated")

        except AssertionError as e:
            logger.error(f"✗ Test failed: {e}")
            raise
        except Exception as e:
            logger.error(f"✗ Test error: {e}")
            raise
        finally:
            driver.quit()

    def test_click_skip_button(self):
        """
        Test: Click Skip button on onboarding screen
        """
        driver = self.setup_driver()
        try:
            logger.info("Starting test: Click Skip button")
            time.sleep(5)  # Wait for app to load

            # Initialize page object
            onboarding_page = OnboardingPage(driver)

            # Validate skip button is present before clicking
            assert onboarding_page.validate_skip_button_present(), \
                "Skip button not present or not clickable"
            logger.info("✓ Skip button is present and clickable")

            # Get button text for verification
            button_text = onboarding_page.get_skip_button_text()
            assert button_text == "Skip", f"Expected 'Skip' button, got '{button_text}'"
            logger.info(f"✓ Skip button text verified: {button_text}")

            # Click skip button
            onboarding_page.click_skip_button()
            logger.info("✓ Skip button clicked successfully")

            time.sleep(3)  # Wait for navigation
            logger.info("✓ Test passed: Skip button clicked successfully")

        except AssertionError as e:
            logger.error(f"✗ Test failed: {e}")
            raise
        except Exception as e:
            logger.error(f"✗ Test error: {e}")
            raise
        finally:
            driver.quit()

    def test_click_sign_in(self):
        """
        Test: Click Sign In link on onboarding screen
        """
        driver = self.setup_driver()
        try:
            logger.info("Starting test: Click Sign In link")
            time.sleep(5)  # Wait for app to load

            # Initialize page object
            onboarding_page = OnboardingPage(driver)

            # Validate sign in link is present
            assert onboarding_page.validate_sign_in_link_present(), \
                "Sign In link not present or not clickable"
            logger.info("✓ Sign In link is present and clickable")

            # Get sign in text for verification
            sign_in_text = onboarding_page.get_sign_in_text()
            assert sign_in_text == "Sign In", f"Expected 'Sign In' link, got '{sign_in_text}'"
            logger.info(f"✓ Sign In link text verified: {sign_in_text}")

            # Click sign in link
            onboarding_page.click_sign_in()
            logger.info("✓ Sign In link clicked successfully")

            time.sleep(3)  # Wait for navigation
            logger.info("✓ Test passed: Sign In link clicked successfully")

        except AssertionError as e:
            logger.error(f"✗ Test failed: {e}")
            raise
        except Exception as e:
            logger.error(f"✗ Test error: {e}")
            raise
        finally:
            driver.quit()

    def test_click_google_sign_in(self):
        """
        Test: Click Google Sign In button
        """
        driver = self.setup_driver()
        try:
            logger.info("Starting test: Click Google Sign In button")
            time.sleep(5)  # Wait for app to load

            # Initialize page object
            onboarding_page = OnboardingPage(driver)

            # Validate button is present
            assert onboarding_page.validate_google_sign_in_button_present(), \
                "Google Sign In button not present"
            logger.info("✓ Google Sign In button is present")

            # Click button
            onboarding_page.click_google_sign_in()
            logger.info("✓ Google Sign In button clicked successfully")

            time.sleep(3)  # Wait for navigation
            logger.info("✓ Test passed: Google Sign In button clicked successfully")

        except AssertionError as e:
            logger.error(f"✗ Test failed: {e}")
            raise
        except Exception as e:
            logger.error(f"✗ Test error: {e}")
            raise
        finally:
            driver.quit()

    def test_click_continue_with_email(self):
        """
        Test: Click Continue with Email button
        """
        driver = self.setup_driver()
        try:
            logger.info("Starting test: Click Continue with Email button")
            time.sleep(5)  # Wait for app to load

            # Initialize page object
            onboarding_page = OnboardingPage(driver)

            # Validate button is present
            assert onboarding_page.validate_continue_with_email_button_present(), \
                "Continue with Email button not present"
            logger.info("✓ Continue with Email button is present")

            # Click button
            onboarding_page.click_continue_with_email()
            logger.info("✓ Continue with Email button clicked successfully")

            time.sleep(3)  # Wait for navigation
            logger.info("✓ Test passed: Continue with Email button clicked successfully")

        except AssertionError as e:
            logger.error(f"✗ Test failed: {e}")
            raise
        except Exception as e:
            logger.error(f"✗ Test error: {e}")
            raise
        finally:
            driver.quit()

    def test_click_privacy_policy(self):
        """
        Test: Click Privacy Policy link
        """
        driver = self.setup_driver()
        try:
            logger.info("Starting test: Click Privacy Policy link")
            time.sleep(5)  # Wait for app to load

            # Initialize page object
            onboarding_page = OnboardingPage(driver)

            # Validate link is present
            assert onboarding_page.validate_privacy_policy_link_present(), \
                "Privacy Policy link not present"
            logger.info("✓ Privacy Policy link is present")

            # Click link
            onboarding_page.click_privacy_policy()
            logger.info("✓ Privacy Policy link clicked successfully")

            time.sleep(3)  # Wait for navigation
            logger.info("✓ Test passed: Privacy Policy link clicked successfully")

        except AssertionError as e:
            logger.error(f"✗ Test failed: {e}")
            raise
        except Exception as e:
            logger.error(f"✗ Test error: {e}")
            raise
        finally:
            driver.quit()

    def test_click_terms_of_service(self):
        """
        Test: Click Terms of Service link
        """
        driver = self.setup_driver()
        try:
            logger.info("Starting test: Click Terms of Service link")
            time.sleep(5)  # Wait for app to load

            # Initialize page object
            onboarding_page = OnboardingPage(driver)

            # Validate link is present
            assert onboarding_page.validate_terms_of_service_link_present(), \
                "Terms of Service link not present"
            logger.info("✓ Terms of Service link is present")

            # Click link
            onboarding_page.click_terms_of_service()
            logger.info("✓ Terms of Service link clicked successfully")

            time.sleep(3)  # Wait for navigation
            logger.info("✓ Test passed: Terms of Service link clicked successfully")

        except AssertionError as e:
            logger.error(f"✗ Test failed: {e}")
            raise
        except Exception as e:
            logger.error(f"✗ Test error: {e}")
            raise
        finally:
            driver.quit()

    def test_complete_onboarding_validation(self):
        """
        Test: Complete comprehensive validation of onboarding screen
        """
        driver = self.setup_driver()
        try:
            logger.info("Starting test: Complete onboarding screen validation")
            time.sleep(5)  # Wait for app to load

            # Initialize page object
            onboarding_page = OnboardingPage(driver)

            # Perform complete validation
            validation_results = onboarding_page.validate_complete_onboarding_screen()

            # Verify screen is displayed
            assert validation_results["screen_displayed"], \
                "Onboarding screen not displayed"
            logger.info("✓ Onboarding screen is displayed")

            # Verify all clickable elements are present
            for element, is_valid in validation_results["clickable_elements"].items():
                assert is_valid, f"Clickable element '{element}' not valid"
                logger.info(f"✓ {element} is valid")

            # Log text elements validation
            logger.info(f"Text elements validation: {validation_results['text_elements']}")

            logger.info("✓ Test passed: Complete onboarding screen validation successful")

        except AssertionError as e:
            logger.error(f"✗ Test failed: {e}")
            raise
        except Exception as e:
            logger.error(f"✗ Test error: {e}")
            raise
        finally:
            driver.quit()


if __name__ == "__main__":
    test_suite = TestOnboardingScreen()

    # Run all tests
    tests = [
        test_suite.test_validate_onboarding_screen_elements,
        test_suite.test_click_skip_button,
        test_suite.test_click_sign_in,
        test_suite.test_click_google_sign_in,
        test_suite.test_click_continue_with_email,
        test_suite.test_click_privacy_policy,
        test_suite.test_click_terms_of_service,
        test_suite.test_complete_onboarding_validation,
    ]

    passed = 0
    failed = 0

    for test in tests:
        try:
            test()
            passed += 1
        except Exception as e:
            failed += 1
            logger.error(f"Test {test.__name__} failed")

    logger.info(f"\n\nTest Summary: {passed} passed, {failed} failed out of {len(tests)} tests")
