# [file name]: Login with wrong password.py
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print('🚀 TEST: Login with wrong password')
print('=' * 50)

driver = webdriver.Firefox()
try:
    driver.get('https://automationexercise.com/login')
    time.sleep(3)

    # Use valid email but wrong password
    email = "erik0000ep@gmail.com"
    wrong_password = "wrongpassword123"

    print(f'\n📧 Using email: {email}')
    print(f'🔐 Using wrong password: {wrong_password}')

    driver.find_element(By.NAME, 'email').send_keys(email)
    driver.find_element(By.NAME, 'password').send_keys(wrong_password)
    driver.find_element(
        By.XPATH, '//button[contains(text(), "Login")]').click()
    time.sleep(3)

    # Check for error message
    page_text = driver.page_source.lower()

    if 'incorrect' in page_text or 'invalid' in page_text or 'error' in page_text:
        print('\n✅ TEST PASSED: Error message displayed as expected')
        print('📝 Error message found on page')
    else:
        print('\n❌ TEST FAILED: No error message found')

    # Check if still on login page
    if 'login' in driver.current_url:
        print('✅ Still on login page (expected)')
    else:
        print('⚠️  Not on login page anymore')

finally:
    driver.quit()
    print('\n🔚 Test completed')
