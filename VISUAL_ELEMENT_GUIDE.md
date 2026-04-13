# Tubi Onboarding Screen - Visual Element Guide

## Screen Layout Overview

```
┌─────────────────────────────────────────────┐
│  [LOGO]                        [SKIP] ✓     │  ← Skip Button (Resource ID)
│                                             │
│  ┌─────────────────────────────────────┐   │
│  │                                     │   │
│  │      [ONBOARDING IMAGE]             │   │
│  │                                     │   │
│  └─────────────────────────────────────┘   │
│                                             │
│      Find the                               │  ← Text (XPath)
│      UNFINDABLE                             │  ← Text (XPath)
│      The Heat (2013)                        │  ← Text (XPath)
│                                             │
│  ┌─────────────────────────────────────┐   │
│  │   Continue with Google          ✓  │   │  ← Google Button (Resource ID)
│  └─────────────────────────────────────┘   │
│                                             │
│  ┌─────────────────────────────────────┐   │
│  │   Continue with Email           ✓  │   │  ← Email Button (Resource ID)
│  └─────────────────────────────────────┘   │
│                                             │
│  By continuing or registering, you        │  ← Legal Text (XPath)
│  agree to Tubi's [Privacy Policy] ✓      │
│  and [Terms of Use] ✓                     │  ← Link Buttons (Resource IDs)
│                                             │
│  Have an account?  [Sign In] ✓             │  ← Sign In Link (Resource ID)
│                                             │
└─────────────────────────────────────────────┘
```

---

## Clickable Elements Locator Map

### 1️⃣ Skip Button (Top-Right)
```
┌─────────────────────────┐
│                    [SKIP] ✓  
│                        │
Resource ID: com.tubitv:id/top_skip_button_onboarding
Text: "Skip"
Bounds: [1171,105][1362,284]
Action: click_skip_button()
```

### 2️⃣ Google Sign In Button (Middle)
```
┌───────────────────────────────────────────┐
│      Continue with Google             ✓   │
└───────────────────────────────────────────┘
Resource ID: com.tubitv:id/google_sign_in_button
Bounds: [78,2398][1362,2577]
Action: click_google_sign_in()
```

### 3️⃣ Continue with Email Button (Below Google)
```
┌───────────────────────────────────────────┐
│      Continue with Email              ✓   │
└───────────────────────────────────────────┘
Resource ID: com.tubitv:id/continue_with_email_button
Bounds: [78,2618][1362,2797]
Action: click_continue_with_email()
```

### 4️⃣ Privacy Policy Link (Bottom Left)
```
...Tubi's [Privacy Policy] ✓ and...
Resource ID: com.tubitv:id/link_privacy_policy
Text: "Privacy Policy"
Bounds: [238,2224][515,2398]
Action: click_privacy_policy()
```

### 5️⃣ Terms of Service Link (Bottom Right)
```
...and agree to [Terms of Use] ✓
Resource ID: com.tubitv:id/link_terms_of_service
Text: "Terms of Use"
Bounds: [945,2224][1203,2398]
Action: click_terms_of_service()
```

### 6️⃣ Sign In Link (Bottom)
```
Have an account?  [Sign In] ✓
Resource ID: com.tubitv:id/onboarding_sign_in
Text: "Sign In"
Bounds: [812,2825][992,3004]
Action: click_sign_in()
```

---

## Method Usage Quick Reference

### For Clicking Elements:
```python
onboarding_page.click_skip_button()              # Click Skip
onboarding_page.click_sign_in()                  # Click Sign In
onboarding_page.click_google_sign_in()           # Click Google button
onboarding_page.click_continue_with_email()      # Click Email button
onboarding_page.click_privacy_policy()           # Click Privacy Policy
onboarding_page.click_terms_of_service()         # Click Terms
```

