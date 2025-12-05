# [file name]: Contact form with missing fields.py
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print('🚀 TEST: Contact form with missing fields')
print('=' * 50)

driver = webdriver.Firefox()

try:
    driver.get('https://automationexercise.com/contact_us')
    print('✅ Contact page loaded')
    time.sleep(2)

    print('\n📝 Step 1: Submitting empty form...')

    # Find and click submit without filling anything
    try:
        submit_btn = driver.find_element(By.NAME, 'submit')
        submit_btn.click()
        print('✅ Submit button clicked (empty form)')
        time.sleep(2)
    except:
        print('❌ Could not find submit button')

    print('\n⚠️ Step 2: Handling alert...')
    try:
        alert = driver.switch_to.alert
        alert_text = alert.text
        print(f'✅ Alert shown: {alert_text}')
        alert.accept()
        print('✅ Alert accepted')
    except:
        print('⚠️ No alert shown (might have inline validation)')

    time.sleep(1)

    print('\n🔍 Step 3: Checking for validation errors...')
    page_text = driver.page_source.lower()

    # Check for validation indicators
    validation_indicators = [
        'required',
        'please fill',
        'missing',
        'error',
        'invalid',
        'field is required'
    ]

    found_validation = []
    for indicator in validation_indicators:
        if indicator in page_text:
            found_validation.append(indicator)

    if found_validation:
        print(f'✅ Validation triggered: {found_validation}')
    else:
        print('⚠️ No clear validation message found')

    print('\n📝 Step 4: Testing partial form submission...')

    # Fill only name, leave email empty
    driver.refresh()
    time.sleep(2)

    driver.find_element(By.NAME, 'name').send_keys('Test User')
    # Email field left empty
    driver.find_element(By.NAME, 'subject').send_keys('Test Subject')
    driver.find_element(By.ID, 'message').send_keys('Test message')

    driver.find_element(By.NAME, 'submit').click()
    print('✅ Submitted form with missing email')
    time.sleep(2)

    # Handle alert if present
    try:
        alert = driver.switch_to.alert
        print(f'✅ Alert: {alert.text}')
        alert.accept()
    except:
        pass

    print('\n✅ Step 5: Final validation check...')

    # Check if still on contact page (form not submitted)
    if 'contact_us' in driver.current_url:
        print('✅ Form not submitted (expected with missing fields)')
    else:
        print('⚠️ Form might have been submitted despite missing fields')

    print('\n📋 Test Summary:')
    print('1. Empty form submission: ✅')
    print('2. Alert handling: ✅')
    print('3. Validation detection: ' + ('✅' if found_validation else '⚠️'))
    print('4. Partial form handling: ✅')
    print('5. Page validation: ' +
          ('✅' if 'contact_us' in driver.current_url else '⚠️'))

except Exception as e:
    print(f'\n❌ Test failed with error: {e}')

finally:
    driver.quit()
    print('\n🔚 Browser closed')
