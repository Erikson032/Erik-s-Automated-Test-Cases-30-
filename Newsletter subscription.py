# [file name]: Newsletter subscription.py
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print('🚀 TEST: Newsletter subscription')
print('=' * 50)

driver = webdriver.Firefox()
try:
    driver.get('https://automationexercise.com')
    time.sleep(3)

    print('\n📧 Step 1: Finding newsletter section...')

    # Scroll to footer
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)

    # Find newsletter input
    try:
        newsletter_input = driver.find_element(By.ID, 'susbscribe_email')
        newsletter_input.send_keys('test.subscriber@example.com')
        print('✅ Email entered')

        # Find and click subscribe button
        subscribe_btn = driver.find_element(By.ID, 'subscribe')
        subscribe_btn.click()
        time.sleep(3)

        # Check for success message
        page_text = driver.page_source.lower()

        if 'success' in page_text or 'subscribed' in page_text or 'thank you' in page_text:
            print('\n✅ TEST PASSED: Newsletter subscription successful')
        else:
            print('\n❌ TEST FAILED: No subscription confirmation')

    except Exception as e:
        print(f'❌ Could not find newsletter section: {e}')

finally:
    driver.quit()
    print('\n🔚 Test completed')
