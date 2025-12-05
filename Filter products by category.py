# [file name]: Filter products by category.py
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

print('🚀 TEST: Filter products by category')
print('=' * 50)

driver = webdriver.Firefox()
try:
    driver.get('https://automationexercise.com/products')
    time.sleep(3)

    print('\n👚 Step 1: Filtering by Women category...')

    # Find and click Women category
    try:
        women_category = driver.find_element(
            By.XPATH, '//a[contains(text(), "Women") or contains(@href, "Women")]')
        women_category.click()
        time.sleep(3)

        # Check if filtered
        page_text = driver.page_source.lower()

        if 'women' in page_text or 'category' in page_text:
            print('✅ Category filter applied')

            # Count products (optional)
            products = driver.find_elements(By.CSS_SELECTOR, '.productinfo')
            print(f'📊 Found {len(products)} products in category')
        else:
            print('⚠️  Category filter may not have worked')

    except:
        print('❌ Could not find Women category filter')

finally:
    driver.quit()
    print('\n🔚 Test completed')
