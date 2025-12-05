# [file name]: Payment with invalid card.py
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print('🚀 TEST: Payment with invalid card')
print('=' * 50)

driver = webdriver.Firefox()

try:
    # Add item to cart first
    print('\n🛒 Step 1: Adding item to cart...')
    driver.get('https://automationexercise.com/products')
    time.sleep(2)

    # Quick add to cart
    try:
        add_buttons = driver.find_elements(By.CSS_SELECTOR, "a.add-to-cart")
        if add_buttons:
            add_buttons[0].click()
            time.sleep(1)
            print('✅ Item added to cart')

            # Close modal
            try:
                driver.find_element(By.CSS_SELECTOR, ".close-modal").click()
            except:
                pass
    except:
        print('⚠️ Could not add item, continuing anyway')

    # Go to checkout
    print('\n💰 Step 2: Going to checkout...')
    driver.get('https://automationexercise.com/checkout')
    time.sleep(3)

    # If login required, login quickly
    if 'login' in driver.current_url:
        print('🔐 Logging in first...')
        driver.find_element(By.NAME, 'email').send_keys('erik0000ep@gmail.com')
        driver.find_element(By.NAME, 'password').send_keys('erik12345!')
        driver.find_element(
            By.XPATH, '//button[contains(text(), "Login")]').click()
        time.sleep(2)
        driver.get('https://automationexercise.com/checkout')
        time.sleep(2)

    print('\n💳 Step 3: Entering invalid card details...')

    # Enter payment details with invalid card
    payment_data = {
        'name_on_card': 'Test User',
        'card_number': '1234 5678 9012 3456',  # Invalid card
        'cvc': '999',
        'expiry_month': '01',
        'expiry_year': '2025'
    }

    for field_name, value in payment_data.items():
        try:
            field = driver.find_element(By.NAME, field_name)
            field.clear()
            field.send_keys(value)
            print(f'✅ Filled {field_name}')
        except:
            print(f'⚠️ Could not find {field_name}')

    print('\n📤 Step 4: Submitting invalid payment...')
    try:
        pay_button = driver.find_element(
            By.XPATH, "//button[contains(text(), 'Pay') or contains(text(), 'Confirm')]")
        pay_button.click()
        print('✅ Payment submitted')
        time.sleep(3)
    except:
        print('❌ Could not find submit button')

    print('\n❌ Step 5: Checking for error message...')
    time.sleep(2)

    page_text = driver.page_source.lower()

    error_indicators = [
        'declined',
        'invalid',
        'error',
        'failed',
        'unsuccessful',
        'try again'
    ]

    found_errors = []
    for indicator in error_indicators:
        if indicator in page_text:
            found_errors.append(indicator)

    if found_errors:
        print(f'✅ TEST PASSED: Payment error detected!')
        print(f'📝 Error indicators found: {found_errors}')
    else:
        print('❌ TEST FAILED: No payment error detected')
        print('⚠️ Page might have accepted invalid card')
        print(f'Page snippet: {page_text[:300]}')

    print('\n🎯 Expected Result: Should show payment declined error')
    print(
        f'📊 Actual Result: {"Error shown" if found_errors else "No error shown"}')

except Exception as e:
    print(f'\n❌ Test failed with error: {e}')

finally:
    driver.quit()
    print('\n🔚 Browser closed')
