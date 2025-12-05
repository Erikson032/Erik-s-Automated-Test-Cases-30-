# [file name]: Register with existing email.py
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print('🚀 TEST: Register with existing email')
print('=' * 50)

driver = webdriver.Firefox()
try:
    driver.get('https://automationexercise.com/signup')
    time.sleep(3)

    # Use existing email
    existing_email = "erik0000ep@gmail.com"

    print(f'\n📝 Using existing email: {existing_email}')

    driver.find_element(By.NAME, 'name').send_keys('Test User')
    driver.find_element(By.NAME, 'email').send_keys(existing_email)
    driver.find_element(
        By.XPATH, '//button[contains(text(), "Signup")]').click()
    time.sleep(3)

    # Check for error message
    page_text = driver.page_source.lower()

    if 'already exist' in page_text or 'already registered' in page_text:
        print('\n✅ TEST PASSED: Duplicate email error displayed')
        print('📝 Error message found on page')
    else:
        print('\n❌ TEST FAILED: No duplicate email error')

    # Check if suggesting login instead
    if 'login' in page_text:
        print('✅ Suggests login instead (good UX)')

finally:
    driver.quit()
    print('\n🔚 Test completed')
