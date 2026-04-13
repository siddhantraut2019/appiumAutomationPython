# Tubi Onboarding Screen - Element Reference Guide

## Overview
This document provides a complete reference for all clickable elements and validation methods on the Tubi onboarding screen.

---

## Clickable Elements Found

### 1. Skip Button
- **Resource ID**: `com.tubitv:id/top_skip_button_onboarding`
- **Text**: "Skip"
- **Location**: Top-right corner of screen
- **Bounds**: [1171,105][1362,284]
- **Purpose**: Allows users to skip the onboarding screen
- **Method**: `click_skip_button()`
- **Validation**: `validate_skip_button_present()`

### 2. Sign In Link
- **Resource ID**: `com.tubitv:id/onboarding_sign_in`
- **Text**: "Sign In"
- **Location**: Bottom of onboarding screen
- **Bounds**: [812,2825][992,3004]
- **Purpose**: Navigates to sign-in screen for existing users
- **Method**: `click_sign_in()`
- **Validation**: `validate_sign_in_link_present()`

### 3. Google Sign In Button
- **Resource ID**: `com.tubitv:id/google_sign_in_button`
- **Text**: "Continue with Google"
- **Location**: Middle section of onboarding screen
- **Bounds**: [78,2398][1362,2577]
- **Purpose**: Enables sign-up/login via Google account
- **Method**: `click_google_sign_in()`
- **Validation**: `validate_google_sign_in_button_present()`

### 4. Continue with Email Button
- **Resource ID**: `com.tubitv:id/continue_with_email_button`
- **Text**: "Continue with Email"
- **Location**: Below Google Sign In button
- **Bounds**: [78,2618][1362,2797]
- **Purpose**: Enables sign-up/login via email
- **Method**: `click_continue_with_email()`
- **Validation**: `validate_continue_with_email_button_present()`

### 5. Privacy Policy Link
- **Resource ID**: `com.tubitv:id/link_privacy_policy`
- **Text**: "Privacy Policy"
- **Location**: Bottom section with terms
- **Bounds**: [238,2224][515,2398]
- **Purpose**: Opens Tubi's privacy policy
- **Method**: `click_privacy_policy()`
- **Validation**: `validate_privacy_policy_link_present()`

### 6. Terms of Service Link
- **Resource ID**: `com.tubitv:id/link_terms_of_service`
- **Text**: "Terms of Use"
- **Location**: Bottom section with terms
- **Bounds**: [945,2224][1203,2398]
- **Purpose**: Opens Tubi's terms of service
- **Method**: `click_terms_of_service()`
- **Validation**: `validate_terms_of_service_link_present()`

---

## Text Elements for Validation

### 1. "Find the" Text
- **Text**: "Find the"
- **Location**: Upper-middle section
- **Purpose**: Part of onboarding message

### 2. "UNFINDABLE" Text
- **Text**: "UNFINDABLE"
- **Location**: Below "Find the"
- **Purpose**: Part of onboarding message

### 3. Movie Title
- **Text**: "The Heat (2013)"
- **Location**: Below "UNFINDABLE"
- **Purpose**: Featured movie example

### 4. Terms Agreement Text
- **Text**: "By continuing or registering, you agree that you have read and understood Tubi's"
- **Location**: Bottom section
- **Purpose**: Legal agreement notice

### 5. "Have an account?" Text
- **Text**: "Have an account?"
- **Location**: Near Sign In link
- **Purpose**: Prompt for existing users

---

## Main Page Object Methods

### Click Methods (Interact with elements)
```python
onboarding_page.click_skip_button()                    # Click Skip button
onboarding_page.click_sign_in()                        # Click Sign In link
onboarding_page.click_google_sign_in()                 # Click Google Sign In
onboarding_page.click_continue_with_email()            # Click Email button
onboarding_page.click_privacy_policy()                 # Click Privacy Policy
onboarding_page.click_terms_of_service()               # Click Terms of Service
```

### Validation Methods (Verify element presence)
```python
onboarding_page.is_onboarding_screen_displayed()              # Check if screen is visible
onboarding_page.validate_skip_button_present()                # Validate Skip button
onboarding_page.validate_sign_in_link_present()               # Validate Sign In link
onboarding_page.validate_google_sign_in_button_present()      # Validate Google button
onboarding_page.validate_continue_with_email_button_present() # Validate Email button
onboarding_page.validate_privacy_policy_link_present()        # Validate Privacy link
onboarding_page.validate_terms_of_service_link_present()      # Validate Terms link
onboarding_page.validate_onboarding_text_elements()           # Validate all text elements
onboarding_page.validate_all_clickable_elements()             # Validate all clickable elements
onboarding_page.validate_complete_onboarding_screen()         # Complete screen validation
```

### Helper Methods
```python
onboarding_page.get_skip_button_text()                 # Get Skip button text
onboarding_page.get_sign_in_text()                     # Get Sign In text
onboarding_page.is_onboarding_image_visible()          # Check if image is visible
```

---

## Usage Example

```python
from appium import webdriver
from appium.options.android import UiAutomator2Options
from pages.OnboardingPage import OnboardingPage
import time

# Initialize driver
options = UiAutomator2Options()
options.platform_name = "Android"
options.automation_name = "UiAutomator2"
options.udid = "R3CN90HP0MP"
options.app_package = "com.tubitv"
options.app_activity = "com.tubitv.activities.MainActivity"

driver = webdriver.Remote(options=options)
time.sleep(5)

# Create page object
onboarding_page = OnboardingPage(driver)

# Validate onboarding screen
results = onboarding_page.validate_complete_onboarding_screen()
print(f"Validation results: {results}")

# Click Skip button
onboarding_page.click_skip_button()

# Or Click Sign In
# onboarding_page.click_sign_in()

driver.quit()
```

---

## Screen Structure Hierarchy

```
FrameLayout (Package: com.tubitv)
├── LinearLayout
│   └── FrameLayout
│       └── LinearLayout (action_bar_root)
│           └── FrameLayout (android:id/content)
│               └── ViewGroup (root_layout)
│                   ├── FrameLayout (activity_container)
│                   │   └── FrameLayout
│                   │       └── ComposeView
│                   │           └── View (scrollable)
│                   │               ├── View (onboarding_image_view) - Image
│                   │               ├── View - Gradient overlays
│                   │               ├── Text Elements
│                   │               ├── Buttons (Sign In, Google, Email)
│                   │               ├── Policy Links
│                   │               └── Additional Views
│                   └── ComposeView (global_compose_host)
```

---

## Notes

1. All clickable elements use Resource ID (AppiumBy.ID) as the primary locator for reliability
2. Text elements use XPath for validation
3. The page uses Jetpack Compose for UI rendering
4. All methods include built-in error handling and logging
5. WebDriverWait is used with a 10-second timeout for element interactions
6. The onboarding screen is scrollable if needed

