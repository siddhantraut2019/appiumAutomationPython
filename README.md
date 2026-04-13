# Tubi Onboarding Screen Automation

A comprehensive Appium automation framework for testing the Tubi TV onboarding screen on Android devices.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Available Methods](#available-methods)
- [Running Tests](#running-tests)
- [Documentation](#documentation)
- [Clickable Elements](#clickable-elements)

---

## 🎯 Overview

This project provides a robust, well-documented automation framework for testing all interactive elements on the Tubi TV onboarding screen. The framework follows the **Page Object Model** (POM) pattern and includes:

- ✅ 6 clickable elements (buttons and links)
- ✅ 5 text elements for validation
- ✅ 9 dedicated validation methods
- ✅ Comprehensive error handling
- ✅ Complete test suite with 8 tests
- ✅ Detailed logging and reporting

---

## ✨ Features

### Page Object Model Implementation
- Clean, maintainable code structure
- Centralized locators and methods
- Easy to extend and modify
- Follows automation best practices

### Comprehensive Element Coverage
- All 6 clickable elements identified and mapped
- All 5 key text elements documented
- Helper methods for element retrieval
- Visibility and clickability checks

### Robust Error Handling
- Try-catch blocks on all interactions
- WebDriverWait with configurable timeout
- Detailed exception logging
- Graceful failure handling

### Complete Test Suite
- 8 standalone test cases
- Smoke, validation, and functional tests
- Test summary reporting
- Pytest configuration support

### Excellent Documentation
- Visual element guide
- Complete reference documentation
- Inline code comments
- Usage examples

---

## 📁 Project Structure

```
appiumAutomationPython/
├── pages/
│   ├── __init__.py
│   └── OnboardingPage.py              # Main Page Object Model
├── tests/
│   ├── __init__.py
│   └── TestOnboardingScreen.py        # Test suite (8 tests)
├── resources/
│   └── android/
│       └── appLaunchLandingPage.xml   # UI Hierarchy XML
├── conftest.py                         # Pytest configuration & fixtures
├── HelloWorld.py                       # Existing test file
├── LaunchApp.py                        # Existing test file
├── TestTubi.py                         # Existing test file
├── main.py                             # Existing test file
├── IMPLEMENTATION_SUMMARY.md           # Implementation details
├── ONBOARDING_ELEMENTS_REFERENCE.md   # Element reference
├── VISUAL_ELEMENT_GUIDE.md            # Visual guide
└── README.md                           # This file
```

---

## 🚀 Installation

### Prerequisites
- Python 3.7+
- Appium Server running
- Android device/emulator connected
- Tubi app installed

### Setup

1. **Install dependencies:**
```bash
pip install appium-python-client selenium
```

2. **Update device configuration:**
Edit `pages/OnboardingPage.py` or `tests/TestOnboardingScreen.py`:
```python
options.udid = "YOUR_DEVICE_UDID"  # Change this
```

3. **Optional - Install pytest for advanced testing:**
```bash
pip install pytest pytest-html
```

---

## 🎬 Quick Start

### Basic Usage - Click Skip Button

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

# Validate all elements present
results = onboarding_page.validate_complete_onboarding_screen()
print(f"Validation: {results}")

# Click Skip button
onboarding_page.click_skip_button()

driver.quit()
```

### Click Sign In

```python
onboarding_page.click_sign_in()
```

### Validate Page Elements

```python
# Validate individual elements
skip_valid = onboarding_page.validate_skip_button_present()
signin_valid = onboarding_page.validate_sign_in_link_present()

# Validate all clickable elements
all_elements = onboarding_page.validate_all_clickable_elements()

# Validate text elements
text_elements = onboarding_page.validate_onboarding_text_elements()

# Complete validation
complete = onboarding_page.validate_complete_onboarding_screen()
```

---

## 📚 Available Methods

### Click Methods

| Method | Description |
|--------|-------------|
| `click_skip_button()` | Click Skip button |
| `click_sign_in()` | Click Sign In link |
| `click_google_sign_in()` | Click Google Sign In button |
| `click_continue_with_email()` | Click Continue with Email button |
| `click_privacy_policy()` | Click Privacy Policy link |
| `click_terms_of_service()` | Click Terms of Service link |

### Validation Methods

| Method | Returns | Description |
|--------|---------|-------------|
| `is_onboarding_screen_displayed()` | bool | Check if screen visible |
| `validate_skip_button_present()` | bool | Validate Skip button |
| `validate_sign_in_link_present()` | bool | Validate Sign In link |
| `validate_google_sign_in_button_present()` | bool | Validate Google button |
| `validate_continue_with_email_button_present()` | bool | Validate Email button |
| `validate_privacy_policy_link_present()` | bool | Validate Privacy link |
| `validate_terms_of_service_link_present()` | bool | Validate Terms link |
| `validate_all_clickable_elements()` | dict | Validate all buttons/links |
| `validate_onboarding_text_elements()` | dict | Validate all text elements |
| `validate_complete_onboarding_screen()` | dict | Complete screen validation |

### Helper Methods

| Method | Returns | Description |
|--------|---------|-------------|
| `get_skip_button_text()` | str | Get Skip button text |
| `get_sign_in_text()` | str | Get Sign In text |
| `is_onboarding_image_visible()` | bool | Check if image visible |

---

## 🧪 Running Tests

### Run All Tests (Standalone)
```bash
cd /Users/admin/Documents/appiumAutomationPython
python tests/TestOnboardingScreen.py
```

### Run with Pytest
```bash
pytest tests/TestOnboardingScreen.py -v
```

### Run Specific Test
```bash
pytest tests/TestOnboardingScreen.py::TestOnboardingScreen::test_click_skip_button -v
```

### Run with HTML Report
```bash
pytest tests/TestOnboardingScreen.py -v --html=report.html
```

### Using Pytest Fixtures
```python
# conftest.py provides:
# - driver: Appium WebDriver instance
# - onboarding_page: OnboardingPage object (pre-initialized)

def test_something(onboarding_page):
    result = onboarding_page.validate_skip_button_present()
    assert result is True
```

---

## 📖 Documentation

### Reference Guides
1. **[IMPLEMENTATION_SUMMARY.md](./IMPLEMENTATION_SUMMARY.md)** - Overview of implementation
2. **[ONBOARDING_ELEMENTS_REFERENCE.md](./ONBOARDING_ELEMENTS_REFERENCE.md)** - Detailed element reference
3. **[VISUAL_ELEMENT_GUIDE.md](./VISUAL_ELEMENT_GUIDE.md)** - Visual layout and locators

### In-Code Documentation
- Comprehensive docstrings on all methods
- Inline comments explaining logic
- Type hints on parameters
- Detailed logging messages

---

## 🔘 Clickable Elements

### 1. Skip Button
- **Resource ID**: `com.tubitv:id/top_skip_button_onboarding`
- **Text**: "Skip"
- **Location**: Top-right corner
- **Method**: `click_skip_button()`

### 2. Sign In Link
- **Resource ID**: `com.tubitv:id/onboarding_sign_in`
- **Text**: "Sign In"
- **Location**: Bottom of screen
- **Method**: `click_sign_in()`

### 3. Google Sign In Button
- **Resource ID**: `com.tubitv:id/google_sign_in_button`
- **Text**: "Continue with Google"
- **Location**: Middle section
- **Method**: `click_google_sign_in()`

### 4. Continue with Email Button
- **Resource ID**: `com.tubitv:id/continue_with_email_button`
- **Text**: "Continue with Email"
- **Location**: Below Google button
- **Method**: `click_continue_with_email()`

### 5. Privacy Policy Link
- **Resource ID**: `com.tubitv:id/link_privacy_policy`
- **Text**: "Privacy Policy"
- **Location**: Bottom section
- **Method**: `click_privacy_policy()`

### 6. Terms of Service Link
- **Resource ID**: `com.tubitv:id/link_terms_of_service`
- **Text**: "Terms of Use"
- **Location**: Bottom section
- **Method**: `click_terms_of_service()`

---

## 🔍 Text Elements for Validation

1. **"Find the"** - Part of onboarding message
2. **"UNFINDABLE"** - Movie suggestion text
3. **"The Heat (2013)"** - Movie title
4. **Legal agreement text** - "By continuing or registering..."
5. **"Have an account?"** - Call-to-action text

---

## 🛠️ Customization

### Change Device Configuration
```python
# In OnboardingPage.py or tests
options.udid = "YOUR_DEVICE_ID"
```

### Adjust Timeout
```python
# In OnboardingPage.__init__()
self.wait = WebDriverWait(driver, 15)  # Change from 10 to 15 seconds
```

### Modify Locators
```python
# In OnboardingPage class
SKIP_BUTTON = (AppiumBy.ID, "new.resource.id")
```

---

## 📝 Logging

All operations are logged with:
- ✅ Timestamp
- ✅ Logger name
- ✅ Log level (INFO, ERROR, WARNING)
- ✅ Detailed message

View logs:
```bash
python tests/TestOnboardingScreen.py 2>&1 | tee test.log
```

---

## ✅ Best Practices Used

- ✅ Page Object Model pattern
- ✅ DRY (Don't Repeat Yourself) principle
- ✅ Comprehensive error handling
- ✅ Explicit waits (WebDriverWait)
- ✅ Logging and reporting
- ✅ Single responsibility principle
- ✅ Proper exception handling
- ✅ Detailed documentation
- ✅ Type hints and docstrings
- ✅ Test isolation with fixtures

---

## 🤝 Contributing

To extend this framework:

1. Add new methods to `OnboardingPage` class
2. Add corresponding tests to `TestOnboardingScreen`
3. Update documentation
4. Maintain logging standards
5. Follow POM pattern

---

## 📞 Support

For issues or questions:
1. Check the documentation files
2. Review code comments and docstrings
3. Check logs for error details
4. Verify device configuration
5. Ensure Appium server is running

---

## 📄 License

This project is provided as-is for automation testing purposes.

---

## 🎓 Learning Resources

- [Appium Documentation](http://appium.io/)
- [Selenium Python Documentation](https://selenium-python.readthedocs.io/)
- [Page Object Model Pattern](https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/)
- [Android UI Automation](https://developer.android.com/training/testing/ui-testing)

---

**Last Updated**: April 12, 2026
**Framework Version**: 1.0
**Status**: Production Ready ✅

