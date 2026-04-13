#!/usr/bin/env python3
"""
Simple import test to verify the pages module can be imported correctly
"""

import sys
import os

# Add current directory to Python path to import pages module
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from pages.OnboardingPage import OnboardingPage
    print("✅ SUCCESS: OnboardingPage imported successfully!")
    print(f"   OnboardingPage class: {OnboardingPage}")
    print(f"   Available methods: {[method for method in dir(OnboardingPage) if not method.startswith('_')]}")
except ImportError as e:
    print(f"❌ FAILED: Import error - {e}")
    sys.exit(1)
except Exception as e:
    print(f"❌ FAILED: Unexpected error - {e}")
    sys.exit(1)

print("\n🎉 All imports working correctly! The module is ready to use.")
print("\nTo run actual tests, make sure:")
print("1. Appium server is running on port 4723")
print("2. Android device/emulator is connected")
print("3. Tubi app is installed on the device")
print("\nThen run: python3 tests/TestOnboardingScreen.py")
