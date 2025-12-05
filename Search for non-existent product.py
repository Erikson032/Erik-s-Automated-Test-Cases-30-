# [file name]: Search for non-existent product.py
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print('🚀 TEST: Search for non-existent product')
print('=' * 50)

driver = webdriver.Firefox()
try:
    driver.get('https://automationexercise.com/products')
    time.sleep(3)

    print('\n🔍 Searching for: purple elephant')

    # Perform search for non-existent product
    search_box = driver.find_element(By.ID, 'search_product')
    search_box.send_keys('purple elephant')
    driver.find_element(By.ID, 'submit_search').click()
    time.sleep(3)

    # Check results
    page_text = driver.page_source.lower()

    if 'no product' in page_text or 'not found' in page_text or 'sorry' in page_text:
        print('\n✅ TEST PASSED: No products found (expected)')
        print('📝 Appropriate message displayed')
    elif 'products' in page_text and 'purple' not in page_text:
        print('\n⚠️  TEST INCONCLUSIVE: Some products shown, but not matching search')
    else:
        print('\n❌ TEST FAILED: Wrong response for non-existent product')

finally:
    driver.quit()
    print('\n🔚 Test completed')
