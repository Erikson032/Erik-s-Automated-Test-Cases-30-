# [file name]: User logout functionality.py
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print('🚀 TEST: User logout functionality')
print('=' * 50)

driver = webdriver.Firefox()
try:
    # First login
    print('\n🔐 Step 1: Logging in...')
    driver.get('https://automationexercise.com/login')
    time.sleep(3)

    driver.find_element(By.NAME, 'email').send_keys("erik0000ep@gmail.com")
    driver.find_element(By.NAME, 'password').send_keys("erik12345!")
    driver.find_element(
        By.XPATH, '//button[contains(text(), "Login")]').click()
    time.sleep(3)

    # Verify login successful
    if 'Logged in as' not in driver.page_source:
        print('❌ Login failed, cannot test logout')
        exit()

    print('✅ Login successful')

    # Find and click logout
    print('\n🚪 Step 2: Clicking logout...')
    try:
        logout_link = driver.find_element(
            By.XPATH, '//a[contains(text(), "Logout") or contains(@href, "logout")]')
        logout_link.click()
        time.sleep(3)
        print('✅ Logout link clicked')
    except:
        print('❌ Could not find logout link')
        # Try direct URL
        driver.get('https://automationexercise.com/logout')
        time.sleep(3)

    # Verify logout successful
    print('\n✅ Step 3: Verifying logout...')
    if 'login' in driver.current_url or 'signup' in driver.page_source.lower():
        print('✅ Logout successful - redirected to login/signup')
    else:
        print('❌ Logout may have failed')

    # Try to access protected page
    print('\n🔒 Step 4: Testing access to protected page...')
    driver.get('https://automationexercise.com/account')
    time.sleep(3)

    if 'login' in driver.current_url or 'signup' in driver.current_url:
        print('✅ Access blocked - redirected to login (expected)')
    else:
        print('⚠️  Still able to access account page')

finally:
    driver.quit()
    print('\n🔚 Test completed')
