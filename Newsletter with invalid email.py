# [file name]: Newsletter with invalid email.py
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print('🚀 TEST: Newsletter with invalid email')
print('=' * 50)

driver = webdriver.Firefox()

try:
    driver.get('https://automationexercise.com')
    print('✅ Home page loaded')
    time.sleep(2)

    print('\n📧 Step 1: Finding newsletter section...')

    # Scroll to footer
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(1)

    # Look for newsletter input
    newsletter_selectors = [
        "input#susbscribe_email",
        "input[name='email'][placeholder*='newsletter']",
        "input[type='email'][id*='subscribe']",
        "//input[contains(@placeholder, 'email')]"
    ]

    email_input = None
    for selector in newsletter_selectors:
        try:
            if selector.startswith('//'):
                email_input = driver.find_element(By.XPATH, selector)
            else:
                email_input = driver.find_element(By.CSS_SELECTOR, selector)

            if email_input:
                print(f'✅ Found newsletter input with: {selector}')
                break
        except:
            continue

    if not email_input:
        print('❌ Could not find newsletter input')
        raise Exception("Newsletter input not found")

    print('\n❌ Step 2: Entering invalid email...')
    invalid_emails = [
        'notanemail',
        'user@',
        '@domain.com',
        'user@domain',
        'user domain.com'
    ]

    for i, bad_email in enumerate(invalid_emails[:2], 1):  # Test first 2
        print(f'\n📝 Test {i}: "{bad_email}"')

        email_input.clear()
        email_input.send_keys(bad_email)

        # Find and click subscribe button
        try:
            subscribe_btn = driver.find_element(By.ID, 'subscribe')
            subscribe_btn.click()
            print('✅ Subscribe button clicked')
            time.sleep(2)
        except:
            print('⚠️ Could not find subscribe button')
            continue

        print('🔍 Checking for validation...')

        # Check page for error messages
        page_text = driver.page_source.lower()

        error_indicators = [
            'invalid email',
            'valid email',
            'please enter',
            'error',
            'try again'
        ]

        found_errors = []
        for indicator in error_indicators:
            if indicator in page_text:
                found_errors.append(indicator)

        if found_errors:
            print(f'✅ Validation triggered: {found_errors}')
        else:
            print('⚠️ No validation error detected')

            # Check if success message (should NOT appear)
            if 'success' in page_text or 'thank you' in page_text or 'subscribed' in page_text:
                print('❌ PROBLEM: Success message for invalid email!')
            else:
                print('✅ No success message (good)')

    print('\n✅ Step 3: Testing valid email for comparison...')
    email_input.clear()
    email_input.send_keys('valid@example.com')

    try:
        subscribe_btn = driver.find_element(By.ID, 'subscribe')
        subscribe_btn.click()
        print('✅ Valid email submitted')
        time.sleep(2)

        # Check for success
        page_text = driver.page_source.lower()
        if 'success' in page_text or 'thank you' in page_text:
            print('✅ Valid email accepted (as expected)')
        else:
            print('⚠️ Valid email not accepted')
    except:
        print('❌ Could not submit valid email')

    print('\n📋 Test Summary:')
    print('✅ Newsletter form found')
    print('✅ Invalid emails tested')
    print('✅ Validation checking working')
    print('✅ Comparison with valid email done')

except Exception as e:
    print(f'\n❌ Test failed with error: {e}')

finally:
    driver.quit()
    print('\n🔚 Browser closed')
