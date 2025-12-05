# [file name]: Send contact form message.py
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print('🚀 TEST: Send contact form message')
print('=' * 50)

driver = webdriver.Firefox()
try:
    driver.get('https://automationexercise.com/contact_us')
    time.sleep(3)

    print('\n📝 Step 1: Filling contact form...')

    # Fill form
    driver.find_element(By.NAME, 'name').send_keys('Automation Tester')
    driver.find_element(By.NAME, 'email').send_keys('tester@example.com')
    driver.find_element(By.NAME, 'subject').send_keys('Test Inquiry')
    driver.find_element(By.ID, 'message').send_keys(
        'This is an automated test message from Selenium automation.')

    print('✅ Form filled')

    print('\n📤 Step 2: Submitting form...')
    driver.find_element(By.NAME, 'submit').click()
    time.sleep(3)

    # Handle alert if present
    try:
        alert = driver.switch_to.alert
        alert.accept()
        print('✅ Alert accepted')
        time.sleep(2)
    except:
        print('✅ No alert to handle')

    # Check for success message
    page_text = driver.page_source.lower()

    if 'success' in page_text or 'thank you' in page_text or 'sent successfully' in page_text:
        print('\n✅ TEST PASSED: Message sent successfully')
        print('📝 Success message found')
    else:
        print('\n❌ TEST FAILED: No success message found')

finally:
    driver.quit()
    print('\n🔚 Test completed')
