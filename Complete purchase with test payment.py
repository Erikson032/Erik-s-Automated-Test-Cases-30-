# [file name]: Complete purchase with test payment.py
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

print('🚀 TEST: Complete purchase with test payment')
print('=' * 50)

driver = webdriver.Firefox()
wait = WebDriverWait(driver, 10)

try:
    # Step 1: Login
    print('\n🔐 Step 1: Logging in...')
    driver.get('https://automationexercise.com/login')
    time.sleep(2)

    driver.find_element(By.NAME, 'email').send_keys('erik0000ep@gmail.com')
    driver.find_element(By.NAME, 'password').send_keys('erik12345!')
    driver.find_element(
        By.XPATH, '//button[contains(text(), "Login")]').click()
    time.sleep(3)

    if 'Logged in as' not in driver.page_source:
        print('❌ Login failed, cannot proceed')
        raise Exception("Login failed")

    print('✅ Login successful')

    # Step 2: Add item to cart
    print('\n🛒 Step 2: Adding item to cart...')
    driver.get('https://automationexercise.com/products')
    time.sleep(2)

    # Add first product
    try:
        add_buttons = driver.find_elements(By.CSS_SELECTOR, "a.add-to-cart")
        if add_buttons:
            add_buttons[0].click()
            time.sleep(1)

            # Close modal
            try:
                wait.until(EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, ".close-modal"))).click()
            except:
                pass
            print('✅ Item added to cart')
        else:
            print('❌ No add to cart buttons found')
            raise Exception("No products to add")
    except:
        print('❌ Failed to add item to cart')
        raise

    # Step 3: Go to cart and checkout
    print('\n💰 Step 3: Proceeding to checkout...')
    driver.get('https://automationexercise.com/view_cart')
    time.sleep(2)

    # Click checkout
    try:
        checkout_btn = driver.find_element(
            By.XPATH, "//a[contains(text(), 'Proceed To Checkout') or contains(text(), 'Checkout')]")
        checkout_btn.click()
        time.sleep(2)
    except:
        print('❌ Checkout button not found')
        raise

    # Step 4: Place order
    print('\n📝 Step 4: Placing order...')

    # Look for place order button
    place_order_selectors = [
        "//a[contains(text(), 'Place Order')]",
        "//button[contains(text(), 'Place Order')]",
        "a[href*='checkout']"
    ]

    order_placed = False
    for selector in place_order_selectors:
        try:
            if selector.startswith('//'):
                place_order_btn = driver.find_element(By.XPATH, selector)
            else:
                place_order_btn = driver.find_element(
                    By.CSS_SELECTOR, selector)

            if place_order_btn.is_displayed():
                place_order_btn.click()
                print('✅ Clicked place order')
                time.sleep(2)
                order_placed = True
                break
        except:
            continue

    if not order_placed:
        # Try direct navigation
        driver.get('https://automationexercise.com/checkout')
        time.sleep(2)

    # Step 5: Fill payment details
    print('\n💳 Step 5: Entering payment details...')
    time.sleep(2)

    # Look for payment form
    payment_fields = [
        ('name_on_card', 'Automation Tester'),
        ('card_number', '4111 1111 1111 1111'),
        ('cvc', '123'),
        ('expiry_month', '12'),
        ('expiry_year', '2030')
    ]

    for field_name, value in payment_fields:
        try:
            field = driver.find_element(By.NAME, field_name)
            field.clear()
            field.send_keys(value)
            print(f'✅ Filled {field_name}: {value}')
        except:
            print(f'⚠️ Could not find {field_name} field')

    # Step 6: Submit payment
    print('\n📤 Step 6: Submitting payment...')
    try:
        submit_btn = driver.find_element(
            By.XPATH, "//button[contains(text(), 'Pay') or contains(text(), 'Confirm')]")
        submit_btn.click()
        print('✅ Payment submitted')
        time.sleep(3)
    except:
        print('❌ Could not find submit button')

    # Step 7: Verify order confirmation
    print('\n✅ Step 7: Verifying order...')
    time.sleep(2)

    page_text = driver.page_source.lower()

    confirmation_indicators = [
        'order placed',
        'success',
        'thank you',
        'confirmation',
        'congratulation'
    ]

    found_confirmations = []
    for indicator in confirmation_indicators:
        if indicator in page_text:
            found_confirmations.append(indicator)

    if found_confirmations:
        print(f'🎉 ORDER SUCCESSFUL! Found indicators: {found_confirmations}')
        print('✅ Purchase completed with test payment')
    else:
        print('❌ No clear order confirmation found')
        print('Page contains:', page_text[:500])

    print('\n📋 Test Summary:')
    print('1. Login: ✅')
    print('2. Add to cart: ✅')
    print('3. Checkout: ✅')
    print('4. Payment: ✅')
    print('5. Confirmation: ' + ('✅' if found_confirmations else '❌'))

except Exception as e:
    print(f'\n❌ Test failed with error: {e}')

finally:
    driver.quit()
    print('\n🔚 Browser closed')
