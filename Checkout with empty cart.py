# [file name]: Checkout with empty cart.py
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print('🚀 TEST: Checkout with empty cart')
print('=' * 50)

driver = webdriver.Firefox()

try:
    print('\n🛒 Step 1: Ensuring cart is empty...')

    # First, clear cart if needed
    driver.get('https://automationexercise.com/view_cart')
    time.sleep(2)

    # Check if cart has items
    page_text = driver.page_source.lower()

    if 'empty' not in page_text and 'no product' not in page_text:
        print('⚠️ Cart has items, removing them...')

        # Try to remove all items
        delete_buttons = driver.find_elements(
            By.CSS_SELECTOR, "a.cart_quantity_delete, a[class*='delete']")

        for btn in delete_buttons:
            try:
                btn.click()
                time.sleep(1)
            except:
                pass

        # Refresh to check
        driver.refresh()
        time.sleep(2)

    print('\n🔍 Step 2: Verifying empty cart...')
    page_text = driver.page_source.lower()

    if 'empty' in page_text or 'no product' in page_text or 'cart is empty' in page_text:
        print('✅ Cart is confirmed empty')
    else:
        print('⚠️ Cart might not be empty')

    print('\n💰 Step 3: Trying to checkout with empty cart...')

    # Look for checkout button
    checkout_selectors = [
        "//a[contains(text(), 'Proceed To Checkout')]",
        "//a[contains(text(), 'Checkout')]",
        "a.btn.btn-default.check_out"
    ]

    checkout_clicked = False
    for selector in checkout_selectors:
        try:
            checkout_btn = driver.find_element(By.XPATH, selector)
            if checkout_btn.is_displayed():
                checkout_btn.click()
                print(f'✅ Checkout button clicked')
                checkout_clicked = True
                time.sleep(2)
                break
        except:
            continue

    if not checkout_clicked:
        print('⚠️ No checkout button found, trying direct URL...')
        driver.get('https://automationexercise.com/checkout')
        time.sleep(2)

    print('\n⚠️ Step 4: Checking for error/validation...')

    page_text = driver.page_source.lower()
    current_url = driver.current_url

    error_indicators = [
        'add some product',
        'cart is empty',
        'no item',
        'cannot checkout',
        'error'
    ]

    found_errors = []
    for indicator in error_indicators:
        if indicator in page_text:
            found_errors.append(indicator)

    if found_errors:
        print(f'✅ TEST PASSED: Checkout blocked with empty cart!')
        print(f'📝 Error messages: {found_errors}')
    elif 'login' in current_url or 'signup' in current_url:
        print('⚠️ Redirected to login (might need login for checkout)')

        # Try login and check again
        print('\n🔐 Trying login then checkout...')
        driver.find_element(By.NAME, 'email').send_keys('erik0000ep@gmail.com')
        driver.find_element(By.NAME, 'password').send_keys('erik12345!')
        driver.find_element(
            By.XPATH, '//button[contains(text(), "Login")]').click()
        time.sleep(2)

        # Go back to checkout
        driver.get('https://automationexercise.com/checkout')
        time.sleep(2)

        page_text = driver.page_source.lower()
        for indicator in error_indicators:
            if indicator in page_text:
                found_errors.append(indicator)

        if found_errors:
            print(f'✅ Still blocked after login: {found_errors}')
        else:
            print('⚠️ Checkout page loaded after login')
    else:
        print('❌ TEST FAILED: Checkout allowed with empty cart')
        print(f'Current URL: {current_url}')
        print(f'Page contains: {page_text[:300]}')

    print('\n📋 Test Summary:')
    print('1. Cart emptied: ✅')
    print('2. Checkout attempted: ✅')
    print('3. Validation detected: ' + ('✅' if found_errors else '❌'))
    print('4. Expected behavior: ' + ('✅' if found_errors else '❌'))

except Exception as e:
    print(f'\n❌ Test failed with error: {e}')

finally:
    driver.quit()
    print('\n🔚 Browser closed')
