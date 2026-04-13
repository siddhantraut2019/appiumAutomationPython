from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import logging

logger = logging.getLogger(__name__)


class OnboardingPage:
    """
    Page Object Model for Tubi Onboarding Screen
    Handles interactions with all clickable elements and validations
    """

    # Locators for clickable elements
    SKIP_BUTTON = (AppiumBy.ID, "com.tubitv:id/top_skip_button_onboarding")
    SIGN_IN_LINK = (AppiumBy.ID, "com.tubitv:id/onboarding_sign_in")
    GOOGLE_SIGN_IN_BUTTON = (AppiumBy.ID, "com.tubitv:id/google_sign_in_button")
    CONTINUE_WITH_EMAIL_BUTTON = (AppiumBy.ID, "com.tubitv:id/continue_with_email_button")
    PRIVACY_POLICY_LINK = (AppiumBy.ID, "com.tubitv:id/link_privacy_policy")
    TERMS_OF_SERVICE_LINK = (AppiumBy.ID, "com.tubitv:id/link_terms_of_service")

    # Locators for text elements (for validation)
    FIND_THE_TEXT = (AppiumBy.XPATH, "//android.widget.TextView[@text='Find the']")
    UNFINDABLE_TEXT = (AppiumBy.XPATH, "//android.widget.TextView[@text='UNFINDABLE']")
    MOVIE_TITLE_TEXT = (AppiumBy.XPATH, "//android.widget.TextView[@text='The Heat (2013)']")
    TERMS_AGREEMENT_TEXT = (AppiumBy.XPATH, "//android.widget.TextView[contains(@text, 'By continuing or registering')]")
    HAVE_ACCOUNT_TEXT = (AppiumBy.XPATH, "//android.widget.TextView[@text='Have an account?']")
    ONBOARDING_IMAGE = (AppiumBy.ID, "com.tubitv:id/onboarding_image_view")
    ROOT_LAYOUT = (AppiumBy.ID, "com.tubitv:id/root_layout")

    def __init__(self, driver):
        """
        Initialize the OnboardingPage with the Appium WebDriver

        Args:
            driver: Appium WebDriver instance
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        logger.info("OnboardingPage initialized")

    # ==================== Click Methods ====================

    def click_skip_button(self):
        """
        Click on the Skip button to bypass onboarding
        """
        try:
            skip_button = self.wait.until(EC.element_to_be_clickable(self.SKIP_BUTTON))
            skip_button.click()
            logger.info("Successfully clicked Skip button")
        except Exception as e:
            logger.error(f"Failed to click Skip button: {e}")
            raise

    def click_sign_in(self):
        """
        Click on the Sign In link on the onboarding screen
        """
        try:
            sign_in_link = self.wait.until(EC.element_to_be_clickable(self.SIGN_IN_LINK))
            sign_in_link.click()
            logger.info("Successfully clicked Sign In link")
        except Exception as e:
            logger.error(f"Failed to click Sign In link: {e}")
            raise

    def click_google_sign_in(self):
        """
        Click on the Google Sign In button
        """
        try:
            google_button = self.wait.until(EC.element_to_be_clickable(self.GOOGLE_SIGN_IN_BUTTON))
            google_button.click()
            logger.info("Successfully clicked Google Sign In button")
        except Exception as e:
            logger.error(f"Failed to click Google Sign In button: {e}")
            raise

    def click_continue_with_email(self):
        """
        Click on the Continue with Email button
        """
        try:
            email_button = self.wait.until(EC.element_to_be_clickable(self.CONTINUE_WITH_EMAIL_BUTTON))
            email_button.click()
            logger.info("Successfully clicked Continue with Email button")
        except Exception as e:
            logger.error(f"Failed to click Continue with Email button: {e}")
            raise

    def click_privacy_policy(self):
        """
        Click on the Privacy Policy link
        """
        try:
            privacy_link = self.wait.until(EC.element_to_be_clickable(self.PRIVACY_POLICY_LINK))
            privacy_link.click()
            logger.info("Successfully clicked Privacy Policy link")
        except Exception as e:
            logger.error(f"Failed to click Privacy Policy link: {e}")
            raise

    def click_terms_of_service(self):
        """
        Click on the Terms of Service link
        """
        try:
            terms_link = self.wait.until(EC.element_to_be_clickable(self.TERMS_OF_SERVICE_LINK))
            terms_link.click()
            logger.info("Successfully clicked Terms of Service link")
        except Exception as e:
            logger.error(f"Failed to click Terms of Service link: {e}")
            raise

    # ==================== Validation Methods ====================

    def is_onboarding_screen_displayed(self):
        """
        Validate that the onboarding screen is displayed by checking root layout

        Returns:
            bool: True if onboarding screen is visible
        """
        try:
            root_layout = self.wait.until(EC.presence_of_element_located(self.ROOT_LAYOUT))
            logger.info("Onboarding screen is displayed")
            return root_layout.is_displayed()
        except Exception as e:
            logger.error(f"Onboarding screen not found: {e}")
            return False

    def validate_skip_button_present(self):
        """
        Validate that Skip button is present and clickable

        Returns:
            bool: True if Skip button is present and clickable
        """
        try:
            skip_button = self.wait.until(EC.presence_of_element_located(self.SKIP_BUTTON))
            is_clickable = skip_button.is_enabled()
            logger.info(f"Skip button is present and {'clickable' if is_clickable else 'not clickable'}")
            return is_clickable
        except Exception as e:
            logger.error(f"Skip button validation failed: {e}")
            return False

    def validate_sign_in_link_present(self):
        """
        Validate that Sign In link is present and clickable

        Returns:
            bool: True if Sign In link is present and clickable
        """
        try:
            sign_in = self.wait.until(EC.presence_of_element_located(self.SIGN_IN_LINK))
            is_clickable = sign_in.is_enabled()
            logger.info(f"Sign In link is present and {'clickable' if is_clickable else 'not clickable'}")
            return is_clickable
        except Exception as e:
            logger.error(f"Sign In link validation failed: {e}")
            return False

    def validate_google_sign_in_button_present(self):
        """
        Validate that Google Sign In button is present

        Returns:
            bool: True if button is present
        """
        try:
            button = self.wait.until(EC.presence_of_element_located(self.GOOGLE_SIGN_IN_BUTTON))
            logger.info("Google Sign In button is present")
            return button.is_displayed()
        except Exception as e:
            logger.error(f"Google Sign In button validation failed: {e}")
            return False

    def validate_continue_with_email_button_present(self):
        """
        Validate that Continue with Email button is present

        Returns:
            bool: True if button is present
        """
        try:
            button = self.wait.until(EC.presence_of_element_located(self.CONTINUE_WITH_EMAIL_BUTTON))
            logger.info("Continue with Email button is present")
            return button.is_displayed()
        except Exception as e:
            logger.error(f"Continue with Email button validation failed: {e}")
            return False

    def validate_privacy_policy_link_present(self):
        """
        Validate that Privacy Policy link is present

        Returns:
            bool: True if link is present
        """
        try:
            link = self.wait.until(EC.presence_of_element_located(self.PRIVACY_POLICY_LINK))
            logger.info("Privacy Policy link is present")
            return link.is_displayed()
        except Exception as e:
            logger.error(f"Privacy Policy link validation failed: {e}")
            return False

    def validate_terms_of_service_link_present(self):
        """
        Validate that Terms of Service link is present

        Returns:
            bool: True if link is present
        """
        try:
            link = self.wait.until(EC.presence_of_element_located(self.TERMS_OF_SERVICE_LINK))
            logger.info("Terms of Service link is present")
            return link.is_displayed()
        except Exception as e:
            logger.error(f"Terms of Service link validation failed: {e}")
            return False

    def validate_onboarding_text_elements(self):
        """
        Validate all key text elements on the onboarding screen

        Returns:
            dict: Dictionary with validation results for each text element
        """
        validation_results = {
            "find_the_text": False,
            "unfindable_text": False,
            "movie_title_text": False,
            "terms_agreement_text": False,
            "have_account_text": False,
        }

        try:
            # Validate "Find the" text
            find_the = self.driver.find_element(*self.FIND_THE_TEXT)
            validation_results["find_the_text"] = find_the.is_displayed()
            logger.info(f"'Find the' text: {validation_results['find_the_text']}")
        except Exception as e:
            logger.warning(f"'Find the' text not found: {e}")

        try:
            # Validate "UNFINDABLE" text
            unfindable = self.driver.find_element(*self.UNFINDABLE_TEXT)
            validation_results["unfindable_text"] = unfindable.is_displayed()
            logger.info(f"'UNFINDABLE' text: {validation_results['unfindable_text']}")
        except Exception as e:
            logger.warning(f"'UNFINDABLE' text not found: {e}")

        try:
            # Validate movie title
            movie_title = self.driver.find_element(*self.MOVIE_TITLE_TEXT)
            validation_results["movie_title_text"] = movie_title.is_displayed()
            logger.info(f"Movie title text: {validation_results['movie_title_text']}")
        except Exception as e:
            logger.warning(f"Movie title text not found: {e}")

        try:
            # Validate terms agreement text
            terms_text = self.driver.find_element(*self.TERMS_AGREEMENT_TEXT)
            validation_results["terms_agreement_text"] = terms_text.is_displayed()
            logger.info(f"Terms agreement text: {validation_results['terms_agreement_text']}")
        except Exception as e:
            logger.warning(f"Terms agreement text not found: {e}")

        try:
            # Validate "Have an account?" text
            have_account = self.driver.find_element(*self.HAVE_ACCOUNT_TEXT)
            validation_results["have_account_text"] = have_account.is_displayed()
            logger.info(f"'Have an account?' text: {validation_results['have_account_text']}")
        except Exception as e:
            logger.warning(f"'Have an account?' text not found: {e}")

        return validation_results

    def validate_all_clickable_elements(self):
        """
        Validate that all clickable elements are present on the onboarding screen

        Returns:
            dict: Dictionary with validation results for each clickable element
        """
        validation_results = {
            "skip_button": self.validate_skip_button_present(),
            "sign_in_link": self.validate_sign_in_link_present(),
            "google_sign_in_button": self.validate_google_sign_in_button_present(),
            "continue_with_email_button": self.validate_continue_with_email_button_present(),
            "privacy_policy_link": self.validate_privacy_policy_link_present(),
            "terms_of_service_link": self.validate_terms_of_service_link_present(),
        }

        logger.info(f"All clickable elements validation results: {validation_results}")
        return validation_results

    def validate_complete_onboarding_screen(self):
        """
        Perform complete validation of the onboarding screen

        Returns:
            dict: Comprehensive validation results
        """
        logger.info("Starting complete onboarding screen validation...")

        results = {
            "screen_displayed": self.is_onboarding_screen_displayed(),
            "clickable_elements": self.validate_all_clickable_elements(),
            "text_elements": self.validate_onboarding_text_elements(),
        }

        all_valid = all([
            results["screen_displayed"],
            all(results["clickable_elements"].values()),
            any(results["text_elements"].values())  # At least some text elements should be present
        ])

        logger.info(f"Complete validation result: {all_valid}")
        return results

    # ==================== Helper Methods ====================

    def get_skip_button_text(self):
        """
        Get the text of the Skip button

        Returns:
            str: Text content of the Skip button
        """
        try:
            skip_button = self.driver.find_element(*self.SKIP_BUTTON)
            text = skip_button.text
            logger.info(f"Skip button text: {text}")
            return text
        except Exception as e:
            logger.error(f"Failed to get Skip button text: {e}")
            return None

    def get_sign_in_text(self):
        """
        Get the text of the Sign In link

        Returns:
            str: Text content of the Sign In link
        """
        try:
            sign_in = self.driver.find_element(*self.SIGN_IN_LINK)
            text = sign_in.text
            logger.info(f"Sign In link text: {text}")
            return text
        except Exception as e:
            logger.error(f"Failed to get Sign In text: {e}")
            return None

    def is_onboarding_image_visible(self):
        """
        Check if the onboarding image is visible

        Returns:
            bool: True if image is displayed
        """
        try:
            image = self.driver.find_element(*self.ONBOARDING_IMAGE)
            is_visible = image.is_displayed()
            logger.info(f"Onboarding image visible: {is_visible}")
            return is_visible
        except Exception as e:
            logger.error(f"Failed to check onboarding image visibility: {e}")
            return False

