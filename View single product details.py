# [file name]: View single product details.py
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print('🚀 TEST: View single product details')
print('=' * 50)

driver = webdriver.Firefox()
try:
    driver.get('https://automationexercise.com/products')
    time.sleep(3)

    print('\n👀 Step 1: Finding a product to view...')

    # Find first product
    products = driver.find_elements(By.CSS_SELECTOR, '.productinfo')
    if products:
        first_product = products[0]

        # Get product name and price from list
        try:
            product_name = first_product.find_element(By.TAG_NAME, 'p').text
            print(f'📦 Product: {product_name}')
        except:
            print('📦 Found a product')

        # Click to view details
        first_product.find_element(By.TAG_NAME, 'a').click()
        time.sleep(3)

        print('\n🔍 Step 2: Checking product details page...')

        # Check detail page elements
        elements_to_check = [
            'product image',
            'product description',
            'price',
            'quantity input',
            'add to cart button'
        ]

        page_text = driver.page_source.lower()

        found_count = 0
        for element in elements_to_check:
            if element in page_text:
                found_count += 1
                print(f'✅ {element.title()} - Found')
            else:
                print(f'⚠️  {element.title()} - Not obvious')

        if found_count >= 3:
            print('\n✅ TEST PASSED: Product details page loaded with key elements')
        else:
            print('\n❌ TEST FAILED: Missing key product details')

    else:
        print('❌ No products found')

finally:
    driver.quit()
    print('\n🔚 Test completed')
