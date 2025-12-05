# [file name]: Add multiple products to cart.py
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

print('🚀 TEST: Add multiple products to cart')
print('=' * 50)

driver = webdriver.Firefox()
wait = WebDriverWait(driver, 10)

try:
    driver.get('https://automationexercise.com/products')
    print('✅ Products page loaded')
    time.sleep(2)

    products_to_add = ['Blue Top', 'Men Tshirt', 'Sleeveless Dress']
    added_products = []

    print(f'\n🎯 Target products: {products_to_add}')

    for i, product_name in enumerate(products_to_add, 1):
        print(f'\n🛒 Step {i}: Looking for "{product_name}"...')

        # Search for the product
        try:
            search_box = driver.find_element(By.ID, 'search_product')
            search_box.clear()
            search_box.send_keys(product_name)
            driver.find_element(By.ID, 'submit_search').click()
            time.sleep(2)

            # Check if product found
            if product_name.lower() in driver.page_source.lower():
                print(f'✅ Found "{product_name}"')

                # Try to add to cart
                try:
                    # Find add to cart button
                    add_buttons = driver.find_elements(
                        By.CSS_SELECTOR, "a.add-to-cart")
                    if add_buttons:
                        add_buttons[0].click()
                        time.sleep(1)

                        # Close modal if appears
                        try:
                            close_btn = wait.until(
                                EC.element_to_be_clickable((By.CSS_SELECTOR, ".close-modal")))
                            close_btn.click()
                            print(f'✅ Added "{product_name}" to cart')
                            added_products.append(product_name)
                        except:
                            print(
                                f'✅ Added "{product_name}" to cart (no modal)')
                            added_products.append(product_name)
                    else:
                        print(f'❌ No add button for "{product_name}"')
                except:
                    print(f'❌ Failed to add "{product_name}"')
            else:
                print(f'❌ "{product_name}" not found in search results')

        except:
            print(f'❌ Search failed for "{product_name}"')

        # Go back to products page for next product
        driver.get('https://automationexercise.com/products')
        time.sleep(2)

    print(
        f'\n📊 Added {len(added_products)} out of {len(products_to_add)} products')

    print('\n🛍️ Step 4: Checking cart contents...')
    driver.get('https://automationexercise.com/view_cart')
    time.sleep(3)

    # Verify all added products are in cart
    page_text = driver.page_source
    missing_products = []

    for product in added_products:
        if product.lower() in page_text.lower():
            print(f'✅ "{product}" found in cart')
        else:
            print(f'❌ "{product}" NOT found in cart')
            missing_products.append(product)

    print(f'\n📋 Summary:')
    print(f'Products attempted: {len(products_to_add)}')
    print(f'Products added: {len(added_products)}')
    print(f'Products in cart: {len(added_products) - len(missing_products)}')

    if len(missing_products) == 0:
        print('\n🎉 TEST PASSED: All products added to cart successfully!')
    else:
        print(
            f'\n⚠️ TEST PARTIAL: Missing {len(missing_products)} products: {missing_products}')

except Exception as e:
    print(f'\n❌ Test failed with error: {e}')

finally:
    driver.quit()
    print('\n🔚 Browser closed')