### For Validating Elements:
```python
# Individual element validation
onboarding_page.validate_skip_button_present()
onboarding_page.validate_sign_in_link_present()
onboarding_page.validate_google_sign_in_button_present()
onboarding_page.validate_continue_with_email_button_present()
onboarding_page.validate_privacy_policy_link_present()
onboarding_page.validate_terms_of_service_link_present()

# Comprehensive validation
onboarding_page.validate_all_clickable_elements()
onboarding_page.validate_onboarding_text_elements()
onboarding_page.validate_complete_onboarding_screen()
```

---

## Element Classification

### 🔘 Buttons (Clickable)
1. Skip Button
2. Google Sign In Button
3. Continue with Email Button

### 🔗 Links (Clickable)
1. Sign In Link
2. Privacy Policy Link
3. Terms of Service Link

### 📝 Text Elements (Validation)
1. "Find the" - Part of onboarding message
2. "UNFINDABLE" - Movie suggestion text
3. "The Heat (2013)" - Movie title
4. Legal agreement text
5. "Have an account?" - CTA text

### 🖼️ Non-Interactive Elements
1. Onboarding Image
2. Gradient overlays
3. Layout containers

---

## Resource IDs All Elements

| Element | Type | Resource ID |
|---------|------|-------------|
| Skip | Button | `com.tubitv:id/top_skip_button_onboarding` |
| Sign In | Link | `com.tubitv:id/onboarding_sign_in` |
| Google Sign In | Button | `com.tubitv:id/google_sign_in_button` |
| Email Button | Button | `com.tubitv:id/continue_with_email_button` |
| Privacy | Link | `com.tubitv:id/link_privacy_policy` |
| Terms | Link | `com.tubitv:id/link_terms_of_service` |
| Image | View | `com.tubitv:id/onboarding_image_view` |
| Root | Layout | `com.tubitv:id/root_layout` |

---

## Locator Strategy

### Primary Locator: Resource ID (Most Reliable)
```python
(AppiumBy.ID, "com.tubitv:id/button_resource_id")
```
✅ Fast, reliable, unique to each element

### Secondary Locator: XPath (For Text Elements)
```python
(AppiumBy.XPATH, "//android.widget.TextView[@text='Text Content']")
```
✅ Good for text-based elements

### Fallback: Class + Attributes
```python
(AppiumBy.XPATH, "//android.widget.Button[@text='Skip']")
```
✅ More resilient to ID changes

---

## Error Handling

All methods include:
- ✅ Try-except blocks
- ✅ WebDriverWait with timeout
- ✅ Element visibility checks
- ✅ Clickability verification
- ✅ Detailed error logging
- ✅ Exception re-raising for test failures

---

## Page Hierarchy

```
ComposeView (Jetpack Compose)
  ↓
ScrollableView
  ├─ onboarding_image_view (Image)
  ├─ Gradient overlays (View)
  ├─ Text views ("Find the", "UNFINDABLE", etc.)
  ├─ google_sign_in_button (Button) ← Clickable
  ├─ continue_with_email_button (Button) ← Clickable
  ├─ link_privacy_policy (Link) ← Clickable
  ├─ link_terms_of_service (Link) ← Clickable
  └─ onboarding_sign_in (Link) ← Clickable
  
+ top_skip_button_onboarding (Button) ← Clickable (Fixed Position)
```

---

## Testing Strategy

### Smoke Test (Validate Page Load)
```python
onboarding_page.is_onboarding_screen_displayed()
```

### Unit Tests (Individual Elements)
```python
onboarding_page.validate_skip_button_present()
onboarding_page.validate_sign_in_link_present()
# ... etc for each element
```

### Integration Tests (Complete Flow)
```python
onboarding_page.validate_complete_onboarding_screen()
```

### Functional Tests (Click & Navigate)
```python
onboarding_page.click_skip_button()
# Verify navigation to next screen
```

---

## Notes

- All elements use Resource IDs for maximum reliability
- Text elements validated via XPath
- 10-second WebDriverWait timeout on all operations
- Jetpack Compose requires waiting for element rendering
- Screen is scrollable for mobile optimization
- All methods include comprehensive logging

